from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.first_quest_out import FirstQuestOut


T = TypeVar("T", bound="QuestsOut")


@_attrs_define
class QuestsOut:
    """
    Attributes:
        completed (int): Quests completed, not counting daily quests
        dailies (int): Daily quests completed
        longest_daily_streak (int): Most consecutive UTC days with a daily quest completed
        percentile (float): Share of the server's players with a strictly lower value, 0-1
        first (FirstQuestOut | None | Unset):
    """

    completed: int
    dailies: int
    longest_daily_streak: int
    percentile: float
    first: FirstQuestOut | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.first_quest_out import FirstQuestOut

        completed = self.completed

        dailies = self.dailies

        longest_daily_streak = self.longest_daily_streak

        percentile = self.percentile

        first: dict[str, Any] | None | Unset
        if isinstance(self.first, Unset):
            first = UNSET
        elif isinstance(self.first, FirstQuestOut):
            first = self.first.to_dict()
        else:
            first = self.first

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "completed": completed,
                "dailies": dailies,
                "longest_daily_streak": longest_daily_streak,
                "percentile": percentile,
            }
        )
        if first is not UNSET:
            field_dict["first"] = first

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.first_quest_out import FirstQuestOut

        d = dict(src_dict)
        completed = d.pop("completed")

        dailies = d.pop("dailies")

        longest_daily_streak = d.pop("longest_daily_streak")

        percentile = d.pop("percentile")

        def _parse_first(data: object) -> FirstQuestOut | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                first_type_0 = FirstQuestOut.from_dict(data)

                return first_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FirstQuestOut | None | Unset, data)

        first = _parse_first(d.pop("first", UNSET))

        quests_out = cls(
            completed=completed,
            dailies=dailies,
            longest_daily_streak=longest_daily_streak,
            percentile=percentile,
            first=first,
        )

        quests_out.additional_properties = d
        return quests_out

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
