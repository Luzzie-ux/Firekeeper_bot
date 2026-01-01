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
        print(f"Canal found: {canal}")
    
        if canal:
            await canal.send (f"{member.mention}")

            embed = discord.Embed(
                title=f"Bem vindo/a {member.name} !",
                color=discord.Color.purple()
            )
            embed .add_field(name="Greetings, Ashen One!", value="We're thrilled to have you join our community. Prepare to embark on an epic journey!")
            embed .add_field(name="Introductions", value="Feel free to introduce yourself to the community!")
            embed .add_field(name="Server Info", value="Check out the #info channel for server guidelines and important information.")
            embed .add_field(name="Getting Started", value="Be sure to check out the #rules and #announcements channels to stay updated.")
            embed .set_thumbnail(url=member.avatar.url)
            await canal.send (embed=embed)
        else:
            print("channel not found.")
        try:
            embed = discord.Embed(
                title="Our journey begins today!",
                color=discord.Color.purple()
            )
            embed .add_field(name=(f"Welcome to The Bonfire {member.name}"), value="we hope you have fun and may the flames guide thee.")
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
            await canal.send (f"{member.mention}")

            embed = discord.Embed(
                title=f"Goodbye {member.name} !",
                color=discord.Color.purple()
            )
            embed .add_field(name="Farewell, Ashen One!", value="We're sad to see you go. May your journey ahead be filled with light and hope.")
            embed .set_thumbnail(url=member.avatar.url)
            await canal.send (embed=embed)
        else:
            print("channel not found.")
        
def setup(bot):
    bot.add_cog(AutoMod(bot))