import discord 
from discord.ext import commands

class RoleLogs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    # ------------------------
    # Shows role changes
    # ------------------------
    @commands.Cog.listener()
    async def on_member_update(self, before, after):
        log_channel = discord.utils.get(before.guild.text_channels, name="logs")
        if not log_channel:
            return

        # Check for role changes
        before_roles = set(before.roles)
        after_roles = set(after.roles)

        added_roles = after_roles - before_roles
        removed_roles = before_roles - after_roles

        for role in added_roles:
            embed = discord.Embed(
                title="Role Added",
                description=f"{role.name} was added to {after.mention}.",
                color=discord.Color.green()
            )
            embed.set_author(name=after.display_name, icon_url=after.avatar.url)
            await log_channel.send(embed=embed)

        for role in removed_roles:
            embed = discord.Embed(
                title="Role Removed",
                description=f"{role.name} was removed from {after.mention}.",
                color=discord.Color.red()
            )
            embed.set_author(name=after.display_name, icon_url=after.avatar.url)
            await log_channel.send(embed=embed)

def setup(bot):
    bot.add_cog(RoleLogs(bot))