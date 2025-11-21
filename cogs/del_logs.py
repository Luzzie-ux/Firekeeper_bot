import discord
from discord.ext import commands

class del_logs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # ------------------------
    # Shows deleted images
    # ------------------------
    @commands.Cog.listener()
    async def on_message_delete(self, message): 
        if message.author.bot:
            return  # Ignore messages from bots

        # Define log_channel ONCE at the top
        log_channel = discord.utils.get(message.guild.text_channels, name="logs")
        if not log_channel:
            return  # No log channel found, exit early

        # Handle image attachments
        if message.attachments:
            for attachment in message.attachments:
                if any(attachment.filename.lower().endswith(ext) for ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp']):
                    embed = discord.Embed(
                        title="Image Deleted",
                        color=discord.Color.red()
                    )
                    embed.set_author(name=message.author.display_name, icon_url=message.author.avatar.url)
                    embed.add_field(name="Channel", value=message.channel.mention)
                    embed.set_image(url=attachment.url)
                    await log_channel.send(embed=embed)
        
        # Handle text messages (always runs now)
        if message.content:  # Only log if there's actual text content
            embed = discord.Embed(
                title="Message Deleted",
                description=message.content,
                color=discord.Color.red()
            )
            embed.set_author(name=message.author.display_name, icon_url=message.author.avatar.url)
            embed.add_field(name="Channel", value=message.channel.mention)
            await log_channel.send(embed=embed)

def setup(bot):
    bot.add_cog(del_logs(bot))