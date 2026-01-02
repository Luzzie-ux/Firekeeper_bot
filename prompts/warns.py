import discord
from discord.ext import commands
import datetime
import json

class Warns(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # | Comando        | Descrição                                                                                 |
    # | -------------- | ----------------------------------------------------------------------------------------- |
    # | `!warns @user` | Mostra quantas advertências o usuário recebeu e motivos (precisa de um sistema de warns). |

    # ------------------------
    # Warn Helper Function
    # ------------------------
    async def add_warn(self, member: discord.Member, reason: str):
        """Adiciona uma advertência ao usuário no JSON"""
        warn_entry = {
            "reason": reason,
            "date": datetime.datetime().strftime("%Y-%m-%d %H:%M:%S")
        }

        try:
            with open("warns.json", "r") as f:
                warns_data = json.load(f)
        except FileNotFoundError:
            warns_data = {}

        user_warns = warns_data.get(str(member.id), [])
        user_warns.append(warn_entry)
        warns_data[str(member.id)] = user_warns

        with open("warns.json", "w") as f:
            json.dump(warns_data, f, indent=4)


    # ------------------------
    # Warning Command
    # ------------------------
    @commands.slash_command(
        name="warning",
        description="Adds a warning to a specific user."
    )
    @commands.has_permissions(moderate_members=True)
    async def warning(self, interaction, member: discord.Member, reason: str = "No reason provided"):
        await self.add_warn(member, reason)
        await interaction.response.send_message(f"⚠ {member.mention} has been warned for: {reason}")
    
    
    # ------------------------
    # Timeout Listener
    # ------------------------
    @commands.Cog.listener()
    async def on_member_update(self, before: discord.Member, after: discord.Member):
        guild = after.guild
        role = discord.utils.get(guild.roles, name="Em Warn")
        
        # Usuário entrou em timeout
        if before.communication_disabled_until is None and after.communication_disabled_until is not None:
            try:
                await after.send("Watch yourself, you are on the blacklist")
            except discord.Forbidden:
                pass

            # Adiciona warn no JSON
            await self.add_warn(after, "Timeout recebido")

            # Adiciona cargo
            if role:
                await after.add_roles(role)

        # Usuário saiu do timeout
        elif before.communication_disabled_until is not None and after.communication_disabled_until is None:
            # Remove cargo
            if role:
                await after.remove_roles(role)

            try:
                await after.send("Your timeout has been removed. Behave!")
            except discord.Forbidden:
                pass

    # ------------------------
    # Show Warnings
    # ------------------------
    @commands.command(name='warns')
    async def warns(self, ctx, member: discord.Member = None):
        """Mostra quantas advertências o usuário recebeu e motivos."""
        if member is None:
            await ctx.send("Por favor, mencione um usuário válido.")
            return

        try:
            with open("warns.json", "r") as f:
                warns_data = json.load(f)
        except FileNotFoundError:
            warns_data = {}

        user_warns = warns_data.get(str(member.id), [])

        if not user_warns:
            await ctx.send(f"{member.mention} não possui advertências.")
            return

        embed = discord.Embed(
            title=f"Advertências de {member}",
            color=discord.Color.red(),
            timestamp=datetime.datetime()
        )
        embed.set_author(name=str(member), icon_url=member.avatar.url)
        embed.set_footer(text="Sistema de advertências")

        for i, warn in enumerate(user_warns, start=1):
            reason = warn.get("reason", "Não informado")
            date = warn.get("date", "Data desconhecida")
            embed.add_field(name=f"Advertência {i}", value=f"Motivo: {reason}\nData: {date}", inline=False)

        await ctx.send(embed=embed)

        
def setup(bot):
    bot.add_cog(Warns(bot))