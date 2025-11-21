import discord 
from discord.ext import commands, option
from datetime import datetime, timedelta


class Moderation(commands.cog):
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
    async def clear (self, interaction, amount: int = 1):
        await interaction.respond(f"Deleting {amount} messages...", ephemeral=True)
        await interaction.channel.purge(limit=amount)

    # ------------------------
    # Lock Channel 
    # ------------------------
    @commands.slash_command(
        name="lock",
        description="Locks the current channel, preventing members from sending messages."
    )
    @commands.has_permissions(manage_channels=True)
    async def lock (self, interaction):
        overwrite = interaction.channel.overwrites_for(interaction.guild.default_role)
        overwrite.send_messages = False
        await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
        await interaction.respond(f"{interaction.channel.mention} has been locked.", ephemeral=True)
    # ------------------------
    # Unlock Channel
    # ------------------------
    @commands.slash_command(
            name="unlock",
            description="Unlocks the current channel, allowing members to send messages."
    )
    @commands.has_permissions(manage_channels=True)
    async def unlock (self, interaction):
        overwrite = interaction.channel.overwrites_for(interaction.guild.default_role)
        overwrite.send_messages = True
        await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
        await interaction.respond(f"{interaction.channel.mention} has been unlocked.", ephemeral=True)
    # ------------------------
    # Timeout (done)
    # ------------------------
    @commands.slash_command(
        name="timeout",
        description="send a warning to a specific user, putting them into timeout."
    )
    @commands.has_permissons(timeout_members=True)
    async def timeout (self, interaction, member: discord.Member, duration: int, reason: str= "No reason provided"):
        
        until = datetime.timezone.utc() + timedelta(minutes=5)
        await member.timeout(until=until, reason=reason)
        await interaction.send(f"{member.mention} has been put in the shame corner because {reason}, for **{duration} minutes**")

        embed = discord.Embed(
            title="Shame Corner",
            description=f"{member.mention} has been put in timeout.",
            color=discord.Color.gray
        )
        await interaction.followup.send(embed=embed)

    # ------------------------
    # Warning (half done, missing kicked and last warning texts)
    # ------------------------
    @commands.Cog.listener()
    async def on_member_update(self, before: discord.Member, after: discord.Membe):
        if before.communication_disabled_until is None and after.communication_disabled_until is not None:
            # Member was just timed out
            try:
                await after.send("Watch yourself, you are on the blacklist")
            except discord.Forbidden:
                # Can't DM them
                pass

            # (Optional) Check for timeout being removed
        elif before.communication_disabled_until is not None and after.communication_disabled_until is None:
            try:
                await after.send("Your timeout has been removed. Behave!")
            except discord.Forbidden:
                pass

    # ------------------------
    # Kick (done)
    # ------------------------
    @commands.slash_command(
            name="Kick",
            description="Kicks a chosen member from the server."
    )
    @commands.has_permissions(kick_members=True)
    async def kick (self, interaction, member: discord.Member, *, reason="No reason provided"):
        await member.kick(reason=reason)
        await interaction.send(f"{member} has been kicked. Reason: {reason}")

        embed = discord.Embed(
            title="Member Kicked",
            description=f"{member.mention} has been kicked.",
            color=discord.color.orange
        )
        if reason:
            embed.add.field(name="Reason", value=reason)

        await interaction.followup.send(embed=embed, ephemeral=True)

    # ------------------------
    # Ban (done)
    # ------------------------
    @commands.slash_command(
            name="Ban",
            description="Ban a member from the server."
    )
    @commands.has_permissions(ban_members=True)
    async def ban (self, interaction, member: discord.Member, *, reason="No reason provided"):
        await member.ban(reason=reason)
        await interaction.send(f"{member} has been banned. Reason: {reason}")

        embed = discord.Embed(
            title="Member Banned",
            description=f"{member.mention} has been banned.",
            color=discord.Color.red()
        )
        if reason:
            embed.add_field(name="Reason", value=reason)

        await interaction.followup.send(embed=embed, ephemeral=True)

    # ------------------------
    # Unban (not done)
    # ------------------------
    @commands.slash_command(
            name="Unban",
            description="Unbans a previous banned member."
    )
    @commands.has_permissions(unban_members=True)
    async def unban (self, interaction, user):
        await user.unban()

def setup(bot):
    bot.add_cog(Moderation(bot))