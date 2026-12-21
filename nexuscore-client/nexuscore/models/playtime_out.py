from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.longest_session_out import LongestSessionOut
    from ..models.playtime_out_daily_seconds import PlaytimeOutDailySeconds


T = TypeVar("T", bound="PlaytimeOut")


@_attrs_define
class PlaytimeOut:
    """
    Attributes:
        total_seconds (int):
        days_played (int):
        days_missed (int):
        sessions (int):
        daily_seconds (PlaytimeOutDailySeconds): Seconds played per UTC day, only days with play
        hourly_seconds_utc (list[int]): Seconds played per UTC hour of the day, 24 values
        night_share (float): Share of playtime between 20:00 and 04:00 UTC
        average_session_seconds (int):
        percentile (float): Share of the server's players with a strictly lower value, 0-1
        longest_session (LongestSessionOut | None | Unset):
    """

    total_seconds: int
    days_played: int
    days_missed: int
    sessions: int
    daily_seconds: PlaytimeOutDailySeconds
    hourly_seconds_utc: list[int]
    night_share: float
    average_session_seconds: int
    percentile: float
    longest_session: LongestSessionOut | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.longest_session_out import LongestSessionOut

        total_seconds = self.total_seconds

        days_played = self.days_played

        days_missed = self.days_missed

        sessions = self.sessions

        daily_seconds = self.daily_seconds.to_dict()

        hourly_seconds_utc = self.hourly_seconds_utc

        night_share = self.night_share

        average_session_seconds = self.average_session_seconds

        percentile = self.percentile

        longest_session: dict[str, Any] | None | Unset
        if isinstance(self.longest_session, Unset):
            longest_session = UNSET
        elif isinstance(self.longest_session, LongestSessionOut):
            longest_session = self.longest_session.to_dict()
        else:
            longest_session = self.longest_session

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total_seconds": total_seconds,
                "days_played": days_played,
                "days_missed": days_missed,
                "sessions": sessions,
                "daily_seconds": daily_seconds,
                "hourly_seconds_utc": hourly_seconds_utc,
                "night_share": night_share,
                "average_session_seconds": average_session_seconds,
                "percentile": percentile,
            }
        )
        if longest_session is not UNSET:
            field_dict["longest_session"] = longest_session

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.longest_session_out import LongestSessionOut
        from ..models.playtime_out_daily_seconds import PlaytimeOutDailySeconds

        d = dict(src_dict)
        total_seconds = d.pop("total_seconds")

        days_played = d.pop("days_played")

        days_missed = d.pop("days_missed")

        sessions = d.pop("sessions")

        daily_seconds = PlaytimeOutDailySeconds.from_dict(d.pop("daily_seconds"))

        hourly_seconds_utc = cast(list[int], d.pop("hourly_seconds_utc"))

        night_share = d.pop("night_share")

        average_session_seconds = d.pop("average_session_seconds")

        percentile = d.pop("percentile")

        def _parse_longest_session(data: object) -> LongestSessionOut | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                longest_session_type_0 = LongestSessionOut.from_dict(data)

                return longest_session_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LongestSessionOut | None | Unset, data)

        longest_session = _parse_longest_session(d.pop("longest_session", UNSET))

        playtime_out = cls(
            total_seconds=total_seconds,
            days_played=days_played,
            days_missed=days_missed,
            sessions=sessions,
            daily_seconds=daily_seconds,
            hourly_seconds_utc=hourly_seconds_utc,
            night_share=night_share,
            average_session_seconds=average_session_seconds,
            percentile=percentile,
            longest_session=longest_session,
        )

        playtime_out.additional_properties = d
        return playtime_out

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
