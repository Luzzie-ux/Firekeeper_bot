import discord
from config import ROLES 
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
            "Helper / Suporte",
            "Temp Admin",
            "Bot",
            "FemRobocop 2000",
            "Fire keeper"
        ]

    # | Comando               | Descrição                               |                           |
    # | --------------------- | --------------------------------------- | ------------------------- |
    # | `/cm`                 | Cria a mensagem de cargos por reação.   | (Apenas uma vez)          |
    # | `!roleinfo [cargo]`   | Mostra tudo sobre o cargo               |                           |
    
    @commands.slash_command(
        name="cm",
        description="Creates the reaction role message (only once)."
    )
    @commands.has_permissions(administrator=True)
    async def cm(self, interaction):
        from config import REACTION_ROLE_MESSAGE_ID

        if REACTION_ROLE_MESSAGE_ID != 0:
            await interaction.response.send_message(
                "❌ Reaction role message already exists.",
                ephemeral=True
            )
            return
        
        # Main embed
        embed = discord.Embed(
            title="Escolha seus Cargos!",
            description="Reaja com os emojis abaixo para receber seus cargos!\n"
                       "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
            color=0x9B59B6  # Purple color
        )
        
        # Set thumbnail (you can use server icon or custom image)
        embed.set_thumbnail(url=interaction.guild.icon.url if interaction.guild.icon else None)
        
        emojis = []
        
        # Categorize roles
        orientation_roles = []
        gender_roles = []
        
        for role_name, data in ROLES.items():
            if not isinstance(data, dict):
                continue

            emoji = self.bot.get_emoji(data["emoji_id"])
            if not emoji:
                continue

            # Categorize based on role name
            if role_name in ["Heterossexual", "Gay", "Lésbica", "Bissexual", "Assexual", 
                           "Arromântico", "Demiromântico", "Demissexual", "Poliafetivo", 
                           "Panssexual", "Questionando", "Prefiro não dizer"]:
                orientation_roles.append((role_name, emoji))
            elif role_name in ["Feminino", "Masculino", "Trans", "Não-binário", 
                             "Gênero fluido", "Agênero", "Bigênero", "Pangênero"]:
                gender_roles.append((role_name, emoji))
            
            emojis.append(emoji)

        # Add Orientation section
        if orientation_roles:
            orientation_text = "\n".join([f"{emoji} **{name}**" for name, emoji in orientation_roles])
            embed.add_field(
                name=" Orientação Sexual",
                value=orientation_text,
                inline=False
            )
            embed.add_field(name="\u200b", value="", inline=False)  # Spacer
        
        # Add Gender section
        if gender_roles:
            gender_text = "\n".join([f"{emoji} **{name}**" for name, emoji in gender_roles])
            embed.add_field(
                name="Identidade de Gênero",
                value=gender_text,
                inline=False
            )

        # Add footer
        embed.set_footer(
            text="Clique nas reações para adicionar/remover cargos • Fire Keeper Bot",
            icon_url=interaction.bot.user.avatar.url if interaction.bot.user.avatar else None
        )

        await interaction.response.send_message(embed=embed)
        message = await interaction.followup.send(embed=embed, wait=True)

        for emoji in emojis:
            await message.add_reaction(emoji)

    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload: discord.RawReactionActionEvent):
        # ignora bots
        if payload.user_id == self.bot.user.id:
            return

        from config import REACTION_ROLE_MESSAGE_ID

        # só reage à mensagem correta
        if payload.message_id != REACTION_ROLE_MESSAGE_ID:
            return

        guild = self.bot.get_guild(payload.guild_id)
        if not guild:
            return

        member = guild.get_member(payload.user_id)
        if not member:
            return

        # verifica se o emoji é válido
        for data in ROLES.values():
            if not isinstance(data, dict):
                continue

            if payload.emoji.id == data["emoji_id"]:
                role = guild.get_role(data["role_id"])
                if role:
                    await member.add_roles(role, reason="Reaction role")
                return
    
    @commands.Cog.listener()
    async def on_raw_reaction_remove(self, payload: discord.RawReactionActionEvent):
        from config import REACTION_ROLE_MESSAGE_ID

        if payload.message_id != REACTION_ROLE_MESSAGE_ID:
            return

        guild = self.bot.get_guild(payload.guild_id)
        if not guild:
            return

        member = guild.get_member(payload.user_id)
        if not member:
            return

        for data in ROLES.values():
            if not isinstance(data, dict):
                continue

            if payload.emoji.id == data["emoji_id"]:
                role = guild.get_role(data["role_id"])
                if role:
                    await member.remove_roles(role, reason="Reaction role")
                return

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