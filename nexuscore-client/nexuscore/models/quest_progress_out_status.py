from enum import Enum


class QuestProgressOutStatus(str, Enum):
    ABANDONED = "abandoned"
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"

    def __str__(self) -> str:
        return str(self.value)
