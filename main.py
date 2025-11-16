import os

import discord 
from discord.ext import commands

import dotenv 
from dotenv import load_dotenv
load_dotenv()

# Load environment variables from .env file
TOKEN = os.getenv('DISCORD_BOT_TOKEN')
GUILD_ID = os.getenv('DISCORD_GUILD_ID')

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

#initialize bot events
@bot.event
async def on_ready():
    print(f'Bot is ready. Logged in as {bot.user}') 

@bot.command() 
async def ola(ctx):
    await ctx.send('Hello! I am your Firekeeper. How can I assist you today?')

@bot.slash_command( #shows commands avaible
    name = "help",
    description="nominates the things it can do",
    guild_ids= [GUILD_ID]
)
async def help(ctx):
    await ctx.respond ('Currently I can only say hello and ask for what you need, Ashen One.')

class View(discord.ui.View): #class that makes a button exist
    @discord.ui.button(label="Click Me!", style=discord.ButtonStyle.primary, custom_id="my_button")
    async def button_callback(self, button, interaction):
        await interaction.response.send_message("You clicked the button!", ephemeral=True) # Ephemeral makes the response visible only to the user
    
    # Command to send the message with buttons
@bot.slash_command(
    name = "button",
    description = "Displaying a button", 
    guild_ids= [GUILD_ID]
)
async def myButton (interaction: discord.Interaction):
    await interaction.response.send_message(view=View())

bot.run(TOKEN)

