from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DepthBandOut")


@_attrs_define
class DepthBandOut:
    """
    Attributes:
        from_y (int):
        to_y (int):
        count (int):
    """

    from_y: int
    to_y: int
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_y = self.from_y

        to_y = self.to_y

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from_y": from_y,
                "to_y": to_y,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_y = d.pop("from_y")

        to_y = d.pop("to_y")

        count = d.pop("count")

        depth_band_out = cls(
            from_y=from_y,
            to_y=to_y,
            count=count,
        )

        depth_band_out.additional_properties = d
        return depth_band_out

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
