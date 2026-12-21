from datetime import date, datetime

from nexuscore.models import GuildOut, OnlineMember

from src.nexus.guild import Channel, OnlineUser
from src.nexus.project import Project
from src.utils import snowflake

# Above 2^53: Nexuscore sends these as strings so JavaScript clients don't round them
SNOWFLAKE = 1234567890123456789


def test_snowflake():
    assert snowflake(str(SNOWFLAKE)) == SNOWFLAKE
    assert snowflake(SNOWFLAKE) == SNOWFLAKE
    assert snowflake(None) is None


def test_guild_channels_are_ints():
    guild = GuildOut.from_dict({
        "guild_id": str(SNOWFLAKE), "name": "Everthorn", "currency_name": "Nugs", "currency_emoji": ":nug:",
        "level_up_message": "", "join_message": "", "leave_message": "", "xp_multiplier": 1.0, "active": True,
        "features": [], "channels": [{"channel_type": "logs", "channel_id": str(SNOWFLAKE)}],
    })

    channels = [Channel(**c.to_dict()) for c in guild.channels]

    assert channels[0].channel_id == SNOWFLAKE


def test_online_user_id_is_int():
    member = OnlineMember.from_dict({
        "thorny_id": 1, "user_id": str(SNOWFLAKE), "session": "2026-12-21T10:00:00", "username": "pav",
        "whitelist": "ProtocolPav", "location": [0, 64, 0], "dimension": "minecraft:overworld", "hidden": False,
        "xuid": None,
    })

    assert OnlineUser(**member.to_dict()).user_id == SNOWFLAKE


def test_project_thread_id_is_int_or_none():
    def project(thread_id):
        return Project(project_id="spawn", name="Spawn", description="", coordinates=(0, 0, 0), thread_id=thread_id,
                       started_on=date.today(), completed_on=None, dimension="minecraft:overworld", pin_id=None,
                       owner_id=1, members=[], status="ongoing", status_since=datetime.now())

    assert project(str(SNOWFLAKE)).thread_id == SNOWFLAKE
    assert project(None).thread_id is None

