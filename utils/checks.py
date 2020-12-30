from discord.ext import commands


def is_moderator():
    def predicate(ctx):
        if ctx.author.guild_permissions.kick_members:
            return True
        return ctx.author.guild_permissions.manage_messages

    return commands.check(predicate)


def is_admin():
    def predicate(ctx):
        return ctx.author.guild_permissions.administrator

    return commands.check(predicate)

# review

# cleanup
