import os
from datetime import datetime, time

import discord
from discord.ext import tasks

import giphy_client
import httpx
from src import modules, nexus, uikit
from api_client import ManagedAPIClient
from thorny_client import ThornyBot

TOKEN = os.environ.get('BOT_TOKEN')
UPTIME_KUMA_URL = os.environ.get('UPTIME_KUMA_URL')

api_instance = giphy_client.DefaultApi()
giphy_token = os.environ.get('GIPHY_TOKEN')

api_client = ManagedAPIClient()
thorny = ThornyBot(api=api_client, intents=discord.Intents.all())

http_client = httpx.AsyncClient(timeout=10.0)

shutdown_notice_received = False


@tasks.loop(seconds=60)
async def uptime_ping():
    try:
        await http_client.get(
            UPTIME_KUMA_URL,
            params={"status": "up", "msg": "OK", "ping": str(round(min(thorny.latency, 999999) * 1000))},
        )
    except httpx.HTTPError:
        pass  # let Kuma flag it down after missed retries instead of crashing the loop


@uptime_ping.before_loop
async def before_uptime_ping():
    await thorny.wait_until_ready()


@tasks.loop(hours=24.0)
async def birthday_checker():
    print(f"[{datetime.now().replace(microsecond=0)}] [LOOP] Ran birthday checker loop")
    for guild in thorny.guilds:
        for member in guild.members:
            if not member.bot:
                thorny_user = await nexus.ThornyUser.build(await thorny.api.get(member.guild.id), member)

                if thorny_user.birthday and datetime.now().date().replace(year=2000) == thorny_user.birthday.date().replace(year=2000):
                    thorny_guild = await nexus.ThornyGuild.build(await thorny.api.get(guild.id), guild)

                    if thorny_guild.get_channel_id('welcome'):
                        welcome_channel = thorny.get_channel(thorny_guild.get_channel_id('welcome'))

                        await welcome_channel.send(embed=uikit.user_birthday(thorny_user), content=f'{member.mention}')

@birthday_checker.before_loop
async def before_check():
    await thorny.wait_until_ready()


@tasks.loop(time=time(hour=16))
async def day_counter():
    print(f"[{datetime.now().replace(microsecond=0)}] [LOOP] Ran days counter loop")
    days_since_start = datetime.now() - datetime.strptime("2022-07-30 16:00", "%Y-%m-%d %H:%M")
    storyforge_channel = thorny.get_channel(932566162582167562)
    if (days_since_start.days + 1) % 10 == 0:
        await storyforge_channel.send(f"*Rise and shine, Everthorn!*\n"
                                      f"**Day {days_since_start.days + 1}** has dawned upon us.")

    # Rework this days counter to send a daily report perhaps? Playtime, etc?


@thorny.listen()
async def on_message(message: discord.Message):
    if not message.author.bot:
        thorny_user = await nexus.ThornyUser.build(await thorny.api.get(message.guild.id), message.author)
        thorny_guild = await nexus.ThornyGuild.build(await thorny.api.get(message.guild.id), message.guild)

        if thorny_guild.has_feature('levels'):
            level_up = await thorny_user.level_up(await thorny.api.get(message.guild.id), thorny_guild.xp_multiplier)
            if level_up:
                await message.channel.send(embed=uikit.level_up_embed(thorny_user, thorny_guild))

        if message.content == 'pls map':
            await message.channel.send("Yo! You can access the map now through the `/map` command! How sweet!")

        if message.channel.id == thorny_guild.get_channel_id('thorny_updates') and message.content:
            if 'http' not in message.content:
                async with httpx.AsyncClient() as client:
                    r = await client.post(f"http://geode:8000/messages/discord", timeout=None,
                                          json={
                                              "content": message.content,
                                              "sender": message.author.display_name
                                          })


@thorny.event
async def on_message_delete(message: discord.Message):
    if not message.author.bot and message.content is not None:
        thorny_guild = await nexus.ThornyGuild.build(await thorny.api.get(message.guild.id), message.guild)

        if thorny_guild.get_channel_id('logs'):
            logs_channel = thorny.get_channel(thorny_guild.get_channel_id('logs'))

            await logs_channel.send(embed=uikit.message_delete_embed(message, datetime.now()))


@thorny.event
async def on_message_edit(before: discord.Message, after: discord.Message):
    if not before.author.bot and before.content != after.content:
        thorny_guild = await nexus.ThornyGuild.build(await thorny.api.get(after.guild.id), after.guild)

        if thorny_guild.get_channel_id('logs'):
            logs_channel = thorny.get_channel(thorny_guild.get_channel_id('logs'))

            await logs_channel.send(embed=uikit.message_edit_embed(before, after, datetime.now()))


@thorny.event
async def on_member_join(member: discord.Member):
    thorny_user = await nexus.ThornyUser.build(await thorny.api.get(member.guild.id), member)
    thorny_guild = await nexus.ThornyGuild.build(await thorny.api.get(member.guild.id), member.guild)

    if thorny_guild.get_channel_id('welcome'):
        welcome_channel = thorny.get_channel(thorny_guild.get_channel_id('welcome'))

        await welcome_channel.send(embed=uikit.user_join(thorny_user, thorny_guild))


@thorny.event
async def on_member_remove(member):
    thorny_user = await nexus.ThornyUser.build(await thorny.api.get(member.guild.id), member)
    thorny_guild = await nexus.ThornyGuild.build(await thorny.api.get(member.guild.id), member.guild)

    thorny_user.active = False
    await thorny_user.update(await thorny.api.get(member.guild.id))

    if thorny_guild.get_channel_id('welcome'):
        welcome_channel = thorny.get_channel(thorny_guild.get_channel_id('welcome'))

        await welcome_channel.send(embed=uikit.user_leave(thorny_user, thorny_guild))


@thorny.event
async def on_guild_join(guild: discord.Guild):
    member_list = await guild.fetch_members().flatten()
    for member in member_list:
        await nexus.ThornyUser.build(await thorny.api.get(guild.id), member)

    await nexus.ThornyGuild.build(await thorny.api.get(guild.id), guild)


@thorny.event
async def on_guild_remove(guild: discord.Guild):
    member_list = guild.members
    for member in member_list:
        thorny_user = await nexus.ThornyUser.build(await thorny.api.get(guild.id), member)
        thorny_user.active = False

        await thorny_user.update(await thorny.api.get(guild.id))

    # await nexus.ThornyGuild.build(guild)
    # Deactivate guild here. Not implemented yet


# Load all cogs
thorny.add_cog(modules.Moderation(thorny))
thorny.add_cog(modules.Money(thorny))
thorny.add_cog(modules.Profile(thorny))
thorny.add_cog(modules.Playtime(thorny))
thorny.add_cog(modules.Level(thorny))
thorny.add_cog(modules.Leaderboard(thorny))
thorny.add_cog(modules.Other(thorny))
thorny.add_cog(modules.Rollback(thorny))

# Start Tasks
birthday_checker.start()
day_counter.start()
uptime_ping.start()


if __name__ == "__main__":
    # asyncio.get_event_loop().run_until_complete(thorny.start(TOKEN))
    thorny.run(TOKEN)
