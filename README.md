# Playo WhatsApp Bot

WhatsApp bot that searches [Playo.co](https://playo.co) for sports courts. Send `/find` in any WhatsApp chat the bot is added to and it replies with available courts and prices.

## Architecture

Two services work together:

- **whatsapp-service** (Node.js) — connects to WhatsApp Web via `whatsapp-web.js`, forwards incoming `/find` messages to the Python bot, and sends replies back.
- **bot** (Python) — receives messages from the Node service, queries the Playo API, and returns results.

```
WhatsApp → whatsapp-service → bot (Python) → Playo API
                          ←                ←
```

## Setup

### 1. Configure

```bash
cp .env.example .env
# Edit .env if needed (WHATSAPP_CHAT_ID is optional)
```

### 2. Run with Docker

```bash
docker-compose up -d --build
```

On first run, the `whatsapp-service` will print a QR code to its logs. Scan it with WhatsApp to authenticate.

```bash
docker-compose logs -f whatsapp-service
```

Once you see `WhatsApp client ready`, the bot is live.

### 3. Run Locally (without Docker)

**Terminal 1 — Python bot:**
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
WHATSAPP_SERVICE_URL=http://localhost:3000 python bot.py
```

**Terminal 2 — Node WhatsApp service:**
```bash
cd whatsapp-service
npm install
BOT_INCOMING_URL=http://localhost:5000/wa-incoming node index.js
```

## Usage

In any WhatsApp chat where the bot's number is present, send:

```
/find koramangala 7pm tomorrow
/find hsr layout 7:30pm today
/find baner 8am monday sport=football
/find indiranagar city=bangalore
/find area=kothrud time=6pm date=2026-03-01 sport=tennis
```

**Date formats:** today, tomorrow, mon–sun, feb10, 10feb, YYYY-MM-DD

**Sports:** badminton (default), football, cricket, tennis, squash, basketball, tabletennis, volleyball, swimming

**Cities:** pune (default), bangalore, mumbai, delhi, hyderabad, chennai, kolkata, gurgaon, noida

## Deploy to Hetzner VPS

```bash
ssh root@your-server-ip
git clone <your-repo-url> playo-whatsapp-bot
cd playo-whatsapp-bot
cp .env.example .env
docker-compose up -d --build
docker-compose logs -f whatsapp-service  # scan the QR code
```

### Update / Redeploy

```bash
ssh root@your-server-ip
cd playo-whatsapp-bot
git pull
docker-compose up -d --build
```

### View Logs

```bash
docker-compose logs -f bot               # Python bot logs
docker-compose logs -f whatsapp-service  # WhatsApp client logs
```

## Notes

- The WhatsApp session is persisted in a Docker volume (`whatsapp_session`) so you only need to scan the QR code once.
- The bot responds to any `/find` message in any chat, whether sent by you or received from others.
- If the `whatsapp-service` restarts and the session is lost, just scan the QR code again.
