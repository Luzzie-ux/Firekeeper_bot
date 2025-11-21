# Source - https://stackoverflow.com/a
# Posted by Łukasz Kwieciński
# Retrieved 2025-11-18, License - CC BY-SA 4.0
from discord.ext import commands

class SomeCog(commands.Cog): #ainda fazer
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def foo(self, ctx):
        raise commands.CommandInvokeError("Something went wrong")

    async def cog_command_error(self, ctx, error):
        # Handle the errors from the cog here
        if isinstance(error, commands.CommandInvokeError):
            await ctx.send("Whatever")

def setup(bot):
    bot.add_cog(SomeCog(bot))
