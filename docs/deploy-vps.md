# 🖥️ VPS Deployment Guide

This guide explains how to deploy the Telegram AI Agent on a Virtual Private Server (VPS) for 24/7 operation.

## Recommended VPS Providers

- **DigitalOcean** - $6/month droplet is sufficient
- **Linode** - Similar pricing and features
- **AWS EC2** - t2.micro eligible for free tier
- **Vultr** - Good for beginners
- **Hetzner** - Excellent value in Europe

**Minimum Requirements**: 1GB RAM, 1 CPU, 10GB storage

## Step-by-Step Deployment

### 1. Create Your VPS

1. Sign up with a VPS provider
2. Create a new server:
   - **OS**: Ubuntu 22.04 LTS (recommended)
   - **Size**: 1GB RAM minimum
   - **Region**: Choose closest to you
3. Note your server's IP address

### 2. Connect to Your VPS

```bash
# Replace with your server IP
ssh root@your_server_ip
```

Enter the password provided by your VPS provider.

### 3. Initial Server Setup

```bash
# Update system packages
apt update && apt upgrade -y

# Install required packages
apt install -y python3 python3-pip python3-venv git

# Create a non-root user (recommended)
adduser telegrambot
usermod -aG sudo telegrambot

# Switch to new user
su - telegrambot
```

### 4. Clone and Setup the Bot

```bash
# Clone repository
git clone https://github.com/yourusername/telegram-agent.git
cd telegram-agent

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
nano .env  # or use vim
```

Fill in your credentials, then save (`Ctrl+X`, then `Y`, then `Enter`).

### 5. First Run (Authentication)

```bash
# Run the bot to authenticate
python main.py
```

Follow the prompts to authenticate your Telegram account. After successful authentication, press `Ctrl+C`.

### 6. Run as a Background Service (systemd)

Create a systemd service file:

```bash
sudo nano /etc/systemd/system/telegram-agent.service
```

Paste this configuration (**adjust paths as needed**):

```ini
[Unit]
Description=Telegram AI Agent
After=network.target

[Service]
Type=simple
User=telegrambot
WorkingDirectory=/home/telegrambot/telegram-agent
Environment="PATH=/home/telegrambot/telegram-agent/venv/bin"
ExecStart=/home/telegrambot/telegram-agent/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Save and enable the service:

```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable service (start on boot)
sudo systemctl enable telegram-agent

# Start the service
sudo systemctl start telegram-agent

# Check status
sudo systemctl status telegram-agent
```

You should see `Active: active (running)`.

### 7. Verify Everything Works

```bash
# View logs in real-time
sudo journalctl -u telegram-agent -f

# Check last 50 lines
sudo journalctl -u telegram-agent -n 50
```

Message your bot on Telegram to test!

## Managing the Service

### Start

```bash
sudo systemctl start telegram-agent
```

### Stop

```bash
sudo systemctl stop telegram-agent
```

### Restart

```bash
sudo systemctl restart telegram-agent
```

### View Logs

```bash
# Live logs
sudo journalctl -u telegram-agent -f

# Last 100 lines
sudo journalctl -u telegram-agent -n 100

# Logs from today
sudo journalctl -u telegram-agent --since today
```

### Check Status

```bash
sudo systemctl status telegram-agent
```

## Updating the Bot

```bash
# Navigate to bot directory
cd ~/telegram-agent

# Stop the service
sudo systemctl stop telegram-agent

# Pull latest changes
git pull

# Activate virtual environment
source venv/bin/activate

# Update dependencies (if requirements.txt changed)
pip install -r requirements.txt

# Start the service
sudo systemctl start telegram-agent

# Verify
sudo systemctl status telegram-agent
```

## Security Best Practices

### 1. Configure Firewall

```bash
# Enable UFW firewall
sudo ufw enable

# Allow SSH (IMPORTANT: Do this first!)
sudo ufw allow 22

# Check status
sudo ufw status
```

### 2. Disable Root Login

```bash
sudo nano /etc/ssh/sshd_config
```

Find and change:

```
PermitRootLogin no
```

Restart SSH:

```bash
sudo systemctl restart sshd
```

### 3. Set Up SSH Keys (Optional but Recommended)

From your local machine:

```bash
# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519

# Copy to server
ssh-copy-id telegrambot@your_server_ip
```

### 4. Protect Sensitive Files

```bash
chmod 600 ~/telegram-agent/.env
chmod 600 ~/telegram-agent/*.session
```

## Monitoring and Maintenance

### Check Resource Usage

```bash
# Memory and CPU
htop

# Or simpler version
top

# Disk usage
df -h
```

### Automatic Updates (Ubuntu)

```bash
# Install unattended-upgrades
sudo apt install unattended-upgrades

# Enable automatic security updates
sudo dpkg-reconfigure --priority=low unattended-upgrades
```

### Log Rotation

Logs are managed by systemd journal. To limit log size:

```bash
sudo nano /etc/systemd/journald.conf
```

Add/modify:

```ini
SystemMaxUse=100M
```

Restart journald:

```bash
sudo systemctl restart systemd-journald
```

## Backup Strategy

### Manual Backup

```bash
# From local machine
scp telegrambot@your_server_ip:~/telegram-agent/.env ./backup/
scp telegrambot@your_server_ip:~/telegram-agent/*.session ./backup/
```

### Automated Backup Script

Create `~/backup.sh`:

```bash
#!/bin/bash
DATE=$(date +%Y%m%d)
tar -czf ~/backups/telegram-agent-$DATE.tar.gz -C ~/telegram-agent .env *.session
# Keep only last 7 backups
find ~/backups/ -name "telegram-agent-*.tar.gz" -mtime +7 -delete
```

Make executable and add to cron:

```bash
chmod +x ~/backup.sh
crontab -e
```

Add line (run daily at 2 AM):

```
0 2 * * * /home/telegrambot/backup.sh
```

## Troubleshooting

### Service Won't Start

Check logs:

```bash
sudo journalctl -u telegram-agent -n 50
```

Common issues:

- Wrong paths in service file
- Missing environment variables
- Session file permissions

### High Memory Usage

The bot is lightweight (~50-100MB). If higher:

1. Check for memory leaks in logs
2. Restart the service: `sudo systemctl restart telegram-agent`

### Bot Stops Responding

1. Check service status: `sudo systemctl status telegram-agent`
2. View recent logs: `sudo journalctl -u telegram-agent -n 100`
3. Restart: `sudo systemctl restart telegram-agent`

### Lost SSH Access

Most VPS providers offer web-based console access:

- DigitalOcean: Droplet Console
- AWS: EC2 Instance Connect
- Linode: LISH Console

## Alternative: Using Screen or Tmux

If you don't want systemd, use `screen` or `tmux`:

### Using Screen

```bash
# Install screen
sudo apt install screen

# Start a new screen session
screen -S telegram-agent

# Activate venv and run bot
cd ~/telegram-agent
source venv/bin/activate
python main.py

# Detach: Press Ctrl+A then D

# Reattach later
screen -r telegram-agent
```

### Using Tmux

```bash
# Install tmux
sudo apt install tmux

# Start new session
tmux new -s telegram-agent

# Run bot
cd ~/telegram-agent
source venv/bin/activate
python main.py

# Detach: Press Ctrl+B then D

# Reattach
tmux attach -t telegram-agent
```

## Cost Optimization

### Free Tier Options

- **AWS EC2**: t2.micro (1 year free)
- **Google Cloud**: $300 credit
- **Oracle Cloud**: Always free tier (ARM instance)

### Shared Hosting

Some providers allow Python apps on shared hosting:

- **PythonAnywhere** (free tier available)
- **Heroku** (free dynos available)

## Next Steps

- [Docker Deployment](deploy-docker.md) - Alternative deployment method
- [Local Deployment](deploy-local.md) - Run on your computer
- [Main README](../README.md) - Usage and features

---

**Running into issues?** Check the [troubleshooting section](../SETUP.md#troubleshooting) or open a GitHub issue.
