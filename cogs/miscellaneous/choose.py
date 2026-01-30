import discord
from discord.ext import commands
import random

class choose(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    async def choose(self, ctx, choice1, choice2):

        choices = [choice1, choice2]
        responses =[f'HMM I think I like *{random.choice(choices)}*.',
                    f'*{random.choice(choices)}*, 100%!',
                    f'Hard choice, but *{random.choice(choices)}*.',
                    f'My mom prefers *{random.choice(choices)}*.',
                    f'Huh? *{random.choice(choices)}*, obviously.',
                    f'*{random.choice(choices)}* reminds me of him, so that\'s my choice.',
                    f'Hell yeah *{random.choice(choices)}*, my favorite.',
                    f'Idk but *{random.choice(choices)}* sounds cooler.',
                    f'Not a fan of *{random.choice(choices)}* >:(',
                    f'*{random.choice(choices)}*.',
                    f'...........*{random.choice(choices)}*.'
                    f'>.< me choose *{random.choice(choices)}*~',
                    f'*{random.choice(choices)}* is very pog',
                    f'*{random.choice(choices).upper()}* LESGOOO',
                    f'https://tenor.com/view/rickroll-roll-rick-never-gonna-give-you-up-never-gonna-gif-22954713']

        author = ctx.author.mention

        await ctx.send(f'{random.choice(responses)} {author}')

def setup(client):
    client.add_cog(choose(client))