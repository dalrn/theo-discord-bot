import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.typing = False
intents.presences = False # needed for vhelp and commands

client = commands.Bot(command_prefix="v", intents=intents)

client.remove_command("help")

@client.group(invoke_without_command=True)
async def help(ctx):
    await ctx.send("This is the main help menu.\nUse `vhelp ping` for more details.")

@help.command()
async def ping(ctx):
    await ctx.send("The `vping` command shows the bot's latency.")

@client.command()
async def ping(ctx):
    await ctx.send(f"Latency is {round(client.latency * 1000)}ms")

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
client.run(TOKEN)