from inspect import getclosurevars
from itertools import count
from logging import error, exception, info
from pydoc import describe
from re import A
import discord
import asyncio
from discord import message
from discord import colour
from discord import FFmpegPCMAudio
from discord.utils import get
from discord.channel import VoiceChannel
from discord.embeds import Embed
from discord.ext import commands,tasks
from discord.ext.commands.core import cooldown
from googlesearch import search
import random
import os
import wikipedia
import youtube_dl
from chatbot import Chat, register_call

client = commands.Bot(command_prefix= 'v')
client.remove_command('help')

@client.group(invoke_without_command=True, name='help')
async def my_help(ctx):
    em = discord.Embed(title = 'Hi!', description = "I'm Theo, Andalan's in-development testing bot. Here's a list of things I can do.\nFor more info about a command, type `vhelp [command]`.", color = discord.Color.purple())

    em.add_field(name='**Fun**', value='8ball\nrps\nttt')
    em.add_field(name='**Useful**', value='ping\ngoogle')
    em.add_field(name='**Miscellaneous**', value='say')
    em.add_field(name= '**Reactions**', value='hug\npat')
    em.add_field(name= '**Anime**', value='anime\ncharacter\nlyrics\naninews')

    em.set_image(url= 'https://i.pinimg.com/736x/84/04/10/840410d5fa5dd5c06722e212fb130dad.jpg')

    await ctx.send(embed = em)

@my_help.command(aliases=['8ball'])
async def _8ball(ctx, *, _8ball=str):
    em = discord.Embed(title='8ball', description='Ask something and let the magic 8ball answer.')
    em.add_field(name='**Syntax**', value='`v8ball [question]`')
    await ctx.send(embed=em)
@my_help.command()
async def rps(ctx):
    em = discord.Embed(title='RPS', description='Play a game of rock-paper-scissors with me!')
    em.add_field(name='**Syntax**', value='`vrps`')
    await ctx.send(embed=em)
@my_help.command(name = 'ping')
async def ping(ctx):
    em = discord.Embed(title='Ping', description='Get my ping latency.')
    em.add_field(name='**Syntax**', value='`vping`')
    await ctx.send(embed=em)
@my_help.command()
async def google(ctx):
    em = discord.Embed(title='Google', description='Browse anything on Google and get the top 5 results.')
    em.add_field(name='**Syntax**', value='`vgoogle [query]`')
    await ctx.send(embed=em)
@my_help.command()
async def say(ctx):
    em = discord.Embed(title='say', description='Make me say something. *Anything.*')
    em.add_field(name='**Syntax**', value='`vsay [something]`')
    await ctx.send(embed=em)
@my_help.command()
async def ban(ctx):
    em = discord.Embed(title='ban', description='Ban someone from this server.')
    em.add_field(name='**Syntax**', value='`vban [user]`')
    await ctx.send(embed=em)
@my_help.command()
async def kick(ctx):
    em = discord.Embed(title='kick', description='Kick someone from this server.')
    em.add_field(name='**Syntax**', value='`vkick [user]`')
    await ctx.send(embed=em)
@my_help.command()
async def ttt(ctx):
    em = discord.Embed(title='ttt', description='Play a game of tictactoe with another member.')
    em.add_field(name='**Syntax**', value='`vttt [player1] [player2]`\n*While in game*: `vplace [tile number]`')
    await ctx.send(embed=em)
@my_help.command()
async def hug(ctx):
    em = discord.Embed(title='hug', description='Hug someone (no homo) through anime characters.')
    em.add_field(name='**Syntax**', value='`vhug [user]`')
    await ctx.send(embed=em)
@my_help.command()
async def pat(ctx):
    em = discord.Embed(title='pat', description='Pat someone through anime characters.')
    em.add_field(name='**Syntax**', value='`vpat [user]`')
    await ctx.send(embed=em)
@my_help.command()
async def anime(ctx):
    em = discord.Embed(title='anime', description='Get details of an anime.')
    em.add_field(name='**Syntax**', value='`vanime [anime title]`')
    await ctx.send(embed=em)
@my_help.command()
async def lyrics(ctx):
    em = discord.Embed(title='lyrics', description='Get the lyrics of an anime opening.')
    em.add_field(name='**Syntax**', value='`vlyrics [song title]\nvlyricsenglish [song title]\nvlyricskanji [song title]`')
    await ctx.send(embed=em)
@my_help.command()
async def aninews(ctx):
    em = discord.Embed(title='aninews', description='Show the latest anime news.')
    em.add_field(name='**Syntax**', value='`vaninews`')
    await ctx.send(embed=em)




@client.command(aliases=['Ping'])
@commands.cooldown(1,5,commands.BucketType.user)
async def ping(ctx, ping=str):
    await ctx.send(f'Latency is {round(client.latency * 1000)}ms')


#kick and ban

@client.command()
async def kick(ctx, member: discord.Member, *, reason=None):
        await ctx.message.delete()
        await member.kick(reason=reason)

@client.command()
async def ban(ctx, member: discord.Member, *, reason=None):
        await ctx.message.delete()
        await member.ban(reason=reason)


#wikipedia

#tictactoe

player1 = ''
player2 = ''
turn = ''
gameOver = True

board = []

winningconditions = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
]

@client.command()
@commands.cooldown(1,20,commands.BucketType.user)
async def ttt(ctx, p1: discord.Member, p2: discord.Member, aliases= ['tictactoe']):
    global count
    global player1
    global player2
    global turn
    global gameOver


    if gameOver:
        global board
        board = [":white_large_square:", ":white_large_square:", ":white_large_square:",
                 ":white_large_square:", ":white_large_square:", ":white_large_square:",
                 ":white_large_square:", ":white_large_square:", ":white_large_square:"]
        turn = ''
        gameOver = False
        count = 0

        player1=p1
        player2=p2

        line = ''
        for x in range(len(board)):
            if x == 2 or x == 5 or x == 8:
                line += '' + board[x]
                await ctx.send(line)
                line= ''
            else:
                line += '' + board[x]

        num = random.randint(1, 2)
        if num == 1:
            turn = player1
            await ctx.send("<@" + str(player1.id) + "> goes first.")
        elif num == 2:
            turn = player2
            await ctx.send("<@" + str(player2.id) + "> goes first.")
        
    else:
        await ctx.send(f'A game is still going, finish it before starting a new one :pray:')

@client.command()
async def place(ctx, pos: int):
    global turn
    global player1
    global player2
    global board
    global count
    global gameOver

    if not gameOver:
        mark = ''
        if turn == ctx.author:
            if turn == player1:
                mark = ':negative_squared_cross_mark:'
            elif turn == player2:
                mark = ':o2:'
            if 0 < pos < 10 and board [pos - 1] == ':white_large_square:':
                board[pos - 1] = mark
                count += 1

                line = ''
                for x in range(len(board)):
                    if x == 2 or x == 5 or x == 8:
                        line += '' + board[x]
                        await ctx.send(line)
                        line = ''
                    else:
                        line += '' + board[x]

                checkWinner(winningconditions, mark)
                print(count)  
                if gameOver == True:
                    await ctx.send(mark + f' wins!')
                elif count >= 9:
                    gameOver = True
                    await ctx.send(f'Damn it\'s a tie.')
                
                if turn == player1:
                    turn = player2
                elif turn == player2:
                    turn = player1
            else:
                await ctx.send(f'Choose a number between 1 and 9, and on an umarked tile ._.')
        else:
            await ctx.send(f'Not your turn ._.')
    else:
        await ctx.send(f'Please start a new game using vttt command.')

def checkWinner(winningconditions, mark):
    global gameOver
    for condition in winningconditions:
        if board[condition[0]] == mark and board[condition[1]] == mark and board[condition[2]] == mark:
            gameOver = True

@ttt.error
async def tictactoe_error(ctx, error):
    print(error)
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("You gotta mention 2 people bro.")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("Make sure to ping the player.")

@place.error
async def place_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Where do you wanna mark???")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("It gotta be an integer 1 - 9.")

@client.command()
@commands.cooldown(1,10800, commands.BucketType.user)
async def sus(ctx):
    await ctx.send(f"HOLY SHIT DID YOU JUST SAY THE WORD SUS???😳1?/1😱//1😳/1111!!!! Wait, you don't know what it is from?😳😳😳Let 👆give you a brief r/history. 📚📚📚👨‍🚀If you didn't r/knowyourshit, the r/term sus(suspicious) is a saying from the r/popular r/game r/AmongUs. Among us is so fun😔 👉👈, don't insult it, every youtuber and streamer says so!!!!!!!11 Corpses voice is so deep am i right or am i right😳😳????? I mean Mr beast and Dream play and pull big 🧠 1000000000000 iq moves in their videos..... YOU WERE THE IMPOSTER.... ඞ ඞ ඞ Get it because you don't know what sus means? r/stupidquestions r/youranidot r/stupidcuck. I CAnT BELEeVE YOUU dont KNoW WHT SUS MeaNS?/??!??!?!!🖕🖕🖕🖕🖕 Man why do i have to r/explain this to a r/idiot🤪🤪🤪📚📚📚... Sus is a GREAT WORD from a GREAT VIDEO GAME. in class, YOU CAN PLAY IT ON YOUR PHONE😜😜😜😜😜😜**??!?!?** such a masterpiece... FOR THE GREAT PRICE OF FREE!!!11!💰💰🤑🤑🤑🤑😜😜😜💰💰 It can also mean gay 😳😳😳😳\n\n‼️‼️HOLY FUCKING SHIT‼️‼️‼️‼️ IS THAT A MOTHERFUCKING AMONG US REFERENCE??????!!!!!!!!!!11!1!1!1!1!1!1! 😱😱😱😱😱😱😱 AMONG US IS THE BEST FUCKING GAME 🔥🔥🔥🔥💯💯💯💯 RED IS SO SUSSSSS 🕵️🕵️🕵️🕵️🕵️🕵️🕵️🟥🟥🟥🟥🟥 COME TO MEDBAY AND WATCH ME SCAN 🏥🏥🏥🏥🏥🏥🏥🏥 🏥🏥🏥🏥 WHY IS NO ONE FIXING O2 🤬😡🤬😡🤬😡🤬🤬😡🤬🤬😡 OH YOUR CREWMATE? NAME EVERY TASK 🔫😠🔫😠🔫😠🔫😠🔫😠 Where Any sus!❓ ❓ Where!❓ ❓ Where! Any sus!❓ Where! ❓ Any sus!❓ ❓ Any sus! ❓ ❓ ❓ ❓ Where!Where!Where! Any sus!Where!Any sus Where!❓ Where! ❓ Where!Any sus❓ ❓ Any sus! ❓ ❓ ❓ ❓ ❓ ❓ Where! ❓ Where! ❓ Any sus!❓ ❓ ❓ ❓ Any sus! ❓ ❓ Where!❓ Any sus! ❓ ❓ Where!❓ ❓ Where! ❓ Where!Where! ❓ ❓ ❓ ❓ ❓ ❓ ❓ Any sus!❓ ❓ ❓ Any sus!❓ ❓ ❓ ❓ Where! ❓ Where! Where!Any sus!Where! Where! ❓ ❓ ❓ ❓ ❓ ❓ I think it was purple!👀👀👀👀👀👀👀👀👀👀It wasnt me I was in vents!!!!!!!!!!!!!!😂🤣😂🤣😂🤣😂😂😂🤣🤣🤣😂😂😂")



#music

extensions=['cogs.events.events', 'cogs.fun.8ball', 'cogs.fun.rps',
            'cogs.fun.fact', 'cogs.useful.google', 'cogs.useful.wikipedia',
            'cogs.miscellaneous.reaction', 'cogs.anime.anime', 'cogs.useful.covid',
            'cogs.miscellaneous.say', 'cogs.miscellaneous.choose']

if __name__ == '__main__':
    for ext in extensions:
        client.load_extension(ext)


TOKEN = os.getenv("DISCORD_BOT_TOKEN")
client.run(TOKEN)
