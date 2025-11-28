import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import random
import string
import wikipedia

load_dotenv()
token = 'TOKEN'

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)






@bot.event
async def on_ready():




    return

async def on_message(message):
    if message.author == bot.user:
        return

@bot.command()
async def commandlist(ctx):
    await ctx.send("commands: !help, !schizomode, !hello, !coinman, !alcoholpoisoning, !wiki, !yourmother")

@bot.command()
async def schizomode(ctx):
    
    possible_characters = string.ascii_letters + string.digits
    random_char = random.choice(possible_characters)
    await ctx.send(random_char)

@bot.command()
async def hello(ctx):
    ctx.reply('hello')

@bot.command()
async def coinman(ctx):
    embed = discord.Embed()
    embed.set_image(url='https://media.discordapp.net/attachments/1405724595096522793/1406170021968740404/cp0azqa8lajf1.png?ex=68a17d62&is=68a02be2&hm=c7d459ac1805af4fe3d92332a6713c1c1276244c1c0fcfcd23c19a352b333cc7&=&format=webp&quality=lossless&width=846&height=930')
    await ctx.send(embed=embed)

@bot.command()
async def alcoholpoisoning(ctx):
    alc = discord.Embed()
    alc.set_image(url='https://media.discordapp.net/attachments/1405724595096522793/1406160315397443614/image.png?ex=68a17458&is=68a022d8&hm=61add373af11334260d482c964083359561e1b297932a38f7ea3222757fd784c&=&format=webp&quality=lossless&width=754&height=451')
    await ctx.send(embed=alc)

@bot.command(name='wiki')
async def wiki_search(ctx, *, query):
    try:
        summary = wikipedia.summary(query, sentences=3) # Get 3 sentences
        await ctx.send(f"**{query.title()}**: {summary}")
    except wikipedia.exceptions.PageError:
        await ctx.send(f"Could not find a Wikipedia page for '{query}'.")
    except wikipedia.exceptions.DisambiguationError as e:
        await ctx.send(f"'{query}' is ambiguous. Please be more specific. Options: {', '.join(e.options[:5])}...") # Show top 5 options
    except Exception as e:
        await ctx.send(f"An error occurred: {e}")
@bot.command()
async def yourmother(ctx):
    await ctx.send('your mother!')

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
