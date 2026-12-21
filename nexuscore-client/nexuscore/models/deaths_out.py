from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cause_count import CauseCount
    from ..models.day_count import DayCount


T = TypeVar("T", bound="DeathsOut")


@_attrs_define
class DeathsOut:
    """
    Attributes:
        deaths (int):
        percentile (float): Share of the server's players with a strictly lower value, 0-1
        causes (list[CauseCount]):
        nemesis (CauseCount | None | Unset):
        worst_day (DayCount | None | Unset):
    """

    deaths: int
    percentile: float
    causes: list[CauseCount]
    nemesis: CauseCount | None | Unset = UNSET
    worst_day: DayCount | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.cause_count import CauseCount
        from ..models.day_count import DayCount

        deaths = self.deaths

        percentile = self.percentile

        causes = []
        for causes_item_data in self.causes:
            causes_item = causes_item_data.to_dict()
            causes.append(causes_item)

        nemesis: dict[str, Any] | None | Unset
        if isinstance(self.nemesis, Unset):
            nemesis = UNSET
        elif isinstance(self.nemesis, CauseCount):
            nemesis = self.nemesis.to_dict()
        else:
            nemesis = self.nemesis

        worst_day: dict[str, Any] | None | Unset
        if isinstance(self.worst_day, Unset):
            worst_day = UNSET
        elif isinstance(self.worst_day, DayCount):
            worst_day = self.worst_day.to_dict()
        else:
            worst_day = self.worst_day

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deaths": deaths,
                "percentile": percentile,
                "causes": causes,
            }
        )
        if nemesis is not UNSET:
            field_dict["nemesis"] = nemesis
        if worst_day is not UNSET:
            field_dict["worst_day"] = worst_day

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cause_count import CauseCount
        from ..models.day_count import DayCount

        d = dict(src_dict)
        deaths = d.pop("deaths")

        percentile = d.pop("percentile")

        causes = []
        _causes = d.pop("causes")
        for causes_item_data in _causes:
            causes_item = CauseCount.from_dict(causes_item_data)

            causes.append(causes_item)

        def _parse_nemesis(data: object) -> CauseCount | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                nemesis_type_0 = CauseCount.from_dict(data)

                return nemesis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CauseCount | None | Unset, data)

        nemesis = _parse_nemesis(d.pop("nemesis", UNSET))

        def _parse_worst_day(data: object) -> DayCount | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                worst_day_type_0 = DayCount.from_dict(data)

                return worst_day_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DayCount | None | Unset, data)

        worst_day = _parse_worst_day(d.pop("worst_day", UNSET))

        deaths_out = cls(
            deaths=deaths,
            percentile=percentile,
            causes=causes,
            nemesis=nemesis,
            worst_day=worst_day,
        )

        deaths_out.additional_properties = d
        return deaths_out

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
