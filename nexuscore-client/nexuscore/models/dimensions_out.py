from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DimensionsOut")


@_attrs_define
class DimensionsOut:
    """
    Attributes:
        overworld (float):
        nether (float):
        the_end (float):
    """

    overworld: float
    nether: float
    the_end: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        overworld = self.overworld

        nether = self.nether

        the_end = self.the_end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "overworld": overworld,
                "nether": nether,
                "the_end": the_end,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        overworld = d.pop("overworld")

        nether = d.pop("nether")

        the_end = d.pop("the_end")

        dimensions_out = cls(
            overworld=overworld,
            nether=nether,
            the_end=the_end,
        )

        dimensions_out.additional_properties = d
        return dimensions_out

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
