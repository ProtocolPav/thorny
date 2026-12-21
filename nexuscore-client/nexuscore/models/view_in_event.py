from enum import Enum


class ViewInEvent(str, Enum):
    COMPLETED = "completed"
    OPENED = "opened"
    SHARED = "shared"

    def __str__(self) -> str:
        return str(self.value)
