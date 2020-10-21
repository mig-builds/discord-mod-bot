import random

import discord
from discord.ext import commands

from utils.embeds import build_embed

EIGHT_BALL_RESPONSES = [
    'It is certain', 'Without a doubt', 'You may rely on it', 'Yes, definitely',
    'It is decidedly so', 'As I see it, yes', 'Most likely', 'Outlook good',
    'Ask again later', 'Cannot predict now', 'Concentrate and ask again',
    'Don\'t count on it', 'My reply is no', 'Very doubtful', 'Outlook not so good'
]

COIN_SIDES = ['Heads', 'Tails']


class Fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='8ball')
    async def eight_ball(self, ctx, *, question):
        response = random.choice(EIGHT_BALL_RESPONSES)
        embed = build_embed('Magic 8-Ball', f'**Q:** {question}\n**A:** {response}')
        await ctx.send(embed=embed)

    @commands.command(name='flip')
    async def flip_coin(self, ctx):
        result = random.choice(COIN_SIDES)
        await ctx.send(embed=build_embed('Coin Flip', f'The coin landed on **{result}**'))

    @commands.command(name='roll')
    async def roll_dice(self, ctx, sides: int = 6):
        if sides < 2:
            await ctx.send('A dice needs at least 2 sides')
            return

        result = random.randint(1, sides)
        await ctx.send(embed=build_embed('Dice Roll', f'You rolled a **{result}** (1-{sides})'))

    @commands.command(name='avatar')
    async def show_avatar(self, ctx, member: discord.Member = None):
        member = member or ctx.author
        embed = build_embed(f"{member.display_name}'s Avatar")
        embed.set_image(url=str(member.avatar_url))
        await ctx.send(embed=embed)

    @commands.command(name='choose')
    async def choose_option(self, ctx, *options):
        if len(options) < 2:
            await ctx.send('Please provide at least two options separated by spaces')
            return

        choice = random.choice(options)
        await ctx.send(embed=build_embed('Choice Made', f'I choose **{choice}**'))


def setup(bot):
    bot.add_cog(Fun(bot))

# refactor later
