
    if message.author == bot.user:
        return
    if bot.user.mentioned_in(message) or "dex" in message.content.lower():
        await message.add_reaction("🦦")

@bot.event
async def on_member_join(member):
    embed = discord.Embed(
        title="Welcome to the server! 🎉",
        description=f"Welcome {member.mention}!",
