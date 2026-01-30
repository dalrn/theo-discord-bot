import discord
from discord.ext import commands
from aiohttp import request
from yarl import URL

class fact(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    async def animal(self, ctx):#, animal=str):
            URL = f"https://some-random-api.ml/animal/dog"

            async with request('GET', URL, headers={}) as response:
                if response.status == 200:
                    data = await response.json()
                    await ctx.send(data['fact'])
                    await ctx.send(data['image'])

                else:
                    await ctx.send(f'API returned a {response.status} status.')



def setup(client):
    client.add_cog(fact(client))