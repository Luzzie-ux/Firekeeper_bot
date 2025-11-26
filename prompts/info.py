import discord 
from discord.ext import commands
import time
class Info(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.bot.start_time = time.time()

    # | Comando           | Descrição                               |
    # | ----------------- | --------------------------------------- |
    # | `!userinfo @user` | Mostra informações do usuário (ID, nickname, cargos, status).    |
    # | `!serverinfo`     | Mostra informações do servidor (membros, canais, criação, dono). |
    # | `!avatar @user`   | Mostra o avatar do usuário.                                      |
    # | `!roles @user`    | Lista todos os cargos que o usuário possui.                      |
    # | `!ping`           | Mostra o ping do bot.                                            |
    # | `!uptime`         | Mostra quanto tempo o bot está online.                           |

    @commands.command(name='userinfo')
    async def userinfo(self, ctx, member: discord.Member):
        """Mostra informações do usuário (ID, nickname, cargos, status)."""
        roles = [role.name for role in member.roles if role.name != "@everyone"]
        embed = discord.Embed(title=f"Informações de {member}", color=discord.Color.blue())
        embed.add_field(name="ID", value=member.id, inline=False)
        embed.add_field(name="Nickname", value=member.nick or "Nenhum", inline=False)
        embed.add_field(name="Cargos", value=", ".join(roles) if roles else "Nenhum", inline=False)
        embed.add_field(name="Status", value=str(member.status).title(), inline=False)
        await ctx.send(embed=embed)
    
    @commands.command(name='serverinfo')
    async def serverinfo(self, ctx):
        """Mostra informações do servidor (membros, canais, criação, dono)."""
        guild = ctx.guild
        embed = discord.Embed(title=f"Informações do Servidor: {guild.name}", color=discord.Color.green())
        embed.add_field(name="Membros", value=guild.member_count, inline=False)
        embed.add_field(name="Canais", value=len(guild.channels), inline=False)
        embed.add_field(name="Criado em", value=guild.created_at.strftime("%d/%m/%Y"), inline=False)
        embed.add_field(name="Dono", value=str(guild.owner), inline=False)
        await ctx.send(embed=embed)

    @commands.command(name='avatar')
    async def avatar(self, ctx, member: discord.Member):
        """Mostra o avatar do usuário."""
        embed = discord.Embed(title=f"Avatar de {member}", color=discord.Color.purple())
        embed.set_image(url=member.avatar.url)
        await ctx.send(embed=embed)
    
    @commands.command(name='userroles')
    async def roles(self, ctx, member: discord.Member):
        """Lista todos os cargos que o usuário possui."""
        roles = [role.name for role in member.roles if role.name != "@everyone"]
        roles_list = ", ".join(roles) if roles else "Nenhum"
        await ctx.send(f"Cargos de {member}: {roles_list}")
    
    @commands.command(name='ping')
    async def ping(self, ctx):
        """Mostra o ping do bot."""
        latency = round(self.bot.latency * 1000)  # Convert to milliseconds
        await ctx.send(f"Pong! Latência: {latency}ms")
    
    @commands.command(name='uptime')
    async def uptime(self, ctx):
        """Mostra quanto tempo o bot está online."""
        import time
        current_time = time.time()
        uptime_seconds = int(current_time - self.bot.start_time)
        hours, remainder = divmod(uptime_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        await ctx.send(f"O bot está online há {hours}h {minutes}m {seconds}s")
    
def setup(bot):
    bot.add_cog(Info(bot))