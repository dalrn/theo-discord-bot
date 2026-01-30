import discord
from discord.ext import commands
from discord.ext.commands.core import command

class say(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    @commands.cooldown(1,5,commands.BucketType.user)

    async def say(self, ctx, *, message=None):
        if message == None:
            author = ctx.author.mention
            await ctx.channel.send(f'tf should I say? {author}')
        
        else:
            await ctx.message.delete()
            await ctx.send(message)

def setup(client):
    client.add_cog(say(client))