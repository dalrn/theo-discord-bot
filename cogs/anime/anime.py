from animec import waifu
import discord
from discord.embeds import Embed
from discord.ext import commands
import animec
import datetime

class anime(commands.Cog):
    def __init__(self, client):
        self.client = client

    #anime search

    @commands.command()
    async def anime(self, ctx, *, query=None):

        if query == None:
            await ctx.send('Please mention the anime title :<')
        
        else:
            try:
                anime = animec.Anime(query)
            except:
                await ctx.send(embed = discord.Embed(title = 'Theo could not find anything, sorry :pensive:', color = discord.Color.red()))
                return
            embed = discord.Embed(title = anime.title_english, url = anime.url, description = f'{anime.description[:500]} ...', color = discord.Color.random())
        
            embed.add_field(name='Episodes', value= str(anime.episodes))
            embed.add_field(name='Genres', value= str(anime.genres))
            embed.add_field(name='Aired in', value= str(anime.aired))
            embed.add_field(name='Rating', value= str(anime.rating))
            embed.add_field(name='Type', value= str(anime.type))
            embed.add_field(name='Status', value= str(anime.status))
            embed.add_field(name='Ranking', value= str(anime.ranked))
            embed.add_field(name='Popularity', value= str(anime.popularity))
            embed.add_field(name='Favorites', value= str(anime.favorites))

            embed.set_thumbnail(url = anime.poster)
            await ctx.send(embed=embed)

    #animelyrics

    @commands.command()
    async def lyricsenglish(self, ctx, *, query=None):
        if query == None:
            await ctx.send('What song ._.')
        
        else:
            try:
                lyrics = animec.Anilyrics(query)
            except:
                await ctx.send(embed = discord.Embed(title = 'Theo could not find anything, sorry :pensive:', color = discord.Color.red()))
                return

            lyrics = animec.Anilyrics(query)

            embed = discord.Embed(title = f'English lyrics result of \'{query}\'', url= lyrics.url, color = discord.Color.random(), description = f'{str(lyrics.english[:700])} ...')

            await ctx.send(embed=embed)

    @commands.command()
    async def lyrics(self, ctx, *, query=None):
        if query == None:
            await ctx.send('What song ._.')

        else:
            try:
                lyrics = animec.Anilyrics(query)
            except:
                await ctx.send(embed = discord.Embed(title = 'Theo could not find anything, sorry :pensive:', color = discord.Color.red()))
                return

            lyrics = animec.Anilyrics(query)

            embed = discord.Embed(title = f'Lyrics result of \'{query}\'', url= lyrics.url, color = discord.Color.random(), description = f'{str(lyrics.romaji[:700])} ...')

            await ctx.send(embed=embed)

    @commands.command()
    async def lyricskanji(self, ctx, *, query=None):
        if query == None:
            await ctx.send('What song ._.')
        
        else:
            try:
                lyrics = animec.Anilyrics(query)
            except:
                await ctx.send(embed = discord.Embed(title = 'Theo could not find anything, sorry :pensive:', color = discord.Color.red()))
                return

            lyrics = animec.Anilyrics(query)

            embed = discord.Embed(title = f'Kanji lyrics result of \'{query}\'', url= lyrics.url, color = discord.Color.random(), description = f'{str(lyrics.kanji[:500])} ...')

            await ctx.send(embed=embed)

    #character search

    @commands.command()
    async def character(self, ctx, *, query=None):
        if query == None:
            await ctx.send('What character ._.')
        
        else:
            try:
                char = animec.Charsearch(query)
            except:
                await ctx.send(embed = discord.Embed(title = 'Theo could not find anything, sorry :pensive:', color = discord.Color.red()))

            char = animec.Charsearch(query)

            embed = discord.Embed(title = char.title, url = char.url, color = discord.Color.random())
            embed.set_image(url = char.image_url)
            embed.set_footer(text=", ".join(list(char.references.keys())[:2]))
            await ctx.send(embed=embed)

    #anime news

    @commands.command()
    async def aninews(self, ctx, amount:int=3):
        news = animec.Aninews(amount)
        links = news.links
        titles = news.titles
        descriptions = news.description

        embed = discord.Embed(title='Latest Anime News', color = discord.Color.random(), timestamp = ctx.message.created_at)
        embed.set_thumbnail(url=news.images[0])

        for i in range(amount):
            embed.add_field(name = f'{i+1}) {titles[i]}', value = f'{descriptions [i][:300]} ...\n[Read More]({links[i]})',inline=False)
        
        await ctx.send(embed=embed)


def setup(client):
    client.add_cog(anime(client))