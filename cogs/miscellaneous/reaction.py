import discord
from discord.ext import commands
from aiohttp import request
from yarl import URL

class reaction(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    async def hug(self, ctx, member: discord.Member):
        URL = 'https://some-random-api.ml/animu/hug'

        async with request('GET', URL, headers={}) as response:
            if response.status == 200:
                data = await response.json()
                author = ctx.author.mention
                await ctx.send(f'**{author} hugged {member.mention}!**')
                await ctx.send(data['link'])

    @commands.command()
    async def pat(self, ctx, member: discord.Member):
        URL = 'https://some-random-api.ml/animu/pat'

        async with request('GET', URL, headers={}) as response:
            if response.status == 200:
                data = await response.json()
                author = ctx.author.mention
                await ctx.send(f'**{author} pat {member.mention}!**')
                await ctx.send(data['link'])

    
def setup(client):
    client.add_cog(reaction(client))