import discord
from discord.ext import commands

class events(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.Cog.listener()
    async def on_ready(self):
        print('Theo is ready')

    @commands.Cog.listener()
    async def on_member_join(self, member):
        print(f'{member} damn, welcome!')
        await member.send(f'Eyy welcome {member}, what u doing here?')

    @commands.Cog.listener()
    async def on_member_remove(self, member):
        print(f'noo :< bye {member}')
        await member.send(f'noooo :( bye {member}')

    @commands.Cog.listener()
    async def on_command_error(self, ctx, error):
        if isinstance(error, commands.CommandOnCooldown):
            msg = ' :hourglass: **| Chill, still on cooldown.** Try again in {:.2f}s'.format(error.retry_after)
            await ctx.send(msg)

def setup(client):
    client.add_cog(events(client))