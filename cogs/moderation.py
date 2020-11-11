import discord
from discord.ext import commands

import database
from utils.checks import is_moderator
from utils.embeds import success_embed, error_embed, warn_embed


class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='kick')
    @is_moderator()
    async def kick_member(self, ctx, member: discord.Member, *, reason='No reason provided'):
        await member.kick(reason=reason)
        await ctx.send(embed=success_embed('Member Kicked', f'{member.mention} was kicked. Reason: {reason}'))

    @commands.command(name='ban')
    @is_moderator()
    async def ban_member(self, ctx, member: discord.Member, *, reason='No reason provided'):
        await member.ban(reason=reason)
        await ctx.send(embed=success_embed('Member Banned', f'{member.mention} was banned. Reason: {reason}'))

    @commands.command(name='unban')
    @is_moderator()
    async def unban_member(self, ctx, user_id: int):
        user = await self.bot.fetch_user(user_id)
        await ctx.guild.unban(user)
        await ctx.send(embed=success_embed('Member Unbanned', f'{user} was unbanned'))

    @commands.command(name='warn')
    @is_moderator()
    async def warn_member(self, ctx, member: discord.Member, *, reason='No reason provided'):
        database.add_warning(ctx.guild.id, member.id, ctx.author.id, reason)
        warnings = database.get_warnings(ctx.guild.id, member.id)

        await ctx.send(embed=warn_embed(
            'Member Warned',
            f'{member.mention} now has {len(warnings)} warning(s). Reason: {reason}'
        ))

    @commands.command(name='warnings')
    @is_moderator()
    async def list_warnings(self, ctx, member: discord.Member):
        warnings = database.get_warnings(ctx.guild.id, member.id)

        if not warnings:
            await ctx.send(embed=success_embed('No Warnings', f'{member.mention} has no warnings'))
            return

        description = '\n'.join(
            f"{row['created_at']} - {row['reason']}" for row in warnings
        )

        await ctx.send(embed=warn_embed(f'Warnings for {member}', description))

    @commands.command(name='clearwarnings')
    @is_moderator()
    async def clear_warnings(self, ctx, member: discord.Member):
        database.clear_warnings(ctx.guild.id, member.id)
        await ctx.send(embed=success_embed('Warnings Cleared', f'All warnings cleared for {member.mention}'))

    @commands.command(name='purge')
    @is_moderator()
    async def purge_messages(self, ctx, amount: int):
        if amount < 1 or amount > 100:
            await ctx.send(embed=error_embed('Invalid Amount', 'Please provide a number between 1 and 100'))
            return

        deleted = await ctx.channel.purge(limit=amount + 1)
        confirmation = await ctx.send(embed=success_embed('Messages Purged', f'Deleted {len(deleted) - 1} messages'))
        await confirmation.delete(delay=5)

    @kick_member.error
    @ban_member.error
    @warn_member.error
    @purge_messages.error
    async def moderation_error(self, ctx, error):
        if isinstance(error, commands.CheckFailure):
            await ctx.send(embed=error_embed('Permission Denied', 'You do not have permission to use this command'))
        elif isinstance(error, commands.MemberNotFound):
            await ctx.send(embed=error_embed('Member Not Found', 'Could not find that member'))
        else:
            await ctx.send(embed=error_embed('Error', str(error)))


def setup(bot):
    bot.add_cog(Moderation(bot))

# fix typo
