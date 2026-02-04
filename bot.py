import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'로그인됨: {bot.user}')

@bot.command()
async def 삣삐(ctx):
    await ctx.send("삣삐")

import os
bot.run(os.getenv("DISCORD_TOKEN"))

