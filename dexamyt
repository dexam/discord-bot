import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.reactions = True

bot = commands.Bot(command_prefix='!', intents=intents)

TOKEN = os.getenv('DISCORD_TOKEN')
FAME_CHANNEL_ID = int(os.getenv('FAME_CHANNEL_ID', '1509284959796465868'))
SHAME_CHANNEL_ID = int(os.getenv('SHAME_CHANNEL_ID', '1503095848215773374'))
FAME_EMOJI = "⭐"
SHAME_EMOJI = "💩"
FAME_THRESHOLD = int(os.getenv('FAME_THRESHOLD', '1'))
SHAME_THRESHOLD = int(os.getenv('SHAME_THRESHOLD', '1'))

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if bot.user.mentioned_in(message) or "dex" in message.content.lower():
        await message.add_reaction("🦦")

@bot.event
async def on_member_join(member):
    embed = discord.Embed(
        title="Welcome to the server! 🎉",
        description=f"Welcome {member.mention}!",
        color=discord.Color.from_rgb(0, 255, 255)
    )
    embed.add_field(name="Thanks for Supporting!", value="*Blessings and thanks for supporting Dex! Your support means everything to our community.*", inline=False)
    embed.add_field(name="📋 Server Rules", value=f"*Please read the server rules in* <#1479778179823439934>", inline=False)
    embed.add_field(name="🎥 Subscribe to Dex's YouTube", value=f"*Subscribe to Dex's YouTube in* <#1510293514645405696> *— it would mean a lot to the community!*", inline=False)
    embed.add_field(name="Let's have fun together! 🦦", value="*Welcome aboard!*", inline=False)
    for channel in member.guild.text_channels:
        if channel.name == "welcome" or channel.name == "general":
            await channel.send(embed=embed)
            break

@bot.event
async def on_reaction_add(reaction, user):
    if user == bot.user:
        return
    message = reaction.message
    if reaction.emoji == FAME_EMOJI:
        fame_count = reaction.count
        if fame_count >= FAME_THRESHOLD:
            fame_channel = bot.get_channel(FAME_CHANNEL_ID)
            if fame_channel:
                embed = discord.Embed(title="✨ Hall of Fame ⭐", description=message.content, color=discord.Color.gold())
                embed.set_author(name=message.author, icon_url=message.author.avatar.url)
                embed.add_field(name="Stars", value=f"{FAME_EMOJI} {fame_count}", inline=False)
                embed.add_field(name="Link", value=f"[Jump to message]({message.jump_url})", inline=False)
                await fame_channel.send(embed=embed)
    if reaction.emoji == SHAME_EMOJI:
        shame_count = reaction.count
        if shame_count >= SHAME_THRESHOLD:
            shame_channel = bot.get_channel(SHAME_CHANNEL_ID)
            if shame_channel:
                embed = discord.Embed(title="💩 Hall of Shame 💩", description=message.content, color=discord.Color.dark_gold())
                embed.set_author(name=message.author, icon_url=message.author.avatar.url)
                embed.add_field(name="Poops", value=f"{SHAME_EMOJI} {shame_count}", inline=False)
                embed.add_field(name="Link", value=f"[Jump to message]({message.jump_url})", inline=False)
                await shame_channel.send(embed=embed)

bot.run(TOKEN)
