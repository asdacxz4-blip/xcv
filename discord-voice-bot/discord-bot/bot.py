import discord
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user} (ID: {bot.user.id})")
    print("Bot is ready. Use !join to summon it to your voice channel.")


@bot.command(name="join")
async def join(ctx):
    """Join the voice channel you're currently in."""
    if ctx.author.voice is None:
        await ctx.send("❌ You need to be in a voice channel first!")
        return

    channel = ctx.author.voice.channel

    # Already connected to this channel
    if ctx.voice_client and ctx.voice_client.channel == channel:
        await ctx.send(f"✅ Already in **{channel.name}**!")
        return

    # Move to the new channel if already connected elsewhere
    if ctx.voice_client:
        await ctx.voice_client.move_to(channel)
        await ctx.send(f"➡️ Moved to **{channel.name}**!")
    else:
        await channel.connect()
        await ctx.send(f"🔊 Joined **{channel.name}**! I'll stay here until you tell me to `!leave`.")


@bot.command(name="leave")
async def leave(ctx):
    """Disconnect the bot from the voice channel."""
    if ctx.voice_client is None:
        await ctx.send("❌ I'm not in any voice channel.")
        return

    channel_name = ctx.voice_client.channel.name
    await ctx.voice_client.disconnect()
    await ctx.send(f"👋 Left **{channel_name}**. See you next time!")


@bot.command(name="status")
async def status(ctx):
    """Check if the bot is in a voice channel."""
    if ctx.voice_client and ctx.voice_client.is_connected():
        await ctx.send(f"📍 Currently in **{ctx.voice_client.channel.name}**.")
    else:
        await ctx.send("💤 Not connected to any voice channel. Use `!join` to bring me in!")


@bot.command(name="move")
async def move(ctx):
    """Move the bot to your current voice channel."""
    if ctx.author.voice is None:
        await ctx.send("❌ You need to be in a voice channel for me to move to!")
        return

    if ctx.voice_client is None:
        await ctx.send("❌ I'm not connected anywhere. Use `!join` first.")
        return

    channel = ctx.author.voice.channel
    await ctx.voice_client.move_to(channel)
    await ctx.send(f"➡️ Moved to **{channel.name}**!")


@bot.command(name="commands")
async def list_commands(ctx):
    """Show all available commands."""
    embed = discord.Embed(
        title="🤖 Voice Bot Commands",
        color=discord.Color.blurple()
    )
    embed.add_field(name="!join", value="Join your current voice channel", inline=False)
    embed.add_field(name="!leave", value="Disconnect from the voice channel", inline=False)
    embed.add_field(name="!move", value="Move to your current voice channel", inline=False)
    embed.add_field(name="!status", value="Check which channel the bot is in", inline=False)
    await ctx.send(embed=embed)


bot.run(TOKEN)
