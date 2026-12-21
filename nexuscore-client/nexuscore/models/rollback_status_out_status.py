from enum import Enum


class RollbackStatusOutStatus(str, Enum):
    COMPUTING = "computing"
    FAILED = "failed"
    QUEUED = "queued"
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)
