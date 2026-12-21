from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.banner_layer_out_color import BannerLayerOutColor
from ..models.banner_layer_out_slot import BannerLayerOutSlot

T = TypeVar("T", bound="BannerLayerOut")


@_attrs_define
class BannerLayerOut:
    """
    Attributes:
        slot (BannerLayerOutSlot):
        pattern (str): Bedrock banner pattern texture name without the `banner_` prefix
        color (BannerLayerOutColor):
        reason (str):
    """

    slot: BannerLayerOutSlot
    pattern: str
    color: BannerLayerOutColor
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slot = self.slot.value

        pattern = self.pattern

        color = self.color.value

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "slot": slot,
                "pattern": pattern,
                "color": color,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        slot = BannerLayerOutSlot(d.pop("slot"))

        pattern = d.pop("pattern")

        color = BannerLayerOutColor(d.pop("color"))

        reason = d.pop("reason")

        banner_layer_out = cls(
            slot=slot,
            pattern=pattern,
            color=color,
            reason=reason,
        )

        banner_layer_out.additional_properties = d
        return banner_layer_out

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
