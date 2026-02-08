# 💻 Local Deployment Guide

This guide explains how to run the Telegram AI Agent on your personal computer (Windows, macOS, or Linux).

## Why Run Locally?

- **Free**: No hosting costs
- **Testing**: Try before deploying to a server
- **Development**: Modify and test code changes
- **Privacy**: Complete control over your data

## Prerequisites

- **Python 3.9+** installed
- **Git** (optional, for cloning)
- **10-15 minutes** for setup

## Installation Steps

### 1. Get the Code

#### Option A: Using Git

```bash
git clone https://github.com/yourusername/telegram-agent.git
cd telegram-agent
```

#### Option B: Download ZIP

1. Go to the GitHub repository
2. Click "Code" → "Download ZIP"
3. Extract the ZIP file
4. Open terminal/command prompt in the extracted folder

### 2. Create Virtual Environment

**Why?** Isolates dependencies from your system Python.

#### Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate
```

#### Windows (Command Prompt):

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

#### macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:

- `telethon` - Telegram client library
- `python-dotenv` - Environment variable management
- `aiohttp` - Async HTTP for AI calls
- `thefuzz` - Fuzzy contact matching

### 4. Configure the Bot

#### Option A: Interactive Setup (Recommended)

```bash
python setup.py
```

Follow the prompts to enter your credentials.

#### Option B: Manual Configuration

```bash
# Copy example file
cp .env.example .env  # macOS/Linux
copy .env.example .env  # Windows

# Edit the file
notepad .env  # Windows
nano .env  # Linux
open .env  # macOS
```

Fill in all required values (see [SETUP.md](../SETUP.md) for how to get credentials).

### 5. Run the Bot

```bash
python main.py
```

On **first run**, you'll be prompted to authenticate:

1. Enter your phone number (with country code: `+1234567890`)
2. Enter the verification code sent to Telegram
3. Enter your 2FA password (if enabled)

After authentication, you'll see:

```
✅ All systems ready!
📱 Message your bot to start: https://t.me/your_bot_username
```

### 6. Test the Bot

1. Open Telegram
2. Search for your bot
3. Send: `/start`
4. Try: `send to me: testing!`

## Running the Bot

### Keep Running While You Work

The bot needs to keep running to respond to messages.

#### Windows

Open PowerShell and keep it open:

```powershell
cd path\to\telegram-agent
.\venv\Scripts\Activate
python main.py
```

#### macOS/Linux

Open Terminal and keep it open:

```bash
cd ~/telegram-agent
source venv/bin/activate
python main.py
```

### Run in Background

#### Windows (Using PowerShell)

```powershell
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'C:\path\to\telegram-agent'; .\venv\Scripts\Activate; python main.py" -WindowStyle Minimized
```

Or create a `run.bat` file:

```batch
@echo off
cd /d %~dp0
call venv\Scripts\activate.bat
python main.py
pause
```

Double-click `run.bat` to start.

#### macOS/Linux (Using nohup)

```bash
nohup python main.py > bot.log 2>&1 &
```

View logs:

```bash
tail -f bot.log
```

Stop the bot:

```bash
# Find process ID
ps aux | grep main.py

# Kill it
kill <process_id>
```

#### Using Screen (Linux/macOS)

```bash
# Install screen if not available
sudo apt install screen  # Ubuntu/Debian
brew install screen      # macOS

# Start screen session
screen -S telegram-agent
cd ~/telegram-agent
source venv/bin/activate
python main.py

# Detach: Press Ctrl+A, then D
# Reattach: screen -r telegram-agent
```

## Updating the Bot

```bash
# Stop the bot (Ctrl+C)

# Pull latest changes
git pull

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
.\venv\Scripts\Activate   # Windows

# Update dependencies (if changed)
pip install -r requirements.txt

# Restart the bot
python main.py
```

## Platform-Specific Tips

### Windows

**Windows Defender**: May flag Python scripts. Add exclusion:

1. Windows Security → Virus & threat protection
2. Manage settings → Add exclusions
3. Add folder: `telegram-agent` directory

**Auto-start on boot**:

1. Press `Win+R`, type `shell:startup`
2. Create shortcut to your `run.bat` file

### macOS

**Auto-start on login**:

1. System Preferences → Users & Groups → Login Items
2. Add a shell script that runs the bot

**Permissions**: Grant Terminal access if prompted

### Linux

**Auto-start with systemd**: See [VPS guide](deploy-vps.md#6-run-as-a-background-service-systemd)

**Desktop auto-start**:

```bash
# Create desktop entry
nano ~/.config/autostart/telegram-agent.desktop
```

Add:

```ini
[Desktop Entry]
Type=Application
Name=Telegram Agent
Exec=/home/youruser/telegram-agent/venv/bin/python /home/youruser/telegram-agent/main.py
```

## Troubleshooting

### "python: command not found"

**Solution**: Install Python from [python.org](https://python.org)

Make sure to check "Add Python to PATH" during installation (Windows).

### "pip: command not found"

**Solution**:

```bash
# Windows
python -m pip install -r requirements.txt

# macOS/Linux
python3 -m pip install -r requirements.txt
```

### Virtual environment won't activate (Windows)

**Solution**: Enable script execution:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### "No module named 'telethon'"

**Solution**: Make sure virtual environment is activated:

```bash
# Check if (venv) appears in prompt
# If not, activate:
source venv/bin/activate  # macOS/Linux
.\venv\Scripts\Activate   # Windows

# Then install again
pip install -r requirements.txt
```

### Bot stops when I close terminal

**Solution**: Use one of the background methods above:

- Windows: `run.bat` in minimized window
- macOS/Linux: `nohup` or `screen`

### High CPU usage

The bot is lightweight in idle. High CPU indicates:

1. Constant reconnection attempts (check logs)
2. API issues (check OpenRouter status)

**Solution**: Restart the bot

## Resource Usage

Typical usage on local machine:

- **Memory**: 50-100 MB
- **CPU**: <5% (idle)
- **Disk**: ~50 MB
- **Network**: Minimal (only when sending messages)

## Security Considerations

1. **Never share `.env`** or `*.session` files
2. **Set file permissions** (if on Linux/macOS):
   ```bash
   chmod 600 .env
   chmod 600 *.session
   ```
3. **Keep your system updated**
4. **Use strong passwords** for your Telegram account
5. **Enable 2FA** on Telegram

## Development Tips

### Making Changes

1. Stop the bot (`Ctrl+C`)
2. Edit code
3. Restart the bot
4. Test changes

### Viewing Debug Info

Enable debug logging in `main.py`:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Testing Without Sending

Comment out the actual send in `execution.py` to test logic without sending real messages.

## When to Upgrade to VPS

Consider deploying to a VPS when:

- You want **24/7 availability**
- Your computer isn't always on
- You want to run on battery-powered devices
- You need **remote access**

See: [VPS Deployment Guide](deploy-vps.md)

## Next Steps

- [VPS Deployment](deploy-vps.md) - Deploy to a server for 24/7 operation
- [Docker Deployment](deploy-docker.md) - Use containers
- [Main README](../README.md) - Usage examples and features

---

**Need help?** Check [SETUP.md](../SETUP.md#troubleshooting) or open a GitHub issue.
