import discord
from discord.ext import commands

class edit_logs(commands.cogs):
    def __init__(self, bot):
        self.bot = bot

    # ------------------------
    # Shows edited messages
    # ------------------------
    @commands.Cog.listener()
    async def on_message_edit(self, before, after):
        if before.author.bot:
            return  # Ignore messages from bots

        log_channel = discord.utils.get(before.guild.text_channels, name="logs")
        if log_channel:
            embed = discord.Embed(
                title="Message Edited",
                color=discord.Color.orange()
            )
            embed.set_author(name=before.author.display_name, icon_url=before.author.avatar.url)
            embed.add_field(name="Channel", value=before.channel.mention)
            embed.add_field(name="Before", value=before.content or "No content")
            embed.add_field(name="After", value=after.content or "No content")
            await log_channel.send(embed=embed)

    # ------------------------
    # Shows edited images
    # ------------------------
        before_attachments = {att.url for att in before.attachments if any(att.filename.lower().endswith(ext) for ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'])}
        after_attachments = {att.url for att in after.attachments if any(att.filename.lower().endswith(ext) for ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'])}

        new_attachments = after_attachments - before_attachments
        if new_attachments:
            log_channel = discord.utils.get(before.guild.text_channels, name="logs")
            if log_channel:
                for url in new_attachments:
                    embed = discord.Embed(
                        title="Image Edited",
                        color=discord.Color.orange()
                    )
                    embed.set_author(name=before.author.display_name, icon_url=before.author.avatar.url)
                    embed.add_field(name="Channel", value=before.channel.mention)
                    embed.set_image(url=url)
                    await log_channel.send(embed=embed)

def setup(bot):
    bot.add_cog(edit_logs(bot))