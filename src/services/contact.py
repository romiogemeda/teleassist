import asyncio
from typing import Dict, Optional
from telethon import utils
from telethon.tl.types import User
from thefuzz import process
from src.models import Contact
from src.config import Config  # <--- ADD THIS IMPORT

class ContactService:
    def __init__(self):
        # ... (keep existing init) ...
        self._contacts_by_id: Dict[int, Contact] = {}
        self._id_by_username: Dict[str, int] = {}
        self._display_names: Dict[str, int] = {}

    async def sync_contacts(self, client):
        print("  > Fetching dialogs...")
        self._contacts_by_id.clear()
        self._id_by_username.clear()
        self._display_names.clear()

        count = 0
        # Iterate through all dialogs (chats)
        async for dialog in client.iter_dialogs():
            entity = dialog.entity
            
            # We only want real users, not bots or channels for now
            if isinstance(entity, User) and not entity.bot and not entity.deleted:
                display_name = utils.get_display_name(entity) or "Unknown"
                
                contact = Contact(
                    id=entity.id,
                    display_name=display_name,
                    username=entity.username
                )

                # 1. Main ID Store
                self._contacts_by_id[contact.id] = contact
                
                # 2. Fuzzy Name Search Store
                self._display_names[display_name] = contact.id
                
                # Also index username for fuzzy matching (so "romio" matches "@romio")
                if contact.username:
                    self._display_names[f"@{contact.username}"] = contact.id
                    self._display_names[contact.username] = contact.id

                # 3. Explicit Username Store (LowerCase)
                if contact.username:
                    self._id_by_username[contact.username.lower()] = contact.id
                
                count += 1
        
        print(f"  > Synced {count} contacts.")
        
    async def resolve(self, query: str) -> Optional[Contact]:
        query = query.strip()
        if not query:
            return None
        query_lower = query.lower()

        # --- NEW BLOCK: HANDLE "ME" ---
        print(f"    [Resolution] Input: '{query}'")
        if query_lower in ["me", "myself", "self", "saved", "saved messages"]:
            print(f"    [Resolution] Matched 'Saved Messages' shortcut")
            # Return a synthetic contact for YOURSELF
            return Contact(
                id=Config.ALLOWED_USER_ID,
                display_name="Saved Messages",
                username=None
            )
        # ------------------------------

        # Strategy 1: Explicit Username
        if query.startswith('@'):
            clean_user = query[1:].lower()
            if clean_user in self._id_by_username:
                target_id = self._id_by_username[clean_user]
                return self._contacts_by_id[target_id]
            return None # If specific username provided but not found, fail hard.

        # Strategy 2: Fuzzy Name Search (CPU bound, run in thread)
        # We search against the keys (names) of our dictionary
        best_match = await asyncio.to_thread(
            process.extractOne, query, self._display_names.keys(), score_cutoff=60
        )

        if best_match:
            name_found, score = best_match
            target_id = self._display_names[name_found]
            print(f"    [Resolution] '{query}' matched '{name_found}' (Score: {score})")
            return self._contacts_by_id[target_id]

        return None