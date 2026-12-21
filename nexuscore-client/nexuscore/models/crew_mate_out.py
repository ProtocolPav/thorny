from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CrewMateOut")


@_attrs_define
class CrewMateOut:
    """
    Attributes:
        thorny_id (int):
        overlap_seconds (int):
        gamertag (None | str | Unset):
        xuid (None | str | Unset): For the player's head
    """

    thorny_id: int
    overlap_seconds: int
    gamertag: None | str | Unset = UNSET
    xuid: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        thorny_id = self.thorny_id

        overlap_seconds = self.overlap_seconds

        gamertag: None | str | Unset
        if isinstance(self.gamertag, Unset):
            gamertag = UNSET
        else:
            gamertag = self.gamertag

        xuid: None | str | Unset
        if isinstance(self.xuid, Unset):
            xuid = UNSET
        else:
            xuid = self.xuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "thorny_id": thorny_id,
                "overlap_seconds": overlap_seconds,
            }
        )
        if gamertag is not UNSET:
            field_dict["gamertag"] = gamertag
        if xuid is not UNSET:
            field_dict["xuid"] = xuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        thorny_id = d.pop("thorny_id")

        overlap_seconds = d.pop("overlap_seconds")

        def _parse_gamertag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gamertag = _parse_gamertag(d.pop("gamertag", UNSET))

        def _parse_xuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        xuid = _parse_xuid(d.pop("xuid", UNSET))

        crew_mate_out = cls(
            thorny_id=thorny_id,
            overlap_seconds=overlap_seconds,
            gamertag=gamertag,
            xuid=xuid,
        )

        crew_mate_out.additional_properties = d
        return crew_mate_out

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
