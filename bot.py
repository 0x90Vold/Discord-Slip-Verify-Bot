import discord
from discord.ext import commands
from module.utils import setup_locale, setup_encoding
from module.config import TOKEN
from module.event_handler import setup_events

setup_locale()
setup_encoding()

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix='!', intents=intents)

setup_events(bot)

if __name__ == "__main__":
    bot.run(TOKEN)

