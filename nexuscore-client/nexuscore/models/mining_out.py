from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.depth_band_out import DepthBandOut
    from ..models.reference_count import ReferenceCount


T = TypeVar("T", bound="MiningOut")


@_attrs_define
class MiningOut:
    """
    Attributes:
        blocks_mined (int):
        percentile (float): Share of the server's players with a strictly lower value, 0-1
        top_blocks (list[ReferenceCount]):
        ores (list[ReferenceCount]):
        depth_bands (list[DepthBandOut]):
        deepest_y (int | None | Unset):
    """

    blocks_mined: int
    percentile: float
    top_blocks: list[ReferenceCount]
    ores: list[ReferenceCount]
    depth_bands: list[DepthBandOut]
    deepest_y: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        blocks_mined = self.blocks_mined

        percentile = self.percentile

        top_blocks = []
        for top_blocks_item_data in self.top_blocks:
            top_blocks_item = top_blocks_item_data.to_dict()
            top_blocks.append(top_blocks_item)

        ores = []
        for ores_item_data in self.ores:
            ores_item = ores_item_data.to_dict()
            ores.append(ores_item)

        depth_bands = []
        for depth_bands_item_data in self.depth_bands:
            depth_bands_item = depth_bands_item_data.to_dict()
            depth_bands.append(depth_bands_item)

        deepest_y: int | None | Unset
        if isinstance(self.deepest_y, Unset):
            deepest_y = UNSET
        else:
            deepest_y = self.deepest_y

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "blocks_mined": blocks_mined,
                "percentile": percentile,
                "top_blocks": top_blocks,
                "ores": ores,
                "depth_bands": depth_bands,
            }
        )
        if deepest_y is not UNSET:
            field_dict["deepest_y"] = deepest_y

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.depth_band_out import DepthBandOut
        from ..models.reference_count import ReferenceCount

        d = dict(src_dict)
        blocks_mined = d.pop("blocks_mined")

        percentile = d.pop("percentile")

        top_blocks = []
        _top_blocks = d.pop("top_blocks")
        for top_blocks_item_data in _top_blocks:
            top_blocks_item = ReferenceCount.from_dict(top_blocks_item_data)

            top_blocks.append(top_blocks_item)

        ores = []
        _ores = d.pop("ores")
        for ores_item_data in _ores:
            ores_item = ReferenceCount.from_dict(ores_item_data)

            ores.append(ores_item)

        depth_bands = []
        _depth_bands = d.pop("depth_bands")
        for depth_bands_item_data in _depth_bands:
            depth_bands_item = DepthBandOut.from_dict(depth_bands_item_data)

            depth_bands.append(depth_bands_item)

        def _parse_deepest_y(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        deepest_y = _parse_deepest_y(d.pop("deepest_y", UNSET))

        mining_out = cls(
            blocks_mined=blocks_mined,
            percentile=percentile,
            top_blocks=top_blocks,
            ores=ores,
            depth_bands=depth_bands,
            deepest_y=deepest_y,
        )

        mining_out.additional_properties = d
        return mining_out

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
