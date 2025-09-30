import os
import asyncio
import discord
from discord.ext import commands
from discord import app_commands
import yt_dlp

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Slash command tree
tree = bot.tree

# yt-dlp options for audio only
YDL_OPTIONS = {'format': 'bestaudio', 'noplaylist': False}
FFMPEG_OPTIONS = {'options': '-vn'}

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    try:
        synced = await tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(e)

@tree.command(name="play", description="Play a YouTube URL or playlist in voice channel")
async def play(interaction: discord.Interaction, url: str):
    if not interaction.user.voice:
        await interaction.response.send_message("You must be in a voice channel to use this command!", ephemeral=True)
        return

    channel = interaction.user.voice.channel
    vc = await channel.connect() if not interaction.guild.voice_client else interaction.guild.voice_client

    await interaction.response.send_message(f"Playing: {url}")

    loop = asyncio.get_event_loop()
    data = await loop.run_in_executor(None, lambda: yt_dlp.YoutubeDL(YDL_OPTIONS).extract_info(url, download=False))

    if 'entries' in data:  # Playlist
        for entry in data['entries']:
            audio_url = entry['url']
            vc.play(discord.FFmpegPCMAudio(audio_url, **FFMPEG_OPTIONS))
            while vc.is_playing():
                await asyncio.sleep(1)
    else:  # Single video
        audio_url = data['url']
        vc.play(discord.FFmpegPCMAudio(audio_url, **FFMPEG_OPTIONS))

@tree.command(name="stop", description="Stop playing and leave the channel")
async def stop(interaction: discord.Interaction):
    if interaction.guild.voice_client:
        await interaction.guild.voice_client.disconnect()
        await interaction.response.send_message("Stopped and left the channel!")
    else:
        await interaction.response.send_message("I'm not in a voice channel!", ephemeral=True)

bot.run(TOKEN)
