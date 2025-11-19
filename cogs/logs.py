import discord 
from discord.ext import commands

class Logs(commands.Cog): #all of this should be in the Logs channel in the server
    def __init__(self, bot):
        self.bot = bot
    # ------------------------
    # Shows sent messages
    # ------------------------

    # ------------------------
    # Shows sent images
    # ------------------------

    # ------------------------
    # Shows edited messages
    # ------------------------

    # ------------------------
    # Shows edited images
    # ------------------------

    # ------------------------
    # Shows deleted images
    # ------------------------

    # ------------------------
    # Shows deleted messages
    # ------------------------

    # ------------------------
    # Shows moderation changes
    # ------------------------

def setup(bot):
    bot.add_cog(Logs(bot))