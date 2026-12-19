from datetime import UTC, datetime

import discord
from discord.ext import commands

from src import nexus, thorny_errors, uikit

ROLLBACK_YEAR = 2026
ROLLBACK_OPENS = datetime(2026, 12, 27, tzinfo=UTC)


class Rollback(commands.Cog):
    def __init__(self, client):
        self.bot = client

    @commands.slash_command(description="Share your Rollback, or see someone else's")
    async def rollback(self, ctx: discord.ApplicationContext,
                       user: discord.Option(discord.Member, "See someone's Rollback. Leave blank to share yours.",
                                            default=None)):
        if datetime.now(UTC) < ROLLBACK_OPENS:
            await ctx.respond(f"Rollback {ROLLBACK_YEAR} opens on 27 December.", ephemeral=True)
            return

        thorny_guild = await nexus.ThornyGuild.build(await self.bot.api.get(ctx.guild.id), ctx.guild)
        if not thorny_guild.has_feature('everthorn'): raise thorny_errors.AccessDenied('everthorn')

        if user is None:
            user = ctx.author
        own_rollback = user.id == ctx.author.id

        api = await self.bot.api.get(ctx.guild.id)
        thorny_user = await nexus.ThornyUser.build(api, user)
        rollback = await nexus.Rollback.build(api, ROLLBACK_YEAR, thorny_user.thorny_id)

        # A player's Rollback is only visible to others once they have finished watching it
        if rollback is None or not rollback.completed:
            if own_rollback:
                await ctx.respond(f"Watch your Rollback first, then come back to share it! "
                                  f"https://everthorn.net/rollback", ephemeral=True)
            else:
                await ctx.respond("They haven't finished their Rollback yet.", ephemeral=True)
            return

        await ctx.respond(embed=uikit.rollback_embed(rollback), view=uikit.RollbackShare(rollback.gamertag))
