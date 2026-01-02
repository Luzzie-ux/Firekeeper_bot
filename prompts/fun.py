import discord 
from discord.ext import commands
import aiohttp
import ssl
import certifi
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
        """Sends a random meme from Reddit."""
        try:
            # Criar contexto SSL que aceita certificados
            ssl_context = ssl.create_default_context()
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            
            # Usar API do Reddit para memes
            url = "https://meme-api.com/gimme"
            
            connector = aiohttp.TCPConnector(ssl=ssl_context)
            async with aiohttp.ClientSession(connector=connector) as session:
                async with session.get(url) as resp:
                    if resp.status != 200:
                        await ctx.send("Não consegui buscar um meme 😢")
                        return
                    data = await resp.json()
            
            if 'url' in data:
                embed = discord.Embed(title=data.get('title', 'Meme'), color=discord.Color.random())
                embed.set_image(url=data['url'])
                embed.set_footer(text=f"👍 {data.get('ups', 0)} | r/{data.get('subreddit', 'memes')}")
                await ctx.send(embed=embed)
            else:
                await ctx.send("Não encontrei nenhum meme 😢")
        except Exception as e:
            await ctx.send(f"Erro ao buscar meme: {str(e)}")

    @commands.command(name='quote')
    async def quote(self, ctx):
        """Sends a random motivational / funny quote."""
        try:
            # Criar contexto SSL que aceita certificados
            ssl_context = ssl.create_default_context()
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            
            connector = aiohttp.TCPConnector(ssl=ssl_context)
            async with aiohttp.ClientSession(connector=connector) as session:
                async with session.get("https://api.quotable.io/random") as resp:
                    if resp.status != 200:
                        await ctx.send("Não consegui buscar uma citação 😢")
                        return
                    data = await resp.json()
            
            content = data.get("content")
            author = data.get("author")
            
            if content and author:
                embed = discord.Embed(description=f'*"{content}"*', color=discord.Color.blue())
                embed.set_footer(text=f"— {author}")
                await ctx.send(embed=embed)
            else:
                await ctx.send("Não consegui obter uma citação 😢")
        except Exception as e:
            await ctx.send(f"Erro ao buscar citação: {str(e)}")
    
    ssl_context = ssl.create_default_context(cafile=certifi.where())
def setup(bot):
    bot.add_cog(Fun(bot))