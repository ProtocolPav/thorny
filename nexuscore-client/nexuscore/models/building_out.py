from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.reference_count import ReferenceCount


T = TypeVar("T", bound="BuildingOut")


@_attrs_define
class BuildingOut:
    """
    Attributes:
        blocks_placed (int):
        percentile (float): Share of the server's players with a strictly lower value, 0-1
        palette (list[ReferenceCount]):
    """

    blocks_placed: int
    percentile: float
    palette: list[ReferenceCount]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        blocks_placed = self.blocks_placed

        percentile = self.percentile

        palette = []
        for palette_item_data in self.palette:
            palette_item = palette_item_data.to_dict()
            palette.append(palette_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "blocks_placed": blocks_placed,
                "percentile": percentile,
                "palette": palette,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reference_count import ReferenceCount

        d = dict(src_dict)
        blocks_placed = d.pop("blocks_placed")

        percentile = d.pop("percentile")

        palette = []
        _palette = d.pop("palette")
        for palette_item_data in _palette:
            palette_item = ReferenceCount.from_dict(palette_item_data)

            palette.append(palette_item)

        building_out = cls(
            blocks_placed=blocks_placed,
            percentile=percentile,
            palette=palette,
        )

        building_out.additional_properties = d
        return building_out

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
