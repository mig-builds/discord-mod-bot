import random
from datetime import datetime, timedelta

import discord
from discord.ext import commands

import database
from utils.embeds import build_embed, error_embed, success_embed

DAILY_MIN = 50
DAILY_MAX = 200

last_claimed = {}


class Economy(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='balance')
    async def balance(self, ctx, member: discord.Member = None):
        member = member or ctx.author
        amount = database.get_balance(ctx.guild.id, member.id)
        await ctx.send(embed=build_embed(f"{member.display_name}'s Balance", f'{amount} coins'))

    @commands.command(name='daily')
    async def daily(self, ctx):
        key = (ctx.guild.id, ctx.author.id)
        now = datetime.utcnow()

        if key in last_claimed and now - last_claimed[key] < timedelta(hours=24):
            remaining = timedelta(hours=24) - (now - last_claimed[key])
            hours = remaining.seconds // 3600
            minutes = (remaining.seconds % 3600) // 60
            await ctx.send(embed=error_embed('Already Claimed', f'Try again in {hours}h {minutes}m'))
            return

        reward = random.randint(DAILY_MIN, DAILY_MAX)
        database.add_balance(ctx.guild.id, ctx.author.id, reward)
        last_claimed[key] = now

        await ctx.send(embed=success_embed('Daily Reward', f'You received {reward} coins'))

    @commands.command(name='give')
    async def give(self, ctx, member: discord.Member, amount: int):
        if amount <= 0:
            await ctx.send(embed=error_embed('Invalid Amount', 'Amount must be positive'))
            return

        sender_balance = database.get_balance(ctx.guild.id, ctx.author.id)

        if sender_balance < amount:
            await ctx.send(embed=error_embed('Insufficient Funds', 'You do not have enough coins'))
            return

        database.add_balance(ctx.guild.id, ctx.author.id, -amount)
        database.add_balance(ctx.guild.id, member.id, amount)

        await ctx.send(embed=success_embed('Coins Sent', f'{ctx.author.mention} sent {amount} coins to {member.mention}'))


def setup(bot):
    bot.add_cog(Economy(bot))

# add note
