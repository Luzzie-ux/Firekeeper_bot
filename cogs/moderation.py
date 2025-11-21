import discord 
from discord.ext import commands
from datetime import datetime, timedelta

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # ------------------------
    # Clear Messages (done)
    # ------------------------
    @commands.slash_command(
        name="clear",
        description="Clears messages in the channel."
    )
    @commands.has_permissions(manage_messages=True)
    async def clear(self, interaction, amount: int = 1):
        await interaction.response.send_message(f"Deleting {amount} messages...", ephemeral=True)
        await interaction.channel.purge(limit=amount)

    # ------------------------
    # Lock Channel 
    # ------------------------
    @commands.slash_command(
        name="lock",
        description="Locks the current channel, preventing members from sending messages."
    )
    @commands.has_permissions(manage_channels=True)
    async def lock(self, interaction):
        overwrite = interaction.channel.overwrites_for(interaction.guild.default_role)
        overwrite.send_messages = False
        await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
        await interaction.response.send_message(f"{interaction.channel.mention} has been locked.", ephemeral=True)
    
    # ------------------------
    # Unlock Channel
    # ------------------------
    @commands.slash_command(
        name="unlock",
        description="Unlocks the current channel, allowing members to send messages."
    )
    @commands.has_permissions(manage_channels=True)
    async def unlock(self, interaction):
        overwrite = interaction.channel.overwrites_for(interaction.guild.default_role)
        overwrite.send_messages = True
        await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
        await interaction.response.send_message(f"{interaction.channel.mention} has been unlocked.", ephemeral=True)
    
    # ------------------------
    # Timeout
    # ------------------------
    @commands.slash_command(
        name="timeout",
        description="send a warning to a specific user, putting them into timeout."
    )
    @commands.has_permissions(moderate_members=True)
    async def timeout(self, interaction, member: discord.Member, duration: int, reason: str = "No reason provided"):
        
        until = discord.utils.utcnow() + timedelta(minutes=duration)
        await member.timeout(until=until, reason=reason)
        
        embed = discord.Embed(
            title="Shame Corner",
            description=f"{member.mention} has been put in timeout for **{duration} minutes**.\nReason: {reason}",
            color=discord.Color.dark_gray()  # Added () - this was missing
        )
        await interaction.response.send_message(embed=embed)

    # ------------------------
    # Warning
    # ------------------------
    @commands.Cog.listener()
    async def on_member_update(self, before: discord.Member, after: discord.Member):
        if before.communication_disabled_until is None and after.communication_disabled_until is not None:
            try:
                await after.send("Watch yourself, you are on the blacklist")
            except discord.Forbidden:
                pass
        elif before.communication_disabled_until is not None and after.communication_disabled_until is None:
            try:
                await after.send("Your timeout has been removed. Behave!")
            except discord.Forbidden:
                pass

    # ------------------------
    # Kick
    # ------------------------
    @commands.slash_command(
        name="kick",
        description="Kicks a chosen member from the server."
    )
    @commands.has_permissions(kick_members=True)
    async def kick(self, interaction, member: discord.Member, reason: str = "No reason provided"):  # REMOVED *
        await member.kick(reason=reason)
        
        embed = discord.Embed(
            title="Member Kicked",
            description=f"{member.mention} has been kicked.",
            color=discord.Color.orange()  # Added ()
        )
        embed.add_field(name="Reason", value=reason)
        await interaction.response.send_message(embed=embed)

    # ------------------------
    # Ban
    # ------------------------
    @commands.slash_command(
        name="ban",
        description="Ban a member from the server."
    )
    @commands.has_permissions(ban_members=True)
    async def ban(self, interaction, member: discord.Member, reason: str = "No reason provided"):  # REMOVED *
        await member.ban(reason=reason)

        embed = discord.Embed(
            title="Member Banned",
            description=f"{member.mention} has been banned.",
            color=discord.Color.red()
        )
        embed.add_field(name="Reason", value=reason)
        await interaction.response.send_message(embed=embed)

    # ------------------------
    # Unban
    # ------------------------
    @commands.slash_command(
        name="unban",
        description="Unbans a previously banned member."
    )
    @commands.has_permissions(ban_members=True)
    async def unban(self, interaction, user_id: str):
        user = await self.bot.fetch_user(int(user_id))
        await interaction.guild.unban(user)
        await interaction.response.send_message(f"{user.name} has been unbanned.")

def setup(bot):
    bot.add_cog(Moderation(bot))