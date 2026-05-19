import os
import discord
import random
from discord.ext import commands
from dotenv import load_dotenv # type: ignore

load_dotenv()

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=".", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} está online!")

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong! Tô vivo, patrão.")

@bot.command()
async def dado(ctx):
    numero = random.randint(1, 6)
    await ctx.reply(f"🎲 Você tirou: **{numero}**")

@bot.command()
async def ship(ctx, user1: discord.Member, user2: discord.Member):

    ids = {user1.id, user2.id}

    # IDs bloqueados
    if ids == {1202404528939470860, 1476731464476266517}:

        admin_role = ctx.guild.get_role(1492543352208625664)
        admin_mention = admin_role.mention if admin_role else "@admin"

        await ctx.reply(
            f"🚨 ALERTA DO SISTEMA 🚨\n\n"
            f"{user1.mention} foi condenado por:\n"
            "📖 Art. 171.B do Código Penal digital\n"
            "💀 Crime: tentativa de .ship suspeita detectada.\n"
            f"🚔 {admin_mention} QAP.\n"
        )

        return

    porcentagem = random.randint(0, 100)

    frases = [
        "isso aí é caso de polícia.",
        "tem futuro... talvez.",
        "melhor nem tentar.",
        "o amor venceu.",
        "nem o ChatGPT explica isso.",
        "compatibilidade duvidosa."
    ]

    frase = random.choice(frases)

    await ctx.reply(
        f"💘 **Ship:** {user1.mention} + {user2.mention}\n"
        f"Compatibilidade: **{porcentagem}%**\n"
        f"{frase}"
    )

@bot.command(name="8ball")
async def eight_ball(ctx, *, pergunta=None):
    if pergunta is None:
        await ctx.reply("Pergunta alguma coisa né gênio. Ex: '.8ball vou namorar esse ano?'")
        return
    
    respostas = [
        "Sim!",
        "Não.",
        "Talvez.",
        "Com certeza!",
        "Nem sonhando.",
        "Pergunte novamente mais tarde.",
        "O universo disse: depende.",
        "A chance é baixa, mas nunca zero."
    ]

    await ctx.reply(f"🎱 {random.choice(respostas)}")

@bot.command()
async def avatar(ctx, membro: discord.Member = None):
    membro = membro or ctx.author

    embed = discord.Embed(
        title=f"Avatar de {membro.name}",
        color=discord.Color.purple()
    )

    embed.set_image(url=membro.display_avatar.url)

    await ctx.reply(embed=embed)

if TOKEN is None:
    print("Erro: TOKEN não encontrado. Verifique o arquivo .env.")
else:
    bot.run(TOKEN)