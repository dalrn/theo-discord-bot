import discord
from discord.ext import commands
from discord.ext.commands.core import command
import wikipedia

class wikipedia(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    async def wiki(self,ctx,*,query):

        result = wikipedia.summary(query)
    
        embed = discord.Embed(title="**Here's what I got:**",description=result)
        await ctx.send(embed=embed)

def setup(client):
    client.add_cog(wikipedia(client))