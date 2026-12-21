from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="FirstQuestOut")


@_attrs_define
class FirstQuestOut:
    """
    Attributes:
        quest_id (int):
        title (str):
        completed_at (datetime.datetime):
    """

    quest_id: int
    title: str
    completed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quest_id = self.quest_id

        title = self.title

        completed_at = self.completed_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "quest_id": quest_id,
                "title": title,
                "completed_at": completed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quest_id = d.pop("quest_id")

        title = d.pop("title")

        completed_at = datetime.datetime.fromisoformat(d.pop("completed_at"))

        first_quest_out = cls(
            quest_id=quest_id,
            title=title,
            completed_at=completed_at,
        )

        first_quest_out.additional_properties = d
        return first_quest_out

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
