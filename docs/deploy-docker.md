# 🐳 Docker Deployment Guide

This guide explains how to deploy the Telegram AI Agent using Docker and Docker Compose.

## Prerequisites

- **Docker** installed ([Get Docker](https://docs.docker.com/get-docker/))
- **Docker Compose** installed (usually comes with Docker Desktop)
- Configured `.env` file (see [SETUP.md](../SETUP.md))

## Quick Start

### 1. Clone and Configure

```bash
git clone https://github.com/yourusername/telegram-agent.git
cd telegram-agent

# Copy and configure environment variables
cp .env.example .env
# Edit .env with your credentials
```

### 2. Build and Run

```bash
# Build the image
docker-compose build

# Start the container in background
docker-compose up -d
```

### 3. Verify

```bash
# Check logs
docker-compose logs -f

# You should see:
# ✅ All systems ready!
```

Message your bot on Telegram to test!

## Commands

### Start the Bot

```bash
docker-compose up -d
```

### Stop the Bot

```bash
docker-compose down
```

### View Logs

```bash
# Follow logs in real-time
docker-compose logs -f

# View last 100 lines
docker-compose logs --tail=100
```

### Restart the Bot

```bash
docker-compose restart
```

### Update to Latest Version

```bash
git pull
docker-compose build
docker-compose up -d
```

## First Run Authentication

On the **first run**, you need to authenticate your Telegram account:

```bash
# Run interactively to enter phone number and verification code
docker-compose run --rm telegram-agent
```

Follow the prompts:

1. Enter your phone number (with country code)
2. Enter the verification code from Telegram
3. Enter 2FA password if enabled

After authentication, press `Ctrl+C` and run normally:

```bash
docker-compose up -d
```

The session will be saved and you won't need to authenticate again.

## Session Persistence

Session files are mounted as volumes to persist authentication:

```yaml
volumes:
  - ./bot_session.session:/app/bot_session.session
  - ./userbot_session.session:/app/userbot_session.session
```

**Important**: These files contain your authentication. Keep them secure!

## Troubleshooting

### "Container exits immediately"

Check logs:

```bash
docker-compose logs
```

Common causes:

- Missing environment variables in `.env`
- Invalid credentials
- Session file issues

### "Can't connect to Telegram"

1. Check your internet connection
2. Verify API credentials in `.env`
3. Try rebuilding: `docker-compose build --no-cache`

### "Contact not found"

Contacts are synced on startup. Restart to refresh:

```bash
docker-compose restart
```

### Reset Authentication

If session is corrupted:

```bash
# Stop container
docker-compose down

# Delete session files
rm *.session *.session-journal

# Start fresh
docker-compose run --rm telegram-agent
```

## Advanced Configuration

### Custom Docker Compose

Create `docker-compose.override.yml` for custom settings:

```yaml
version: "3.8"

services:
  telegram-agent:
    # Use different container name
    container_name: my-telegram-bot

    # Custom restart policy
    restart: always

    # Resource limits
    deploy:
      resources:
        limits:
          cpus: "0.5"
          memory: 256M
```

### Production Deployment

For production use:

1. **Use Docker Swarm or Kubernetes** for orchestration
2. **Mount .env as a secret** instead of copying
3. **Set up monitoring** (Prometheus, Grafana)
4. **Configure backup** for session files
5. **Use a reverse proxy** if exposing any endpoints

### Environment Variables as Docker Secrets

Instead of `.env` file, use Docker secrets:

```bash
# Create secrets
echo "your_api_id" | docker secret create tg_api_id -
echo "your_api_hash" | docker secret create tg_api_hash -

# Update docker-compose.yml to use secrets
```

## Backup and Restore

### Backup

```bash
# Backup configuration and sessions
tar -czf telegram-agent-backup.tar.gz .env *.session
```

### Restore

```bash
# Extract backup
tar -xzf telegram-agent-backup.tar.gz

# Start container
docker-compose up -d
```

## Resource Usage

Typical resource consumption:

- **Memory**: 50-100 MB
- **CPU**: <5% (idle), ~10% (processing)
- **Disk**: ~50 MB (image) + sessions

## Logs Management

Logs are stored using Docker's JSON logging driver with rotation:

```yaml
logging:
  driver: "json-file"
  options:
    max-size: "10m"
    max-file: "3"
```

This keeps the 3 most recent log files, max 10MB each.

## Security Best Practices

1. **Never commit `.env`** to version control
2. **Restrict file permissions**:
   ```bash
   chmod 600 .env
   chmod 600 *.session
   ```
3. **Use read-only mounts** where possible
4. **Run as non-root user** (update Dockerfile)
5. **Scan images** for vulnerabilities:
   ```bash
   docker scan telegram-agent:latest
   ```

## Next Steps

- [VPS Deployment](deploy-vps.md) - Deploy to a cloud server
- [Local Deployment](deploy-local.md) - Run without Docker
- [Main README](../README.md) - Usage and features

---

**Need help?** Open an issue on GitHub or check the [troubleshooting section](../SETUP.md#troubleshooting).
