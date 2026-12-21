from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.busiest_day_out import BusiestDayOut
    from ..models.cause_count import CauseCount
    from ..models.hall_entry_out import HallEntryOut
    from ..models.server_totals import ServerTotals
    from ..models.title_count import TitleCount


T = TypeVar("T", bound="RollbackServerOut")


@_attrs_define
class RollbackServerOut:
    """
    Attributes:
        year (int): The year this Rollback covers
        data_until (datetime.date): The last UTC day (inclusive) of data in this Rollback
        players (int): How many players are in the server baseline
        totals (ServerTotals):
        titles (list[TitleCount]):
        hall (list[HallEntryOut]): Experimental. Players who finished watching their Rollback
        busiest_day (BusiestDayOut | None | Unset):
        top_death_cause (CauseCount | None | Unset):
    """

    year: int
    data_until: datetime.date
    players: int
    totals: ServerTotals
    titles: list[TitleCount]
    hall: list[HallEntryOut]
    busiest_day: BusiestDayOut | None | Unset = UNSET
    top_death_cause: CauseCount | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.busiest_day_out import BusiestDayOut
        from ..models.cause_count import CauseCount

        year = self.year

        data_until = self.data_until.isoformat()

        players = self.players

        totals = self.totals.to_dict()

        titles = []
        for titles_item_data in self.titles:
            titles_item = titles_item_data.to_dict()
            titles.append(titles_item)

        hall = []
        for hall_item_data in self.hall:
            hall_item = hall_item_data.to_dict()
            hall.append(hall_item)

        busiest_day: dict[str, Any] | None | Unset
        if isinstance(self.busiest_day, Unset):
            busiest_day = UNSET
        elif isinstance(self.busiest_day, BusiestDayOut):
            busiest_day = self.busiest_day.to_dict()
        else:
            busiest_day = self.busiest_day

        top_death_cause: dict[str, Any] | None | Unset
        if isinstance(self.top_death_cause, Unset):
            top_death_cause = UNSET
        elif isinstance(self.top_death_cause, CauseCount):
            top_death_cause = self.top_death_cause.to_dict()
        else:
            top_death_cause = self.top_death_cause

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "year": year,
                "data_until": data_until,
                "players": players,
                "totals": totals,
                "titles": titles,
                "hall": hall,
            }
        )
        if busiest_day is not UNSET:
            field_dict["busiest_day"] = busiest_day
        if top_death_cause is not UNSET:
            field_dict["top_death_cause"] = top_death_cause

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.busiest_day_out import BusiestDayOut
        from ..models.cause_count import CauseCount
        from ..models.hall_entry_out import HallEntryOut
        from ..models.server_totals import ServerTotals
        from ..models.title_count import TitleCount

        d = dict(src_dict)
        year = d.pop("year")

        data_until = datetime.date.fromisoformat(d.pop("data_until"))

        players = d.pop("players")

        totals = ServerTotals.from_dict(d.pop("totals"))

        titles = []
        _titles = d.pop("titles")
        for titles_item_data in _titles:
            titles_item = TitleCount.from_dict(titles_item_data)

            titles.append(titles_item)

        hall = []
        _hall = d.pop("hall")
        for hall_item_data in _hall:
            hall_item = HallEntryOut.from_dict(hall_item_data)

            hall.append(hall_item)

        def _parse_busiest_day(data: object) -> BusiestDayOut | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                busiest_day_type_0 = BusiestDayOut.from_dict(data)

                return busiest_day_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BusiestDayOut | None | Unset, data)

        busiest_day = _parse_busiest_day(d.pop("busiest_day", UNSET))

        def _parse_top_death_cause(data: object) -> CauseCount | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                top_death_cause_type_0 = CauseCount.from_dict(data)

                return top_death_cause_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CauseCount | None | Unset, data)

        top_death_cause = _parse_top_death_cause(d.pop("top_death_cause", UNSET))

        rollback_server_out = cls(
            year=year,
            data_until=data_until,
            players=players,
            totals=totals,
            titles=titles,
            hall=hall,
            busiest_day=busiest_day,
            top_death_cause=top_death_cause,
        )

        rollback_server_out.additional_properties = d
        return rollback_server_out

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
