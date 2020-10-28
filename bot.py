import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

from config import load_config
from database import init_database

load_dotenv()

config = load_config()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix=config['prefix'], intents=intents)
bot.remove_command('help')

STARTUP_EXTENSIONS = [
    'cogs.general',
    'cogs.fun',
    'cogs.moderation',
    'cogs.economy'
]


@bot.event
async def on_ready():
    init_database()
    print('Logged in as {0} ({1})'.format(bot.user.name, bot.user.id))
    await bot.change_presence(activity=discord.Game(name='{0}help'.format(config['prefix'])))


@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name=config['welcome_channel_name'])
    if channel:
        await channel.send('Welcome to the server, {0}!'.format(member.mention))


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send('Missing required argument: {0}'.format(error.param.name))
        return
    raise error


def load_extensions():
    for extension in STARTUP_EXTENSIONS:
        bot.load_extension(extension)


if __name__ == '__main__':
    load_extensions()
    bot.run(TOKEN)

# add note
