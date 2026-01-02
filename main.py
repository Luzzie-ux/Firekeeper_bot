import os
import io
import json
import discord 
from discord.ext import commands
import dotenv 
from dotenv import load_dotenv
load_dotenv()

# Load environment variables from .env file
TOKEN = os.getenv('DISCORD_BOT_TOKEN')
GUILD_ID = os.getenv('DISCORD_GUILD_ID')

print(f"TOKEN exists: {TOKEN is not None}")
print(f"GUILD_ID: {GUILD_ID}")
print(f"GUILD_ID type: {type(GUILD_ID)}")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.reactions = True
intents.guilds = True
bot = commands.Bot(command_prefix='!', intents=intents)

#initialize bot events
@bot.event
async def on_ready():
    print(f'Bot is ready. Logged in as {bot.user}')
    print('------')
    print (f'Bot token: {TOKEN}')  # Print the bot token to verify it's loaded correctly
    print (f'Guild ID: {GUILD_ID}')  # Print the guild ID to verify it's loaded correctly

@bot.event
async def on_member_join(member):
    print(f"✓ Member joined: {member.name}")

#----------------------------------------------
# comando de bot com prefixo "!"
@bot.command() 
async def ola(ctx: commands.Context):
    nome = ctx.author.name
    await ctx.reply(f'Hello, {nome}! I am your Firekeeper. How can I assist you today?')

#----------------------------------------------
@bot.slash_command( #help command
    name = "help",
    description="Shows the commands avaible to the user",
    guild_ids= [GUILD_ID]
)
async def help(ctx):
    await ctx.respond("Very well. Then touch the darkness within me. Take nourishment from these sovereignless souls.")
    embed = discord.Embed(
        title="Help Menu",
        description="Here are the commands you can use:",
        color=discord.Color.blue()
    )
    embed.add_field (name="/help | !help", value="Mostra esta mensagem | !help = mostra comandos com prefixo [!]", inline=False)
    embed.add_field (name="/clear <amount>", value="Clears a number of messages", inline=False)
    embed.add_field (name="/lock", value="Locks the current channel", inline=False)
    embed.add_field (name="/unlock", value="Unlocks the current channel", inline=False)
    embed.add_field (name="/timeout <member> <duration> <reason>", value="Puts a member in timeout", inline=False)
    embed.add_field (name="/kick <member> <reason>", value="Kicks a member from the server", inline=False)
    embed.add_field (name="/ban <member> <reason>", value="Bans a member from the server", inline=False)
    embed.add_field (name="/unban <member>", value="Unbans a member from the server", inline=False)
    embed.add_field (name="\nMore commands coming soon!", value="Stay tuned!", inline=False)
    await ctx.send (embed=embed)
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
#----------------------------------------------

extensions = [
    'cogs.automod', 
    'cogs.del_logs', 
    'cogs.moderation', 
    'cogs.edit_logs', 
    'cogs.logs', 
    'cogs.role_logs',
    'prompts.warns',
    'prompts.social',
    'prompts.roles',
    'prompts.info',
    'prompts.fun'
    ]

for extension in extensions:
    try:
        bot.load_extension(extension)
        print(f"✓ Loaded {extension}")
    except Exception as e:
        print(f"✗ Failed to load {extension}: {e}")

bot.run(TOKEN)
