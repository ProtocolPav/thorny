from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.crew_mate_out import CrewMateOut


T = TypeVar("T", bound="CrewOut")


@_attrs_define
class CrewOut:
    """
    Attributes:
        crew (list[CrewMateOut]):
        duo (CrewMateOut | None | Unset):
    """

    crew: list[CrewMateOut]
    duo: CrewMateOut | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.crew_mate_out import CrewMateOut

        crew = []
        for crew_item_data in self.crew:
            crew_item = crew_item_data.to_dict()
            crew.append(crew_item)

        duo: dict[str, Any] | None | Unset
        if isinstance(self.duo, Unset):
            duo = UNSET
        elif isinstance(self.duo, CrewMateOut):
            duo = self.duo.to_dict()
        else:
            duo = self.duo

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "crew": crew,
            }
        )
        if duo is not UNSET:
            field_dict["duo"] = duo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.crew_mate_out import CrewMateOut

        d = dict(src_dict)
        crew = []
        _crew = d.pop("crew")
        for crew_item_data in _crew:
            crew_item = CrewMateOut.from_dict(crew_item_data)

            crew.append(crew_item)

        def _parse_duo(data: object) -> CrewMateOut | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                duo_type_0 = CrewMateOut.from_dict(data)

                return duo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CrewMateOut | None | Unset, data)

        duo = _parse_duo(d.pop("duo", UNSET))

        crew_out = cls(
            crew=crew,
            duo=duo,
        )

        crew_out.additional_properties = d
        return crew_out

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
