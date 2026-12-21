from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CauseCount")


@_attrs_define
class CauseCount:
    """
    Attributes:
        cause (str):
        count (int):
        xuid (None | str | Unset): Set when the cause is another player, for their head
    """

    cause: str
    count: int
    xuid: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cause = self.cause

        count = self.count

        xuid: None | str | Unset
        if isinstance(self.xuid, Unset):
            xuid = UNSET
        else:
            xuid = self.xuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cause": cause,
                "count": count,
            }
        )
        if xuid is not UNSET:
            field_dict["xuid"] = xuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cause = d.pop("cause")

        count = d.pop("count")

        def _parse_xuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        xuid = _parse_xuid(d.pop("xuid", UNSET))

        cause_count = cls(
            cause=cause,
            count=count,
            xuid=xuid,
        )

        cause_count.additional_properties = d
        return cause_count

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
