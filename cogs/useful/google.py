import discord
from discord.ext import commands
from googlesearch import search

class google(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    @commands.cooldown(1,16,commands.BucketType.user)
    async def google(self, ctx, *, query=None):

        if query == None:
            author = ctx.author.mention
            await ctx.channel.send(f'What should I Google bro :neutral_face: {author}')
        else:
            author = ctx.author.mention
            await ctx.channel.send(f'These are the links related to your query, {author}')
            async with ctx.typing():
                for j in search(query, tld="co.in", num=5, stop=5, pause=2):
                    await ctx.send(f"\n:white_check_mark: {j}")

def setup(client):
    client.add_cog(google(client))