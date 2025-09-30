# 🎶 Discord Music Bot

![Discord](https://img.shields.io/badge/Discord-Bot-7289DA?logo=discord\&logoColor=white) ![Python](https://img.shields.io/badge/Python-3.11-blue) ![Docker](https://img.shields.io/badge/Docker-Container-blue)

A **sleek, slash-command ready Discord bot** that streams YouTube playlists as audio directly into your voice channels. Perfect for chill sessions, coding jams, or just showing off your dev skills in your server. 🚀

---

## Features

* 🎵 **Play YouTube videos or entire playlists** using `/play <url>`
* ⏹️ **Stop playback** and leave the voice channel with `/stop`
* ⚡ Runs **fully inside Docker** — no messy Python setups!
* ✅ Slash commands for modern Discord experience

---

## Setup & Installation

1. **Clone the repo**

```bash
git clone https://github.com/HimanshuPatil2001/discord-music-bot.git
cd discord-music-bot
```

2. **Create a `.env` file** (keep your token safe!)

```
DISCORD_TOKEN=YOUR_BOT_TOKEN_HERE
```

3. **Build the Docker image**

```bash
docker build -t discord-music-bot .
```

4. **Run the bot**

```bash
docker run --env-file .env discord-music-bot
```

Your bot should now be **online** and ready to join your server! 🎉

---

## Inviting the Bot to Your Server

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications) → Your App → OAuth2 → URL Generator
2. Select scopes: `bot` and `applications.commands`
3. Bot permissions: `Connect`, `Speak`, `Use Slash Commands`
4. Copy the generated URL, open it in your browser, and invite your bot!

---

## Tech Stack

* **Python 3.11** + `discord.py` / `discord-py-interactions`
* **yt-dlp** for YouTube audio extraction
* **FFmpeg** for streaming audio to voice channels
* **Docker** for containerized deployment

---

## Notes

* Keep your bot token private — never push it to GitHub!
* Supports both **single videos** and **full playlists**.
* Slash commands may take a few minutes to sync the first time.

---

## Fun Tip

You can have your bot running in **Docker on a tiny VPS** and have a personal music DJ in your server 24/7. 😎

---

Made with ❤️ by **Himanshu Patil**
