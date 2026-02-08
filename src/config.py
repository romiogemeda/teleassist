import os
import sys
from dotenv import load_dotenv

# Load .env file
load_dotenv()

def get_env(key: str) -> str:
    val = os.getenv(key)
    if not val:
        print(f"\n{'='*70}")
        print(f"❌ CRITICAL ERROR: Missing environment variable: {key}")
        print(f"{'='*70}\n")
        
        # Provide helpful hints based on which variable is missing
        hints = {
            "TG_API_ID": "Get your API ID from: https://my.telegram.org\n   → Go to 'API development tools' and create an application",
            "TG_API_HASH": "Get your API Hash from: https://my.telegram.org\n   → Same place as your API ID",
            "TG_BOT_TOKEN": "Get your Bot Token from: https://t.me/BotFather\n   → Send /newbot to @BotFather on Telegram",
            "ALLOWED_USER_ID": "Get your User ID from: https://t.me/userinfobot\n   → Message @userinfobot on Telegram and copy the 'Id' field",
            "OPENROUTER_API_KEY": "Get your API Key from: https://openrouter.ai\n   → Sign up, add credits, and create a key in the Keys section"
        }
        
        if key in hints:
            print(f"💡 How to get this:\n   {hints[key]}\n")
        
        print("📖 For detailed setup instructions, see: SETUP.md")
        print("🔧 Or run: python setup.py (interactive setup wizard)\n")
        sys.exit(1)
    return val

class Config:
    # Telegram Credentials
    API_ID = int(get_env("TG_API_ID"))
    API_HASH = get_env("TG_API_HASH")
    BOT_TOKEN = get_env("TG_BOT_TOKEN")
    
    # Security: Only YOU can talk to this bot
    ALLOWED_USER_ID = int(get_env("ALLOWED_USER_ID"))
    
    # AI Config
    OPENROUTER_API_KEY = get_env("OPENROUTER_API_KEY")
    OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-3.5-turbo")
    
    # Session
    SESSION_NAME = "userbot_session"