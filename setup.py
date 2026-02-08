#!/usr/bin/env python3
"""
Interactive Setup Wizard for Telegram AI Agent
This script helps you configure your bot by guiding you through credential setup.
"""

import os
import sys
import re
from pathlib import Path

# ASCII Art Banner
BANNER = """
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║       🤖  TELEGRAM AI AGENT - SETUP WIZARD  🤖              ║
║                                                               ║
║       Let's get your bot configured in 5 minutes!            ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
"""

def print_banner():
    print("\033[96m" + BANNER + "\033[0m")  # Cyan color

def print_step(number, title):
    print(f"\n\033[1;93m📋 Step {number}: {title}\033[0m")
    print("─" * 60)

def print_success(message):
    print(f"\033[92m✓ {message}\033[0m")

def print_error(message):
    print(f"\033[91m✗ {message}\033[0m")

def print_info(message):
    print(f"\033[94mℹ {message}\033[0m")

def get_input(prompt, validator=None, error_msg="Invalid input"):
    """Get user input with optional validation."""
    while True:
        value = input(f"\033[1m{prompt}\033[0m ").strip()
        
        if not value:
            print_error("This field is required. Please try again.")
            continue
            
        if validator:
            if validator(value):
                return value
            else:
                print_error(error_msg)
        else:
            return value

def validate_api_id(value):
    """Validate Telegram API ID (7-8 digit number)."""
    return value.isdigit() and 7 <= len(value) <= 8

def validate_api_hash(value):
    """Validate Telegram API Hash (32 character hex string)."""
    return bool(re.match(r'^[a-fA-F0-9]{32}$', value))

def validate_bot_token(value):
    """Validate Telegram Bot Token format."""
    return bool(re.match(r'^\d+:[A-Za-z0-9_-]+$', value))

def validate_user_id(value):
    """Validate Telegram User ID (typically 9-10 digits)."""
    return value.isdigit() and 5 <= len(value) <= 12

def validate_api_key(value):
    """Validate OpenRouter API Key format."""
    return value.startswith('sk-or-v1-') and len(value) > 20

def main():
    print_banner()
    print("\nThis wizard will help you create your .env configuration file.")
    print("You'll need to gather some credentials first. Let's get started!\n")
    
    input("\033[1mPress Enter to begin...\033[0m")
    
    config = {}
    
    # Step 1: Telegram API Credentials
    print_step(1, "Telegram API Credentials")
    print_info("Get these from: https://my.telegram.org")
    print("   1. Login with your phone number")
    print("   2. Go to 'API development tools'")
    print("   3. Create a new application\n")
    
    config['TG_API_ID'] = get_input(
        "Enter your API ID (7-8 digits): ",
        validate_api_id,
        "API ID should be a 7-8 digit number"
    )
    print_success("API ID validated!")
    
    config['TG_API_HASH'] = get_input(
        "Enter your API Hash (32 characters): ",
        validate_api_hash,
        "API Hash should be a 32-character hexadecimal string"
    )
    print_success("API Hash validated!")
    
    # Step 2: Bot Token
    print_step(2, "Telegram Bot Token")
    print_info("Get this from: https://t.me/BotFather")
    print("   1. Message @BotFather on Telegram")
    print("   2. Send /newbot")
    print("   3. Follow the instructions")
    print("   4. Copy the token provided\n")
    
    config['TG_BOT_TOKEN'] = get_input(
        "Enter your Bot Token: ",
        validate_bot_token,
        "Bot token should be in format: 123456789:ABC-DEF..."
    )
    print_success("Bot token validated!")
    
    # Step 3: User ID
    print_step(3, "Your Telegram User ID")
    print_info("Get this from: https://t.me/userinfobot")
    print("   1. Message @userinfobot on Telegram")
    print("   2. It will reply with your info")
    print("   3. Copy the 'Id' field\n")
    
    config['ALLOWED_USER_ID'] = get_input(
        "Enter your User ID: ",
        validate_user_id,
        "User ID should be a 5-12 digit number"
    )
    print_success("User ID validated!")
    
    # Step 4: OpenRouter API
    print_step(4, "OpenRouter AI API Key")
    print_info("Get this from: https://openrouter.ai")
    print("   1. Sign up for an account")
    print("   2. Add credits ($5 minimum)")
    print("   3. Go to Keys and create a new API key\n")
    
    config['OPENROUTER_API_KEY'] = get_input(
        "Enter your OpenRouter API Key: ",
        validate_api_key,
        "API Key should start with 'sk-or-v1-'"
    )
    print_success("API Key validated!")
    
    # Step 5: AI Model Selection
    print_step(5, "AI Model Selection (Optional)")
    print("\nPopular models:")
    print("   1. openai/gpt-3.5-turbo  (fast, cheap, default)")
    print("   2. openai/gpt-4          (more accurate, expensive)")
    print("   3. anthropic/claude-3-haiku (fast alternative)")
    print("   4. Custom model name")
    print("   5. Skip (use default: gpt-3.5-turbo)\n")
    
    model_choice = input("\033[1mEnter your choice (1-5): \033[0m").strip()
    
    model_map = {
        '1': 'openai/gpt-3.5-turbo',
        '2': 'openai/gpt-4',
        '3': 'anthropic/claude-3-haiku',
        '5': 'openai/gpt-3.5-turbo'
    }
    
    if model_choice == '4':
        config['OPENROUTER_MODEL'] = get_input("Enter custom model name: ")
    else:
        config['OPENROUTER_MODEL'] = model_map.get(model_choice, 'openai/gpt-3.5-turbo')
    
    print_success(f"Selected model: {config['OPENROUTER_MODEL']}")
    
    # Save to .env file
    print_step(6, "Saving Configuration")
    
    env_path = Path('.env')
    
    if env_path.exists():
        overwrite = input("\n\033[93m⚠️  .env file already exists. Overwrite? (yes/no): \033[0m").strip().lower()
        if overwrite not in ['yes', 'y']:
            print_error("Setup cancelled. Your existing .env file was not modified.")
            sys.exit(0)
    
    try:
        with open(env_path, 'w') as f:
            f.write("# Telegram AI Agent Configuration\n")
            f.write("# Generated by setup wizard\n\n")
            
            f.write("# Telegram API Credentials\n")
            f.write(f"TG_API_ID={config['TG_API_ID']}\n")
            f.write(f"TG_API_HASH={config['TG_API_HASH']}\n\n")
            
            f.write("# Bot Configuration\n")
            f.write(f"TG_BOT_TOKEN={config['TG_BOT_TOKEN']}\n")
            f.write(f"ALLOWED_USER_ID={config['ALLOWED_USER_ID']}\n\n")
            
            f.write("# AI Configuration\n")
            f.write(f"OPENROUTER_API_KEY={config['OPENROUTER_API_KEY']}\n")
            f.write(f"OPENROUTER_MODEL={config['OPENROUTER_MODEL']}\n")
        
        print_success("Configuration saved to .env file!")
        
    except Exception as e:
        print_error(f"Failed to save configuration: {e}")
        sys.exit(1)
    
    # Final instructions
    print("\n" + "=" * 60)
    print("\033[1;92m🎉 Setup Complete! 🎉\033[0m")
    print("=" * 60)
    print("\n\033[1mNext steps:\033[0m")
    print("  1. Install dependencies:")
    print("     \033[94mpip install -r requirements.txt\033[0m")
    print("\n  2. Run the bot:")
    print("     \033[94mpython main.py\033[0m")
    print("\n  3. On first run, you'll need to authenticate your Telegram account")
    print("     (enter your phone number and verification code)")
    print("\n  4. Message your bot on Telegram to test it!")
    print("\n\033[93m⚠️  Security reminder:\033[0m")
    print("   • Never share your .env file")
    print("   • Never commit .env to version control")
    print("   • Keep your *.session files private")
    print("\n📖 For more help, see SETUP.md")
    print("\n\033[96mHappy automating! 🚀\033[0m\n")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n\033[93mSetup cancelled by user.\033[0m")
        sys.exit(0)
    except Exception as e:
        print_error(f"\nUnexpected error: {e}")
        sys.exit(1)
