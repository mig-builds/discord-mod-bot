import discord

COLOR_SUCCESS = discord.Color.green()
COLOR_ERROR = discord.Color.red()
COLOR_INFO = discord.Color.blurple()
COLOR_WARN = discord.Color.orange()


def build_embed(title, description='', color=COLOR_INFO):
    embed = discord.Embed(title=title, description=description, color=color)
    return embed


def success_embed(title, description=''):
    return build_embed(title, description, COLOR_SUCCESS)


def error_embed(title, description=''):
    return build_embed(title, description, COLOR_ERROR)


def warn_embed(title, description=''):
    return build_embed(title, description, COLOR_WARN)

# fix typo
