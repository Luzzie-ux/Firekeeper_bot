import discord
from discord.ext import commands
import re
from config import FORBIDDEN_WORDS, BLACKLISTED_URLS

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

        # Check for forbidden words
        message_lower = message.content.lower()
        found_forbidden_word = None
        
        for word in FORBIDDEN_WORDS:
            # Use word boundaries to avoid false positives
            pattern = r'\b' + re.escape(word.lower()) + r'\b'
            if re.search(pattern, message_lower):
                found_forbidden_word = word
                break
        
        # Check for blacklisted URLs
        found_blacklisted_url = False
        for pattern in BLACKLISTED_URLS:
            if re.search(pattern, message.content, re.IGNORECASE):
                found_blacklisted_url = True
                break

        # Log if forbidden content found
        if found_forbidden_word or found_blacklisted_url:
            embed = discord.Embed(
                title="⚠ Conteúdo Suspeito Detectado",
                description=f"```{message.content[:1000]}```",  # Truncate long messages
                color=discord.Color.red()
            )
            embed.set_author(name=message.author.display_name, icon_url=message.author.avatar.url)
            embed.add_field(name="Canal", value=message.channel.mention, inline=True)
            embed.add_field(name="Usuário ID", value=message.author.id, inline=True)
            
            if found_forbidden_word:
                embed.add_field(name="Razão", value="Palavra proibida detectada", inline=False)
            if found_blacklisted_url:
                embed.add_field(name="Razão", value="Link suspeito detectado", inline=False)
            
            embed.timestamp = discord.utils.utcnow()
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
            title="📝 Nickname Alterado",
            color=discord.Color.blurple()
        )
        embed.set_author(name=after.display_name, icon_url=after.avatar.url)
        embed.add_field(name="Antes", value=before.nick or before.name, inline=True)
        embed.add_field(name="Depois", value=after.nick or after.name, inline=True)
        embed.timestamp = discord.utils.utcnow()
        await log_channel.send(embed=embed)


def setup(bot):
    bot.add_cog(Logs(bot))