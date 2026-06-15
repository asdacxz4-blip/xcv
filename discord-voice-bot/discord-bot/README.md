# 🎙️ Discord Voice Bot

A simple Discord bot that joins your voice channel and stays there until you tell it to leave.

---

## Setup

### 1. Create a Discord Bot

1. Go to https://discord.com/developers/applications
2. Click **New Application** → give it a name
3. Go to the **Bot** tab → click **Add Bot**
4. Under **Token**, click **Reset Token** and copy it
5. Scroll down and enable these **Privileged Gateway Intents**:
   - ✅ Server Members Intent
   - ✅ Message Content Intent
6. Click **Save Changes**

### 2. Invite the Bot to Your Server

1. Go to the **OAuth2 → URL Generator** tab
2. Check **bot** under Scopes
3. Under Bot Permissions, check:
   - ✅ Send Messages
   - ✅ Read Messages/View Channels
   - ✅ Connect
   - ✅ Speak
4. Copy the generated URL and open it in your browser to add the bot to your server

### 3. Configure the Token

Open `.env` and paste your token:
```
DISCORD_TOKEN=your_actual_token_here
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

> **Note:** On some systems you may also need `libopus`. On Linux: `sudo apt install libopus0`. On macOS: `brew install opus`.

### 5. Run the Bot

```bash
python bot.py
```

You should see: `✅ Logged in as YourBot#1234`

---

## Commands

| Command   | Description                                 |
|-----------|---------------------------------------------|
| `!join`   | Bot joins your current voice channel        |
| `!leave`  | Bot disconnects from the voice channel      |
| `!move`   | Move the bot to your current voice channel  |
| `!status` | Check which channel the bot is in           |
| `!commands` | Show all commands                         |

---

## Keeping It Running 24/7

To keep the bot online permanently, you can:
- Run it on a VPS (e.g. DigitalOcean, Linode)
- Use a free service like Railway.app or Fly.io
- Run it in a `screen` or `tmux` session on a server
