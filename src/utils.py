from datetime import date, datetime, timedelta
from typing import Optional


def snowflake(value: int | str | None) -> Optional[int]:
    """
    Nexuscore returns Discord IDs as strings, so JavaScript clients don't round them.
    discord.py looks channels, members and threads up by int, so turn them back.
    """
    return int(value) if value is not None else None


def datetime_to_string(time: date | datetime | timedelta | None):
    if type(time) == date or type(time) == datetime:
        return time.strftime("%-d %B %Y")

    elif type(time) == timedelta:
        total_seconds = int(time.total_seconds())
        days, remainder = divmod(total_seconds, 24 * 60 * 60)
        hours, remainder = divmod(remainder, 60 *60)
        minutes, seconds = divmod(remainder, 60)

        if days == 0:
            return f"{hours}h{minutes}m"
        elif days == 1:
            return f"{days} day, {hours}h{minutes}m"
        elif days > 1:
            return f"{days} days, {hours}h{minutes}m"

    return str(time)