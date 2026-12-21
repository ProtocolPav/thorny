from enum import Enum


class UserSortBy(str, Enum):
    BALANCE = "balance"
    BIRTHDAY = "birthday"
    GAMERTAG = "gamertag"
    JOIN_DATE = "join_date"
    LAST_MESSAGE = "last_message"
    LEVEL = "level"
    THORNY_ID = "thorny_id"
    USERNAME = "username"

    def __str__(self) -> str:
        return str(self.value)
