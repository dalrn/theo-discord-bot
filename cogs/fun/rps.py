import discord, random
from discord.ext import commands

class rps(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command(aliases=['rockpaperscissors'])
    @commands.cooldown(1,8,commands.BucketType.user)

    async def rps(self, ctx):
        rpsGame = ['rock', 'paper', 'scissors']

        comptie1 = ['Bruh, a tie. Let\'s try again.',
                    'Tie? I\'m just giving you a chance.', 
                    'aaaargh, we tied. No cheating!', 
                    'Win win win win....WHY TIE.', 
                    'LET\'S DO ANOTHER', 
                    'Well I guess we\'re both champions.', 
                    'A tie? You\'re better than I expected.', 
                    'Tie: What I wear on my uniform everyday.']

        compwin1 = ['Hehe boi I won. You suck lol, get good.', 
                    'You\'re still way too early to challenge me.', 
                    'Eat shit noob lmao', 
                    'Are you new at this? Because you suck so bad.', 
                    'No time for losers.', 
                    'Stop trying, you can\'t win.', 
                    'Cry about it.', 
                    'Ask yo mama to teach u first.']

        complose1 = ['Wow I lost. You sure you ain\'t hacking?', 
                     'WHAT! NAH MAN THIS AIN\'T RIGHT', 
                     'Good job...But that won\'t happen again.', 
                     'I\'ll wait til your luck runs out', 
                     'I lost? no mind reading! :(', 
                     'Haha, you\'re very skilled!', 
                     'I lost? Impossible. I demand a rematch.', 
                     'U JUST LUCKY!1!1!11!!']

        author = ctx.author.mention
        await ctx.send(f"{author} :rock: Rock, :roll_of_paper: paper, or :scissors: scissors? Hmmm...")

        def check(msg):
            return msg.author == ctx.author and msg.channel == ctx.channel and msg.content.lower() in rpsGame

        user_choice = (await self.client.wait_for('message', check=check)).content

        comp_choice = random.choice(rpsGame)
        if user_choice == 'rock' :
            if comp_choice == 'rock':
                await ctx.send(f'**Your choice**: :rock: {user_choice.upper()}\n**My choice**: :rock: {comp_choice.upper()}\n\n*{random.choice(comptie1)}*')
            elif comp_choice == 'paper':
                await ctx.send(f'**Your choice**: :rock: {user_choice.upper()}\n**My choice**: :roll_of_paper: {comp_choice.upper()} :tada:\n\n*{random.choice(compwin1)}*')
            elif comp_choice == 'scissors':
                await ctx.send(f'**Your choice**: :rock: {user_choice.upper()} :tada:\n**My choice**: :scissors: {comp_choice.upper()}\n\n*{random.choice(complose1)}*')

        elif user_choice == 'paper':
            if comp_choice == 'rock':
                await ctx.send(f'**Your choice**: :roll_of_paper:{user_choice.upper()} :tada:\n**My choice**: :rock: {comp_choice.upper()}\n\n*{random.choice(complose1)}*')
            elif comp_choice == 'paper':
                await ctx.send(f'**Your choice**: :roll_of_paper:{user_choice.upper()}\n**My choice**: :roll_of_paper: {comp_choice.upper()}\n\n*{random.choice(comptie1)}*')
            elif comp_choice == 'scissors':
                await ctx.send(f'**Your choice**: :roll_of_paper:{user_choice.upper()}\n**My choice**: :scissors: {comp_choice.upper()} :tada:\n\n*{random.choice(compwin1)}*')

        elif user_choice == 'scissors':
            if comp_choice == 'rock':
                await ctx.send(f'**Your choice**: :scissors: {user_choice.upper()}\n**My choice**: :rock: {comp_choice.upper()} :tada:\n\n*{random.choice(compwin1)}*')
            elif comp_choice == 'paper':
                await ctx.send(f'**Your choice**: :scissors: {user_choice.upper()} :tada:\n**My choice**: :roll_of_paper: {comp_choice.upper()}\n\n*{random.choice(complose1)}*')
            elif comp_choice == 'scissors':
                await ctx.send(f'**Your choice**: :scissors: {user_choice.upper()}\n**My choice**: :scissors: {comp_choice.upper()}\n\n*{random.choice(comptie1)}*')


def setup(client):
    client.add_cog(rps(client))