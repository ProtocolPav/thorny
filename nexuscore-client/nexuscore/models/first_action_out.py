from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.first_action_out_type import FirstActionOutType
from ..types import UNSET, Unset

T = TypeVar("T", bound="FirstActionOut")


@_attrs_define
class FirstActionOut:
    """
    Attributes:
        type_ (FirstActionOutType):
        reference (str):
        dimension (str):
        coordinates (list[int] | None | Unset):
    """

    type_: FirstActionOutType
    reference: str
    dimension: str
    coordinates: list[int] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        reference = self.reference

        dimension = self.dimension

        coordinates: list[int] | None | Unset
        if isinstance(self.coordinates, Unset):
            coordinates = UNSET
        elif isinstance(self.coordinates, list):
            coordinates = self.coordinates

        else:
            coordinates = self.coordinates

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "reference": reference,
                "dimension": dimension,
            }
        )
        if coordinates is not UNSET:
            field_dict["coordinates"] = coordinates

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = FirstActionOutType(d.pop("type"))

        reference = d.pop("reference")

        dimension = d.pop("dimension")

        def _parse_coordinates(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                coordinates_type_0 = cast(list[int], data)

                return coordinates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        coordinates = _parse_coordinates(d.pop("coordinates", UNSET))

        first_action_out = cls(
            type_=type_,
            reference=reference,
            dimension=dimension,
            coordinates=coordinates,
        )

        first_action_out.additional_properties = d
        return first_action_out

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
