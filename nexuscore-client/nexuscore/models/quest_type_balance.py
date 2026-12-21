from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="QuestTypeBalance")


@_attrs_define
class QuestTypeBalance:
    """
    Attributes:
        quest_type (str): The quest type
        median_total (float): Median total Nugs a quest of this type pays
        quests (int): Number of quests this is based on
    """

    quest_type: str
    median_total: float
    quests: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quest_type = self.quest_type

        median_total = self.median_total

        quests = self.quests

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "quest_type": quest_type,
                "median_total": median_total,
                "quests": quests,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quest_type = d.pop("quest_type")

        median_total = d.pop("median_total")

        quests = d.pop("quests")

        quest_type_balance = cls(
            quest_type=quest_type,
            median_total=median_total,
            quests=quests,
        )

        quest_type_balance.additional_properties = d
        return quest_type_balance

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
