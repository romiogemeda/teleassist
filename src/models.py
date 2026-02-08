from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class Contact:
    """Represents a cached Telegram user/contact."""
    id: int
    display_name: str
    username: Optional[str] = None

@dataclass(frozen=True)
class Intent:
    """The structured output from the LLM."""
    raw_recipient: str    # e.g., "Alice" or "@alice"
    refined_message: str  # The polished message content