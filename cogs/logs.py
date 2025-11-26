import discord
from discord.ext import commands
import re
class Logs(commands.Cog):
    """Cog central de monitoramento: menções, nicknames e palavras proibidas."""
    
    def __init__(self, bot):
        self.bot = bot

    # ------------------------
    # Detecta mensagens com menções ou palavras proibidas
    # ------------------------
    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return  # Ignora bots

        log_channel = discord.utils.get(message.guild.text_channels, name="logs")
        if not log_channel:
            return

        # Mensagens com menções em massa
        if "@everyone" in message.content or "@here" in message.content:
            embed = discord.Embed(
                title="🚨 Menção em Massa Detectada",
                description=message.content,
                color=discord.Color.orange()
            )
            embed.set_author(name=message.author.display_name, icon_url=message.author.avatar.url)
            embed.add_field(name="Canal", value=message.channel.mention)
            await log_channel.send(embed=embed)

        # Mensagens com links ou palavras proibidas
        forbidden_words = ["palavra1", "palavra2"]  # substitua pelas palavras que quer monitorar
        url_pattern = r'https?://[^\s]+'

        if any(word.lower() in message.content.lower() for word in forbidden_words) \
            or re.search(url_pattern, message.content):
            embed = discord.Embed(
                title="⚠ Conteúdo Suspeito Detectado",
                description=message.content,
                color=discord.Color.red()
            )
            embed.set_author(name=message.author.display_name, icon_url=message.author.avatar.url)
            embed.add_field(name="Canal", value=message.channel.mention)
            await log_channel.send(embed=embed)

    # ------------------------
    # Detecta mudanças de nickname
    # ------------------------
    @commands.Cog.listener()
    async def on_member_update(self, before, after):
        if before.nick == after.nick:
            return  # Nenhuma mudança de nickname

        log_channel = discord.utils.get(before.guild.text_channels, name="logs")
        if not log_channel:
            return

        embed = discord.Embed(
            title="Nickname Alterado",
            color=discord.Color.blurple()
        )
        embed.set_author(name=after.display_name, icon_url=after.avatar.url)
        embed.add_field(name="Antes", value=before.nick or before.name)
        embed.add_field(name="Depois", value=after.nick or after.name)
        await log_channel.send(embed=embed)


def setup(bot):
    bot.add_cog(Logs(bot))