import discord
from discord.ext import commands
import random

class eightball(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command(aliases=['8ball','eightball'])
    @commands.cooldown(1,5,commands.BucketType.user)
    async def _8ball(self, ctx, *, question=None, _8ball=str):
        if question == None:
            await ctx.send(f'ask something lol.')
        else:
            responses = ['Hell yeah',
                        'Yep 100%',
                        'Without a doubt.',
                        'Jesus hath answered yes.',
                        'Poggers yeah yes yes please ahhhhhh.... >.<.',
                        'haik',
                        'Ah yes',
                        'Ask Devon',
                        'Ask Iko',
                        'Ask Rick Astley',
                        'I guess?',
                        'Probably. Maybe. Perhaps.',
                        'I think so.',
                        'Yo mama said yes.',
                        'Yo daddy said yes.',
                        'Never gonna give you up.',
                        'You know the rules and so do I.',
                        'wait til i finish with your mom, then ask again.',
                        'Try asking God.',
                        'Grow a bigger pp, then ask again.',
                        'Lol get a life first.',
                        'Hmmmmmmmmmmmmmmmmmmm...',
                        'I\'m only 69\%\ sure',
                        'wait, im reading hu tao doujin rn',
                        'nonononoo',
                        'Nope.',
                        'Do you have a girlfriend? No.',
                        'Ah no',
                        'Very low probability',
                        '420 years from now, yes.',
                        'Tydack',
                        'Super Idol 的笑容都没你的甜.']

            await ctx.send(f'"{question}"\n{random.choice(responses)}')

def setup(client):
    client.add_cog(eightball(client))