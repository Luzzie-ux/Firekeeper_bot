import discord 
from discord.ext import commands
class Roles(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.SELFROLE_BLACKLIST = [
            "Mod team",
            "Registrando...",
            "Não registrado",
            "Novo membro",
            "Gerente de Eventos",
            "Helper / Suporte"
        ]

    # | Comando             | Descrição                                              |
    # | ------------------- | ------------------------------------------------------ |
    # | `!selfrole [cargo]` | Usuário adiciona ou remove um cargo de autoatribuição. |
    # | `!roles list`       | Mostra cargos disponíveis para autoatribuição.         |
    # | `!roleinfo [cargo]` | Mostra ID, cor e número de membros do cargo.           |
    
    

    @commands.command(name='selfrole')
    async def selfrole(self, ctx, *, role_name: str):
        """User adds or removes a role from themselves, except blacklisted roles."""
        guild = ctx.guild
        role = discord.utils.get(guild.roles, name=role_name)

        if role is None:
            await ctx.send(f"❌ Role '{role_name}' not found.")
            return

        # Check blacklist
        if role.name in self.SELFROLE_BLACKLIST:
            await ctx.send(f"⛔ The role **{role.name}** cannot be self-assigned.")
            return

        # Ensure bot can manage the role
        if role.position >= ctx.guild.me.top_role.position:
            await ctx.send("⚠ I cannot manage that role (role is above my highest role).")
            return

        # Add/remove role
        if role in ctx.author.roles:
            await ctx.author.remove_roles(role)
            await ctx.send(f" Removed role **{role.name}** from {ctx.author.mention}.")
        else:
            await ctx.author.add_roles(role)
            await ctx.send(f" Added role **{role.name}** to {ctx.author.mention}.")


    @commands.command(name='roleslist')
    async def roleslist(self, ctx):
        """Shows roles that users can self-assign (excluding blacklist)."""
        guild = ctx.guild
        available = [
            role.name
            for role in guild.roles
            if role.name not in self.SELFROLE_BLACKLIST and role.name != "@everyone"
        ]

        if not available:
            await ctx.send("No self-assignable roles available.")
            return

        await ctx.send(
            "🎭 **Self-assignable roles:**\n" + ", ".join(available)
        )

    @commands.command(name='roleinfo')
    async def roleinfo(self, ctx, *, role_name: str):
        """Mostra ID, cor e número de membros do cargo."""
        guild = ctx.guild
        role = discord.utils.get(guild.roles, name=role_name)
        if role is None:
            await ctx.send(f"Cargo '{role_name}' não encontrado.")
            return
        embed = discord.Embed(title=f"Informações do Cargo: {role.name}", color=role.color)
        embed.add_field(name="ID", value=role.id, inline=False)
        embed.add_field(name="Cor", value=str(role.color), inline=False)
        embed.add_field(name="Número de Membros", value=len(role.members), inline=False)
        await ctx.send(embed=embed)
    
def setup(bot):
    bot.add_cog(Roles(bot))