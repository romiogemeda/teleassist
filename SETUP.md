# 📖 Setup Guide - Telegram AI Agent

This guide will walk you through setting up your own instance of the Telegram AI Agent bot.

## 📝 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Getting Telegram API Credentials](#getting-telegram-api-credentials)
3. [Creating Your Bot](#creating-your-bot)
4. [Getting Your User ID](#getting-your-user-id)
5. [Setting Up OpenRouter](#setting-up-openrouter)
6. [Configuring the Bot](#configuring-the-bot)
7. [First Run](#first-run)
8. [Verification](#verification)
9. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before starting, ensure you have:

- **Python 3.9 or higher** (check with `python --version`)
- **A Telegram account** with phone number
- **5-10 minutes** of setup time

---

## Getting Telegram API Credentials

Telegram requires API credentials to use their platform programmatically.

### Step 1: Visit Telegram's API Development Tools

Go to: **https://my.telegram.org**

### Step 2: Log In

1. Enter your phone number (same one as your Telegram account)
2. Click "Next"
3. Enter the verification code sent to your Telegram app

### Step 3: Create an Application

1. Click on **"API development tools"**
2. Fill in the form:
   - **App title**: `Telegram AI Agent` (or any name you like)
   - **Short name**: `aiagent` (or any short identifier)
   - **Platform**: Select `Other`
   - **Description**: Optional
3. Click **"Create application"**

### Step 4: Save Your Credentials

You'll see two values – **save these somewhere safe**:

- **App api_id**: A number like `12345678`
- **App api_hash**: A string like `abcdef1234567890abcdef1234567890`

> ⚠️ **Security Note**: These credentials give access to your Telegram account. Never share them!

---

## Creating Your Bot

You need a Telegram bot token to receive commands.

### Step 1: Message BotFather

1. Open Telegram and search for **@BotFather**
2. Start a chat and send `/newbot`

### Step 2: Follow the Setup

```
BotFather: Alright, a new bot. How are we going to call it?
You: My AI Agent (or any name)

BotFather: Good. Now let's choose a username for your bot.
You: my_ai_agent_bot (must end with 'bot')
```

### Step 3: Save Your Token

BotFather will give you a token like:

```
123456789:ABCdefGHIjklMNOpqrsTUVwxyz
```

**Save this token** – you'll need it in the configuration.

> 💡 **Tip**: You can customize your bot's profile picture and description with `/setuserpic` and `/setdescription`

---

## Getting Your User ID

The bot needs to know your Telegram User ID to restrict access to only you.

### Option 1: Using a Bot (Easiest)

1. Open Telegram and search for **@userinfobot**
2. Start a chat and send any message
3. The bot will reply with your user information
4. Look for **"Id:"** – that's your user ID (e.g., `987654321`)

### Option 2: Using Web Telegram

1. Go to https://web.telegram.org
2. Open any chat
3. Look at the URL: `https://web.telegram.org/k/#123456789`
4. The number after `#` is your user ID

**Save your user ID** – you'll need it in configuration.

---

## Setting Up OpenRouter

The bot uses AI to parse your messages. OpenRouter provides access to various AI models.

### Step 1: Create an Account

Go to: **https://openrouter.ai**

1. Click **"Sign Up"** or **"Sign In"**
2. Use your Google account or email

### Step 2: Add Credits

OpenRouter requires prepaid credits:

1. Click your profile icon → **"Keys"** (or go to https://openrouter.ai/keys)
2. Click **"Manage credits"**
3. Add at least **$5** (this will last for hundreds/thousands of messages)

### Step 3: Generate API Key

1. On the Keys page, click **"Create key"**
2. Give it a name: `Telegram Agent`
3. Click **"Create"**
4. **Copy the key** – it looks like: `sk-or-v1-...`

> ⚠️ **Important**: You won't be able to see this key again. Store it safely!

### Optional: Choose Your AI Model

Default model: `openai/gpt-3.5-turbo` (fast, cheap: ~$0.001 per message)

Other options:

- `openai/gpt-4` - More accurate but more expensive
- `anthropic/claude-3-haiku` - Fast and cheap alternative
- See full list at https://openrouter.ai/models

---

## Configuring the Bot

Now let's put all your credentials together.

### Step 1: Copy the Example File

```bash
cp .env.example .env
```

Or on Windows:

```powershell
copy .env.example .env
```

### Step 2: Edit the .env File

Open `.env` in any text editor and fill in your credentials:

```bash
# From https://my.telegram.org
TG_API_ID=12345678
TG_API_HASH=abcdef1234567890abcdef1234567890

# From @BotFather
TG_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz

# From @userinfobot
ALLOWED_USER_ID=987654321

# From https://openrouter.ai
OPENROUTER_API_KEY=sk-or-v1-...

# Optional: Change AI model (default is gpt-3.5-turbo)
OPENROUTER_MODEL=openai/gpt-3.5-turbo
```

### Step 3: Save the File

Make sure you've replaced ALL placeholder values with your actual credentials.

> ⚠️ **Security**: Never commit `.env` to version control or share it!

---

## First Run

### Option 1: Standard Python

```bash
# Activate virtual environment (if not already activated)
source venv/bin/activate  # Windows: venv\Scripts\activate

# Run the bot
python main.py
```

### Option 2: Docker

```bash
docker-compose up
```

### What to Expect

When you run the bot for the **first time**, you'll see:

```
--- Starting Agent ---
Please enter your phone number (or bot token):
```

This is the **userbot authentication** (your personal Telegram account).

1. **Enter your phone number** (with country code, e.g., `+1234567890`)
2. Check Telegram for a **verification code**
3. Enter the code
4. If you have 2FA enabled, enter your **password**

After successful authentication:

```
Userbot: Connected as YourName (ID: 123456789, is_bot: False)
Syncing Contacts...
  > Fetching dialogs...
  > Synced 42 contacts.
Bot: Listening...
```

The bot is now **running and ready**!

> 💡 **Note**: After the first run, a `userbot_session.session` file is created. You won't need to enter credentials again unless you delete this file.

---

## Verification

Let's test if everything works!

### Step 1: Find Your Bot

1. Open Telegram
2. Search for your bot (e.g., `@my_ai_agent_bot`)
3. Click **"Start"**

### Step 2: Check Health

Send: `/start`

Expected response:

```
✅ Agent Online. Userbot ready.
```

### Step 3: Send a Test Message

Try sending yourself a message:

Send: `send to me: testing my new bot!`

Expected flow:

```
Bot: ⏳ Processing...

Bot: 🎯 Confirmation Required
     👤 Recipient: Saved Messages
     📝 Message: "Testing my new bot!"
     ❓ Send this message? (yes/no)

You: yes

Bot: ✅ Message sent!
```

Check your **Saved Messages** – you should see the message!

### Step 4: Test Contact Matching

Send: `tell [contact_name] hello`

Replace `[contact_name]` with someone in your contacts. The bot should find them and ask for confirmation.

---

## Troubleshooting

### "CRITICAL ERROR: Missing environment variable"

**Problem**: A credential is missing from `.env`

**Solution**:

1. Open `.env`
2. Check that ALL variables are filled (no empty values)
3. Ensure no extra spaces around the `=` sign

---

### "Agent doesn't respond to commands"

**Problem**: Your user ID doesn't match `ALLOWED_USER_ID`

**Solution**:

1. Message @userinfobot to get your CORRECT user ID
2. Update `ALLOWED_USER_ID` in `.env`
3. Restart the bot

---

### "Contact 'John' not found"

**Problem**: Contact isn't in your cached contacts

**Solutions**:

1. **Restart the bot** (contacts are synced on startup)
2. Make sure you've **messaged the person** at least once on Telegram
3. Try using their **@username** instead: `tell @john hello`
4. Check the exact spelling of their name

---

### "AI Provider Error (401)"

**Problem**: Invalid OpenRouter API key

**Solution**:

1. Check your API key at https://openrouter.ai/keys
2. Make sure you copied the FULL key (starts with `sk-or-v1-`)
3. Verify you have credits in your OpenRouter account

---

### "Session Error" or "Phone number invalid"

**Problem**: Session file corruption or wrong phone format

**Solution**:

1. Delete `userbot_session.session` file
2. Restart the bot
3. Enter phone with country code: `+1234567890` (not `1234567890`)

---

### Bot works but messages aren't polished

**Problem**: AI model might be unavailable

**Solution**:

1. Check OpenRouter status: https://openrouter.ai/status
2. Try a different model in `.env`:
   ```
   OPENROUTER_MODEL=anthropic/claude-3-haiku
   ```
3. Check your OpenRouter credits

---

### "Need to take a break" or rate limit errors

** Problem**: Telegram API rate limits

**Solution**:

- Wait 1-2 minutes between rapid commands
- Telegram has built-in flood protection
- This is normal behavior to prevent spam

---

## Next Steps

🎉 **Congratulations!** Your bot is now set up and running.

### Learn More:

- [Main README](README.md) - Usage examples and features
- [Docker Deployment](docs/deploy-docker.md) - Run as a container
- [VPS Deployment](docs/deploy-vps.md) - Deploy to a server

### Tips:

- The bot learns from your contact list on startup – restart to refresh
- You can change the AI model anytime by editing `.env`
- Session files contain authentication – back them up if needed
- Run the bot in the background with `nohup` or `systemd` (see VPS guide)

---

## Need Help?

- Check the [main README troubleshooting section](README.md#-troubleshooting)
- Review the [implementation plan](implementation_plan.md) for technical details
- Open an issue on GitHub for bugs or feature requests

---

**Happy automating! 🚀**
