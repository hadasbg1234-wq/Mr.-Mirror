import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

ROLE_NAME = "The Mimic"  # Name of the role to mimic


@bot.event
async def on_message(message):
    if message.author.bot:
        return  # Ignore other bots

    # Check if the author has the mimic role
    if any(role.name == ROLE_NAME for role in message.author.roles):
        await message.channel.send(message.content)  # Repeat their message

    await bot.process_commands(message)


@bot.command()
async def mimic_nick(ctx, member: discord.Member):
    # Find a random member with the role
    guild = ctx.guild
    role_members = [m for m in guild.members if any(r.name == ROLE_NAME for r in m.roles)]

    if not role_members:
        await ctx.send("No members with the mimic role!")
        return

    target = role_members[0]  # Or pick randomly if you want
    await member.edit(nick=target.display_name)
    await ctx.send(f"{member.name} now has {target.display_name}'s nickname!")


bot.run(TOKEN)
