import discord 
from discord.ext import commands

class Logs(commands.Cog): #all of this should be in the Logs channel in the server
    def __init__(self, bot):
        self.bot = bot
    # ------------------------
    # Shows sent messages
    # ------------------------
    @commands.Cog.listener()
    async def on_message(self, message): 
        if message.author.bot:
            return  # Ignore messages from bots

        log_channel = discord.utils.get(message.guild.text_channels, name="logs")
        if log_channel:
            embed = discord.Embed(
                title="Message Sent",
                description=message.content,
                color=discord.Color.blue()
            )
            embed.set_author(name=message.author.display_name, icon_url=message.author.avatar.url)
            embed.add_field(name="Channel", value=message.channel.mention)
            await log_channel.send(embed=embed)

    # ------------------------
    # Shows sent images
    # ------------------------
        if message.attachments:
            log_channel = discord.utils.get(message.guild.text_channels, name="logs")
            if log_channel:
                for attachment in message.attachments:
                    if any(attachment.filename.lower().endswith(ext) for ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp']):
                        embed = discord.Embed(
                            title="Image Sent",
                            color=discord.Color.blue()
                        )
                        embed.set_author(name=message.author.display_name, icon_url=message.author.avatar.url)
                        embed.add_field(name="Channel", value=message.channel.mention)
                        embed.set_image(url=attachment.url)
                        await log_channel.send(embed=embed)
    
def setup(bot):
    bot.add_cog(Logs(bot))