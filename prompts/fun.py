import discord 
from discord.ext import commands
import aiohttp
class Fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # | Comando             | Descrição                                           |
    # | ------------------- | --------------------------------------------------- |
    # | `!say [mensagem]`   | Bot repete a mensagem fornecida.                    |
    # | `!8ball [pergunta]` | Responde aleatoriamente tipo “Sim, Não, Talvez...”. |
    # | `!coin`             | Lança uma moeda (cara ou coroa).                    |
    # | `!roll [número]`    | Rola um dado de 1 a X.                              |
    # | `!meme`             | Envia meme aleatório.                               |
    # | `!quote`            | Envia frase motivacional ou engraçada.              |

    @commands.command(name='say')
    async def say(self, ctx, *, message: str):
        """Bot repete a mensagem fornecida."""
        await ctx.send(message)

    @commands.command(name='8ball')
    async def eight_ball(self, ctx, *, question: str):
        """Responde aleatoriamente tipo “Sim, Não, Talvez...”."""
        import random
        responses = ["Sim", "Não", "Talvez", "Com certeza", "Duvido", "Provavelmente"]
        await ctx.send(f"Pergunta: {question}\nResposta: {random.choice(responses)}")

    @commands.command(name='coin')
    async def coin(self, ctx):
        """Lança uma moeda (cara ou coroa)."""
        import random
        result = random.choice(["Cara", "Coroa"])
        await ctx.send(f"O resultado é: {result}")

    @commands.command(name='roll')
    async def roll(self, ctx, number: int):
        """Rola um dado de 1 a X."""
        import random
        result = random.randint(1, number)
        await ctx.send(f"Você rolou: {result}")

    @commands.command(name='meme')
    async def meme(self, ctx):
        """Sends a random meme (image/GIF)."""
        # Using a public meme API
        url = "https://api.pymeme.repl.co/"  # or "/random" endpoint
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                if resp.status != 200:
                    await ctx.send("Could not fetch meme 😢")
                    return
                data = await resp.json()
        meme = data.get("meme")
        if not meme or "image url" not in meme:
            await ctx.send("No meme found 😢")
            return
        image_url = meme["image url"]
        await ctx.send(image_url)

    @commands.command(name='quote')
    async def quote(self, ctx):
        """Sends a random motivational / funny quote."""
        async with aiohttp.ClientSession() as session:
            async with session.get("https://api.quotable.io/random") as resp:
                if resp.status != 200:
                    await ctx.send("Could not fetch quote 😢")
                    return
                data = await resp.json()
        content = data.get("content")
        author = data.get("author")
        if content and author:
            await ctx.send(f'"{content}" — {author}')
        else:
            await ctx.send("Could not get a quote 😢")
    
def setup(bot):
    bot.add_cog(Fun(bot))