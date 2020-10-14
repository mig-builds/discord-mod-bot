import time

import discord
from discord.ext import commands

from utils.embeds import build_embed


class General(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.start_time = time.time()

    @commands.command(name='ping')
    async def ping(self, ctx):
        latency_ms = round(self.bot.latency * 1000)
        await ctx.send(embed=build_embed('Pong!', f'Latency: {latency_ms}ms'))

    @commands.command(name='uptime')
    async def uptime(self, ctx):
        elapsed = int(time.time() - self.start_time)
        hours, remainder = divmod(elapsed, 3600)
        minutes, seconds = divmod(remainder, 60)
        await ctx.send(embed=build_embed('Uptime', f'{hours}h {minutes}m {seconds}s'))

    @commands.command(name='serverinfo')
    async def server_info(self, ctx):
        guild = ctx.guild
        embed = build_embed(guild.name)
        embed.add_field(name='Members', value=guild.member_count)
        embed.add_field(name='Owner', value=str(guild.owner))
        embed.add_field(name='Channels', value=len(guild.channels))
        embed.add_field(name='Roles', value=len(guild.roles))
        if guild.icon_url:
            embed.set_thumbnail(url=str(guild.icon_url))
        await ctx.send(embed=embed)

    @commands.command(name='userinfo')
    async def user_info(self, ctx, member: discord.Member = None):
        member = member or ctx.author
        embed = build_embed(str(member))
        embed.add_field(name='Joined Server', value=member.joined_at.strftime('%Y-%m-%d'))
        embed.add_field(name='Account Created', value=member.created_at.strftime('%Y-%m-%d'))
        embed.add_field(name='Top Role', value=member.top_role.name)
        embed.set_thumbnail(url=str(member.avatar_url))
        await ctx.send(embed=embed)

    @commands.command(name='help')
    async def custom_help(self, ctx):
        embed = build_embed('Available Commands')
        embed.add_field(name='General', value='ping, uptime, serverinfo, userinfo', inline=False)
        embed.add_field(name='Fun', value='8ball, flip, roll, avatar, choose', inline=False)
        embed.add_field(name='Moderation', value='kick, ban, unban, warn, warnings, clearwarnings, purge', inline=False)
        embed.add_field(name='Economy', value='balance, daily, give', inline=False)
        await ctx.send(embed=embed)


def setup(bot):
    bot.add_cog(General(bot))

# fix typo
