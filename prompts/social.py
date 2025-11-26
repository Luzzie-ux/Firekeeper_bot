import discord 
from discord.ext import commands
class Social(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # | Comando               | Descrição                               |                           |
    # | --------------------- | --------------------------------------- | ------------------------- |
    # | `!poll [pergunta]     | [opções]`                               | Cria enquete com reações. |
    # | `!suggest [sugestão]` | Envia sugestão para um canal de ideias. |                           |
    # | `!joinme`             | Marca presença em um evento ou call.    |                           |

    @commands.command(name='poll')
    async def poll(self, ctx, *, poll_text: str):
        """Creates a poll with reactions."""
        parts = poll_text.split("|")
        if len(parts) < 3:
            await ctx.send("Use format:\n`!poll question | option1 | option2 | ...`")
            return
        
        question = parts[0].strip()
        options = [p.strip() for p in parts[1:]]

        if len(options) < 2:
            await ctx.send("Provide **at least 2 options**.")
            return
        if len(options) > 10:
            await ctx.send("Maximum **10 options** allowed.")
            return

        embed = discord.Embed(
            title="📊 Poll",
            description=question,
            color=discord.Color.orange()
        )

        emojis = ['1️⃣','2️⃣','3️⃣','4️⃣','5️⃣','6️⃣','7️⃣','8️⃣','9️⃣','🔟']

        for i, option in enumerate(options):
            embed.add_field(name=emojis[i], value=option, inline=False)

        msg = await ctx.send(embed=embed)

        for i in range(len(options)):
            await msg.add_reaction(emojis[i])

    @commands.command(name='suggest')
    async def suggest(self, ctx, *, suggestion: str):
        """Envia sugestão para um canal de ideias."""
        suggestion_channel_id = 1441863361363972106  
        channel = self.bot.fetch_channel(suggestion_channel_id)
        if channel is None:
            await ctx.send("Canal de sugestões não encontrado.")
            return

        embed = discord.Embed(title="Nova Sugestão", description=suggestion, color=discord.Color.blue())
        embed.set_author(name=ctx.author.display_name, icon_url=ctx.author.avatar.url)
        await channel.send(embed=embed)
        await ctx.send("Sua sugestão foi enviada com sucesso!")

    @commands.command(name='joinme')
    async def joinme(self, ctx):
        """Marca presença em um evento ou call."""
        await ctx.send(f"{ctx.author.mention} está pronto para se juntar! 🎉")

def setup(bot):
    bot.add_cog(Social(bot))