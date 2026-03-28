import discord
from discord.ext import commands 
from app import get_password

permisos=discord.Intents.default()
permisos.message_content=True


harvis=commands.Bot(command_prefix="/",intents=permisos)

@harvis.event
async def on_ready():
    print("botsito esta en linea ve adiscord")

@harvis.command()
async def hola(ctx):
    await ctx.send("hola como estas bienvenido,en que te puedo ayudar ")



@harvis.command()
async def chau(ctx):
    await ctx.send("adios amigo/a!")


@harvis.command()
async def cualestucolorfavorito(ctx):
    await ctx.send("mi color favorito es el azul!")


@harvis.command()
async def password(ctx):
    await ctx.send("ingresa la longitud de la contraseña para generarla")
    def verificar(message):
        return ctx.author==message.author

    longitud=await harvis.wait_for("message", check=verificar,timeout=60)
    longitud=int(longitud.content)

    resultado = get_password(longitud)
    await ctx.send(resultado)
