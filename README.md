# 🤖 Telegram AI Agent

An intelligent Telegram messaging assistant that lets you send messages using natural language commands. Just tell the bot what you want to send and to whom – it handles contact matching, message polishing, and delivery.

## ✨ Features

- 💬 **Natural Language Interface**: Send messages with casual commands like _"tell alice I'll be late"_
- 🧠 **AI-Powered Parsing**: Automatically extracts recipients and refines your message
- 🔍 **Smart Contact Matching**: Fuzzy search finds contacts even with typos
- ✅ **Confirmation Required**: Review before sending to prevent mistakes
- 📝 **Saved Messages**: Send notes to yourself with _"send to me: buy milk"_
- 🔒 **Privacy First**: Self-hosted – your credentials never leave your machine

## 🚀 Quick Start

Choose your preferred deployment method:

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/telegram-agent.git
cd telegram-agent

# Copy and configure environment variables
cp .env.example .env
# Edit .env with your credentials (see SETUP.md)

# Run with Docker Compose
docker-compose up -d
```

### Option 2: Local Python

```bash
# Clone the repository
git clone https://github.com/yourusername/telegram-agent.git
cd telegram-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your credentials

# Run the bot
python main.py
```

### Option 3: Interactive Setup Wizard

```bash
# Clone the repository
git clone https://github.com/yourusername/telegram-agent.git
cd telegram-agent

# Run setup wizard (creates .env for you)
python setup.py

# Start the bot
python main.py
```

## 📋 Prerequisites

Before you begin, you'll need:

1. **Python 3.9+** (for local deployment)
2. **Docker** (for containerized deployment)
3. **Telegram Account**
4. **Telegram API Credentials** → [Get them here](https://my.telegram.org)
5. **Telegram Bot Token** → Create via [@BotFather](https://t.me/BotFather)
6. **Your Telegram User ID** → Get from [@userinfobot](https://t.me/userinfobot)
7. **OpenRouter API Key** → [Sign up here](https://openrouter.ai)

> 📖 **Detailed setup instructions**: See [SETUP.md](SETUP.md)

## 🎯 Usage Examples

Once running, message your bot with natural language:

```
You: tell john I'll be 10 minutes late
Bot: 🎯 Confirmation Required
     👤 Recipient: John Smith (@johnsmith)
     📝 Message: "Hey John, I'll be 10 minutes late."
     ❓ Send this message? (yes/no)
You: yes
Bot: ✅ Message sent!
```

```
You: send to alice: are you free for coffee tomorrow?
Bot: [Shows confirmation with polished message]
```

```
You: remind me to call mom
Bot: [Sends to your Saved Messages]
```

## 🛠️ Configuration

All configuration is done via the `.env` file:

```bash
# Telegram API Credentials (https://my.telegram.org)
TG_API_ID=12345678
TG_API_HASH=abcdef1234567890abcdef1234567890

# Bot Token (https://t.me/BotFather)
TG_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz

# Your Telegram User ID (https://t.me/userinfobot)
ALLOWED_USER_ID=987654321

# AI Configuration (https://openrouter.ai)
OPENROUTER_API_KEY=sk-or-v1-...
OPENROUTER_MODEL=openai/gpt-3.5-turbo
```

## 📚 Documentation

- **[Setup Guide](SETUP.md)** - Detailed setup instructions
- **[Docker Deployment](docs/deploy-docker.md)** - Using Docker/Docker Compose
- **[VPS Deployment](docs/deploy-vps.md)** - Deploy on a VPS server
- **[Local Deployment](docs/deploy-local.md)** - Run on your computer

## 🔧 Advanced Features

### Available Commands

- `/start` - Check if bot is online
- `/help` - Show usage examples
- `/status` - Check bot health and connection

### AI Models

You can use any model from OpenRouter. Popular choices:

- `openai/gpt-3.5-turbo` (default, fast and cheap)
- `openai/gpt-4` (more accurate, higher cost)
- `anthropic/claude-3-haiku` (alternative provider)

## 🔒 Privacy & Security

- **Self-Hosted**: All credentials stay on your machine
- **No Data Collection**: This bot doesn't store or transmit your data anywhere
- **Confirmation Required**: No message is sent without your explicit approval
- **Single User**: Each instance serves only one user (you)

## 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This bot requires access to your Telegram account (userbot functionality). While the code is open-source and runs locally, please:

- Review the code before using
- Understand the security implications
- Never share your `.env` file or `*.session` files
- Use at your own risk

## 🆘 Troubleshooting

**Bot doesn't respond?**

- Check that `ALLOWED_USER_ID` matches your Telegram ID
- Verify all credentials in `.env` are correct

**Contact not found?**

- Make sure you've messaged the contact at least once
- Try using their @username instead
- Restart the bot to refresh contacts

**Session errors?**

- Delete `userbot_session.session` and restart (you'll need to re-authenticate)

For more help, see the [troubleshooting section in SETUP.md](SETUP.md#troubleshooting).

## 💡 Inspiration

Built with:

- [Telethon](https://github.com/LonamiWebs/Telethon) - Telegram client library
- [OpenRouter](https://openrouter.ai) - AI API gateway
- [TheFuzz](https://github.com/seatgeek/thefuzz) - Fuzzy string matching

---

Made with ❤️ for productivity
