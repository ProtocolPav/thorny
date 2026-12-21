from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServerTotals")


@_attrs_define
class ServerTotals:
    """
    Attributes:
        playtime_seconds (int | Unset):  Default: 0.
        blocks_mined (int | Unset):  Default: 0.
        blocks_placed (int | Unset):  Default: 0.
        kills (int | Unset):  Default: 0.
        deaths (int | Unset):  Default: 0.
        quests_completed (int | Unset): Quests completed, not counting daily quests Default: 0.
        projects_created (int | Unset):  Default: 0.
    """

    playtime_seconds: int | Unset = 0
    blocks_mined: int | Unset = 0
    blocks_placed: int | Unset = 0
    kills: int | Unset = 0
    deaths: int | Unset = 0
    quests_completed: int | Unset = 0
    projects_created: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        playtime_seconds = self.playtime_seconds

        blocks_mined = self.blocks_mined

        blocks_placed = self.blocks_placed

        kills = self.kills

        deaths = self.deaths

        quests_completed = self.quests_completed

        projects_created = self.projects_created

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if playtime_seconds is not UNSET:
            field_dict["playtime_seconds"] = playtime_seconds
        if blocks_mined is not UNSET:
            field_dict["blocks_mined"] = blocks_mined
        if blocks_placed is not UNSET:
            field_dict["blocks_placed"] = blocks_placed
        if kills is not UNSET:
            field_dict["kills"] = kills
        if deaths is not UNSET:
            field_dict["deaths"] = deaths
        if quests_completed is not UNSET:
            field_dict["quests_completed"] = quests_completed
        if projects_created is not UNSET:
            field_dict["projects_created"] = projects_created

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        playtime_seconds = d.pop("playtime_seconds", UNSET)

        blocks_mined = d.pop("blocks_mined", UNSET)

        blocks_placed = d.pop("blocks_placed", UNSET)

        kills = d.pop("kills", UNSET)

        deaths = d.pop("deaths", UNSET)

        quests_completed = d.pop("quests_completed", UNSET)

        projects_created = d.pop("projects_created", UNSET)

        server_totals = cls(
            playtime_seconds=playtime_seconds,
            blocks_mined=blocks_mined,
            blocks_placed=blocks_placed,
            kills=kills,
            deaths=deaths,
            quests_completed=quests_completed,
            projects_created=projects_created,
        )

        server_totals.additional_properties = d
        return server_totals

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
