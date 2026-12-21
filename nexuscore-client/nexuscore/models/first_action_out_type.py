from enum import Enum


class FirstActionOutType(str, Enum):
    KILL = "kill"
    MINE = "mine"
    PLACE = "place"
    USE = "use"

    def __str__(self) -> str:
        return str(self.value)
