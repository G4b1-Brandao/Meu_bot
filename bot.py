#Público-alvo: Pessoas engajadas com o meio ambiente Perfil: Já se preocupam com sustentabilidade e querem aprender mais.
from discord.ext import commands
import discord

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

tempo_decomposicao = {
    "papel": "De 3 a 6 meses. Produzir papel reciclado reduz o impacto ambiental.",
    "garrafa pet": "Mais de 400 anos. Prefira reutilizar ou reciclar.",
    "vidro": "Mais de 4.000 anos. Pode ser reciclado infinitamente.",
    "lata de aluminio": "200 a 500 anos. A reciclagem economiza até 95% de energia."
}

@bot.event
async def on_ready():
    print(f"EcoConhecimento conectado como {bot.user}")

@bot.command()
async def impacto(ctx, *, item):
    item = item.lower()

    if item in tempo_decomposicao:
        await ctx.send(f"🌍 Impacto ambiental do '{item}':\n{tempo_decomposicao[item]}")
    else:
        await ctx.send("Não há dados disponíveis para esse item ainda.")

bot.run("SEU_TOKEN_AQUI")
