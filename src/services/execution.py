from telethon import TelegramClient
from src.models import Contact

class ExecutionService:
    async def send(self, client: TelegramClient, contact: Contact, text: str):
        """
        Sends the message using your personal account.
        """
        try:
            if contact.display_name == "Saved Messages":
                # Get the actual logged-in user entity for Saved Messages
                me = await client.get_me()
                await client.send_message(me, text)
            else:
                await client.send_message(contact.id, text)
            return True
        except Exception as e:
            print(f"Delivery Failed: {e}")
            raise e