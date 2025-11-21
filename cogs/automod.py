import discord 
from discord.ext import commands

class AutoMod(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # ------------------------
    # Welcomes new members (server message + DM)
    # ------------------------
    @commands.Cog.listener() 
    async def on_member_join(self,member: discord.Member):
        canal= self.bot.get_channel(1440743534926893137)
        if canal:
            await canal.send (f"{member.mention} Welcome to the Firelink Shrine Ashen One! How can I be of use today?")
        else:
            print("channel not found.")
        try:
            await member.send(f"Welcome to The Bonfire {member.name}, we hope you have fun and may the flames guide thee.")
    
            embed = discord.Embed(
                title="Welcome New Member!",
                color=discord.Color.purple()
            )
            await member.send(embed=embed)

        except discord.Forbidden:
            print(f"Could not DM {member.name} (DMs closed).")
    # ------------------------
    # Says farewell to users that leaved or got kicked out
    # ------------------------
    @commands.Cog.listener() 
    async def on_member_remove(self,member):
        canal= self.bot.get_channel(1440743534926893137)
        if canal:
            await canal.send (f"{member.mention} Farewell Ashen One, may the flames guide thee.")
        else:
            print("channel not found.")
        
def setup(bot):
    bot.add_cog(AutoMod(bot))