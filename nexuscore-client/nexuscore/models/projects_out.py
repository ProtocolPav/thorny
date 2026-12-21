from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProjectsOut")


@_attrs_define
class ProjectsOut:
    """
    Attributes:
        joined (int):
        created (int):
        pins (int):
        names (list[str]):
    """

    joined: int
    created: int
    pins: int
    names: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        joined = self.joined

        created = self.created

        pins = self.pins

        names = self.names

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "joined": joined,
                "created": created,
                "pins": pins,
                "names": names,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        joined = d.pop("joined")

        created = d.pop("created")

        pins = d.pop("pins")

        names = cast(list[str], d.pop("names"))

        projects_out = cls(
            joined=joined,
            created=created,
            pins=pins,
            names=names,
        )

        projects_out.additional_properties = d
        return projects_out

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
