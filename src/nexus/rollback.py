from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from nexuscore import AuthenticatedClient


@dataclass
class Rollback:
    """
    A player's Rollback (year in review), as NexusCore computed it.

    The Rollback endpoints are not in the generated client yet,
    so this calls them through the client's authenticated httpx client.
    """
    year: int
    thorny_id: int
    gamertag: str
    opened_at: Optional[datetime]
    completed_at: Optional[datetime]
    shared_at: Optional[datetime]
    title: dict
    data: dict

    @property
    def completed(self) -> bool:
        return self.completed_at is not None

    @classmethod
    async def build(cls, api: AuthenticatedClient, year: int, thorny_id: int) -> Optional['Rollback']:
        """
        Returns the player's Rollback, or None if it hasn't been computed yet.
        Uses queue=false so that looking it up never queues a computation.
        """
        response = await api.get_async_httpx_client().get(f"/v1/guilds/me/rollback/{year}/users/{thorny_id}",
                                                           params={"queue": "false"})

        if response.status_code == 404:
            return None

        response.raise_for_status()
        rollback = response.json()
        view = rollback.get('view') or {}

        def parse(value: Optional[str]) -> Optional[datetime]:
            return datetime.fromisoformat(value) if value else None

        return cls(year=rollback['year'],
                   thorny_id=rollback['thorny_id'],
                   gamertag=rollback['gamertag'],
                   opened_at=parse(view.get('opened_at')),
                   completed_at=parse(view.get('completed_at')),
                   shared_at=parse(view.get('shared_at')),
                   title=rollback.get('title') or {},
                   data=rollback.get('data') or {})
