import asyncio
from telethon import TelegramClient, events
from src.config import Config
from src.services.contact import ContactService
from src.services.llm import IntelligenceService
from src.services.execution import ExecutionService

# 1. Initialize Clients
# The "Listener" (Bot)
bot = TelegramClient('bot_session', Config.API_ID, Config.API_HASH).start(bot_token=Config.BOT_TOKEN)

# The "Executor" (Userbot) - Will trigger interactive login on first run
userbot = TelegramClient(Config.SESSION_NAME, Config.API_ID, Config.API_HASH)

# 2. Initialize Services
contact_service = ContactService()
llm_service = IntelligenceService()
executor = ExecutionService()

@bot.on(events.NewMessage(pattern='/start'))
async def start_handler(event):
    """Simple health check."""
    if event.sender_id != Config.ALLOWED_USER_ID: return
    await event.respond("✅ Agent Online. Userbot ready.")

@bot.on(events.NewMessage(pattern='/help'))
async def help_handler(event):
    """Show usage examples and commands."""
    if event.sender_id != Config.ALLOWED_USER_ID: return
    
    help_text = (
        "🤖 **Telegram AI Agent - Help**\n\n"
        "**How to use:**\n"
        "Just describe what you want to send in natural language!\n\n"
        "**Examples:**\n"
        "• `tell john I'll be late`\n"
        "• `send to alice: are you free tomorrow?`\n"
        "• `message @username hey there`\n"
        "• `remind me to call mom` (sends to Saved Messages)\n\n"
        "**Commands:**\n"
        "• `/start` - Check if bot is online\n"
        "• `/help` - Show this help message\n"
        "• `/status` - Check bot status and configuration\n\n"
        "**Tips:**\n"
        "• The bot will ask for confirmation before sending\n"
        "• Contact names are fuzzy-matched (typos OK!)\n"
        "• Your message will be polished by AI\n"
        "• Say 'me', 'myself', or 'saved messages' to message yourself\n\n"
        "📖 For more help: https://github.com/yourusername/telegram-agent"
    )
    
    await event.respond(help_text)

@bot.on(events.NewMessage(pattern='/status'))
async def status_handler(event):
    """Show bot status and configuration."""
    if event.sender_id != Config.ALLOWED_USER_ID: return
    
    try:
        # Get userbot info
        me = await userbot.get_me()
        contact_count = len(contact_service._contacts_by_id)
        
        status_text = (
            "📊 **Bot Status**\n\n"
            f"✅ **Bot**: Online\n"
            f"✅ **Userbot**: Connected as {me.first_name}\n"
            f"📇 **Contacts**: {contact_count} synced\n"
            f"🤖 **AI Model**: {Config.OPENROUTER_MODEL}\n\n"
            f"💡 Ready to send messages!"
        )
        
        await event.respond(status_text)
    except Exception as e:
        await event.respond(f"⚠️ Status check failed: {str(e)}")

# Global state for confirmation flows
# Format: {sender_id: {'contact': Contact, 'message': str}}
pending_actions = {}

@bot.on(events.NewMessage)
async def message_handler(event):
    """The Main Loop: Ingest -> Process -> Execute"""
    # 0. Security Gate
    if event.sender_id != Config.ALLOWED_USER_ID:
        return # Silent drop
        
    if event.text.startswith('/'): 
        return # Ignore commands like /start

    user_input = event.text.strip()
    sender_id = event.sender_id

    # --- Check for Pending Confirmation ---
    if sender_id in pending_actions:
        pending = pending_actions[sender_id]
        
        if user_input.lower() in ['yes', 'y']:
            # Execute
            try:
                await event.respond("🚀 Sending...")
                await executor.send(userbot, pending['contact'], pending['message'])
                await event.respond("✅ Message sent!")
            except Exception as e:
                await event.respond(f"❌ Execution Error: {str(e)}")
            finally:
                del pending_actions[sender_id]
            return

        elif user_input.lower() in ['no', 'n']:
            # Cancel
            await event.respond("🚫 Action cancelled.")
            del pending_actions[sender_id]
            return

        else:
            # Invalid response
            await event.respond(f"⚠️ Please reply with 'yes' or 'no' to confirm sending to {pending['contact'].display_name}.")
            return

    # --- Normal Flow ---
    status_msg = await event.respond("⏳ Processing...")

    try:
        # Step 1: Intelligence (Parse)
        intent = await llm_service.extract_and_draft(user_input)
        
        # Step 2: Resolution (Who?)
        contact = await contact_service.resolve(intent.raw_recipient)
        
        if not contact:
            await event.respond(f"❌ Contact '{intent.raw_recipient}' not found.")
            return

        # Step 3: Confirmation Request (Instead of immediate execution)
        pending_actions[sender_id] = {
            'contact': contact,
            'message': intent.refined_message
        }
        
        confirmation_text = (
            f"🎯 **Confirmation Required**\n\n"
            f"👤 **Recipient:** {contact.display_name} " + (f"(@{contact.username})" if contact.username else "") + "\n"
            f"📝 **Message:** \"{intent.refined_message}\"\n\n"
            f"❓ Send this message? (yes/no)"
        )
        
        await event.respond(confirmation_text)
        
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)}")
    finally:
        # Cleanup status message
        await status_msg.delete()

async def main():
    print("\n" + "="*60)
    print("🤖 Telegram AI Agent Starting...")
    print("="*60)
    
    try:
        # Connect userbot
        print("\n[1/3] Connecting userbot...")
        await userbot.start()
        me = await userbot.get_me()
        print(f"✓ Connected as: {me.first_name} (ID: {me.id})")
        
        # Sync contacts
        print("\n[2/3] Syncing contacts...")
        await contact_service.sync_contacts(userbot)
        contact_count = len(contact_service._contacts_by_id)
        print(f"✓ Synced {contact_count} contacts")
        
        # Start listening
        print("\n[3/3] Bot is now listening...")
        print("="*60)
        print("✅ All systems ready!")
        print(f"📱 Message your bot to start: https://t.me/{(await bot.get_me()).username}")
        print("💡 Type /help in your bot for usage examples")
        print("="*60 + "\n")
        
        await bot.run_until_disconnected()
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Shutting down gracefully...")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        raise

if __name__ == '__main__':
    bot.loop.run_until_complete(main())