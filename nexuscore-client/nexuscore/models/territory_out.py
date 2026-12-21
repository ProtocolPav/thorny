from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chunk_count import ChunkCount
    from ..models.chunk_out import ChunkOut
    from ..models.furthest_out import FurthestOut


T = TypeVar("T", bound="TerritoryOut")


@_attrs_define
class TerritoryOut:
    """
    Attributes:
        chunks (int):
        percentile (float): Share of the server's players with a strictly lower value, 0-1
        heatmap (list[ChunkCount]): Overworld chunks, top 400 by actions
        home_chunk (ChunkOut | None | Unset): The overworld chunk with the most actions
        furthest (FurthestOut | None | Unset): The overworld block furthest from 0, 0
    """

    chunks: int
    percentile: float
    heatmap: list[ChunkCount]
    home_chunk: ChunkOut | None | Unset = UNSET
    furthest: FurthestOut | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.chunk_out import ChunkOut
        from ..models.furthest_out import FurthestOut

        chunks = self.chunks

        percentile = self.percentile

        heatmap = []
        for heatmap_item_data in self.heatmap:
            heatmap_item = heatmap_item_data.to_dict()
            heatmap.append(heatmap_item)

        home_chunk: dict[str, Any] | None | Unset
        if isinstance(self.home_chunk, Unset):
            home_chunk = UNSET
        elif isinstance(self.home_chunk, ChunkOut):
            home_chunk = self.home_chunk.to_dict()
        else:
            home_chunk = self.home_chunk

        furthest: dict[str, Any] | None | Unset
        if isinstance(self.furthest, Unset):
            furthest = UNSET
        elif isinstance(self.furthest, FurthestOut):
            furthest = self.furthest.to_dict()
        else:
            furthest = self.furthest

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "chunks": chunks,
                "percentile": percentile,
                "heatmap": heatmap,
            }
        )
        if home_chunk is not UNSET:
            field_dict["home_chunk"] = home_chunk
        if furthest is not UNSET:
            field_dict["furthest"] = furthest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chunk_count import ChunkCount
        from ..models.chunk_out import ChunkOut
        from ..models.furthest_out import FurthestOut

        d = dict(src_dict)
        chunks = d.pop("chunks")

        percentile = d.pop("percentile")

        heatmap = []
        _heatmap = d.pop("heatmap")
        for heatmap_item_data in _heatmap:
            heatmap_item = ChunkCount.from_dict(heatmap_item_data)

            heatmap.append(heatmap_item)

        def _parse_home_chunk(data: object) -> ChunkOut | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                home_chunk_type_0 = ChunkOut.from_dict(data)

                return home_chunk_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChunkOut | None | Unset, data)

        home_chunk = _parse_home_chunk(d.pop("home_chunk", UNSET))

        def _parse_furthest(data: object) -> FurthestOut | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                furthest_type_0 = FurthestOut.from_dict(data)

                return furthest_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FurthestOut | None | Unset, data)

        furthest = _parse_furthest(d.pop("furthest", UNSET))

        territory_out = cls(
            chunks=chunks,
            percentile=percentile,
            heatmap=heatmap,
            home_chunk=home_chunk,
            furthest=furthest,
        )

        territory_out.additional_properties = d
        return territory_out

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
