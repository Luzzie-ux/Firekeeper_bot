import discord 
from discord.ext import commands
import os
import dotenv 
from dotenv import load_dotenv
load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)
TOKEN = os.getenv('DISCORD_BOT_TOKEN')
@bot.event
async def on_ready():
    print(f'Bot is ready. Logged in as {bot.user}') 

@bot.command(name='ping')
async def ping(ctx):
    await ctx.send('Pong!')

@bot.command()
async def test(ctx, arg):
    await ctx.send(arg)

@bot.command()
async def echo(ctx, *, message: str):
    await ctx.send(message)
    
@bot.slash_command(
    name="first_slash",
    description="This is the first slash command",
  guild_ids=[1437905258591289496]
)
async def first_slash(ctx): 
    await ctx.respond("You executed the slash command!")

@bot.slash_command(
name="second_slash",
    description="This is the second slash command",
    guild_ids=[1437905258591289496]
)
async def second_slash(ctx):
    await ctx.respond(f"You executed the second slash command!")

@bot.slash_command(
    name="third_slash",
    description="This is the third slash command",
    guild_ids=[1437905258591289496]
)
async def third_slash(ctx):
    await ctx.respond(f"You executed the third slash command!")

bot.run(TOKEN)

