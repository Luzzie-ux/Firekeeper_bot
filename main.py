import os
import json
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

@bot.command()
@commands.has_permissions(manage_roles=True)
async def addrole(ctx: commands.Context):
    guild = ctx.guild

    with open("roles.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    for cargo in data["cargos"]:
        # pular itens que são apenas comentários
        if "_comentario" in cargo:
            continue

        nome = cargo["nome"]

        # verificar se o cargo tem cor definida
        if "cor" in cargo:
            cor = discord.Color(int(cargo["cor"], 16))
            await guild.create_role(name=nome, colour=cor)
        else:
            # criar cargo sem cor
            await guild.create_role(name=nome)
        
    await ctx.send("✔ Todos os cargos do JSON foram criados com sucesso!")

@bot.command()
@commands.has_permissions(manage_roles=True)
async def getid(ctx: commands.Context):
    guild = ctx.guild

    with open("roles.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    role_ids = {}

    for cargo in data["cargos"]:
        # pular comentários do JSON
        if "_comentario" in cargo:
            continue

        nome = cargo["nome"]

        # procurar o cargo no servidor
        role = discord.utils.get(guild.roles, name=nome)

        if role:  # se o cargo existe, salva o ID
            role_ids[nome] = role.id
        else:
            await ctx.send(f"⚠ Cargo não encontrado: {nome}")

    # salvar IDs em JSON
    with open("role_ids.json", "w", encoding="utf-8") as f:
        json.dump(role_ids, f, indent=4)

    await ctx.send("✔ IDs coletados com sucesso! Salvos em role_ids.json")

@bot.command()
@commands.has_permissions(manage_roles=True)
async def addrole(ctx: commands.Context):
    guild = ctx.guild

    with open("roles.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    for cargo in data["cargos"]:
        # pular itens que são apenas comentários
        if "_comentario" in cargo:
            continue

        nome = cargo["nome"]

        # verificar se o cargo tem cor definida
        if "cor" in cargo:
            cor = discord.Color(int(cargo["cor"], 16))
            await guild.create_role(name=nome, colour=cor)
        else:
            # criar cargo sem cor
            await guild.create_role(name=nome)
        
    await ctx.send("✔ Todos os cargos do JSON foram criados com sucesso!")

@bot.command()
@commands.has_permissions(manage_roles=True)
async def getid(ctx: commands.Context):
    guild = ctx.guild

    with open("roles.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    role_ids = {}

    for cargo in data["cargos"]:
        # pular comentários do JSON
        if "_comentario" in cargo:
            continue

        nome = cargo["nome"]

        # procurar o cargo no servidor
        role = discord.utils.get(guild.roles, name=nome)

        if role:  # se o cargo existe, salva o ID
            role_ids[nome] = role.id
        else:
            await ctx.send(f"⚠ Cargo não encontrado: {nome}")

    # salvar IDs em JSON
    with open("role_ids.json", "w", encoding="utf-8") as f:
        json.dump(role_ids, f, indent=4)

    await ctx.send("✔ IDs coletados com sucesso! Salvos em role_ids.json")

#----------------------------------------------
@bot.slash_command( #help command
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