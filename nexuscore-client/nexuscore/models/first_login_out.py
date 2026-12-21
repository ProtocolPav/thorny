from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.first_action_out import FirstActionOut


T = TypeVar("T", bound="FirstLoginOut")


@_attrs_define
class FirstLoginOut:
    """
    Attributes:
        time (datetime.datetime | None | Unset):
        first_action (FirstActionOut | None | Unset):
    """

    time: datetime.datetime | None | Unset = UNSET
    first_action: FirstActionOut | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.first_action_out import FirstActionOut

        time: None | str | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        elif isinstance(self.time, datetime.datetime):
            time = self.time.isoformat()
        else:
            time = self.time

        first_action: dict[str, Any] | None | Unset
        if isinstance(self.first_action, Unset):
            first_action = UNSET
        elif isinstance(self.first_action, FirstActionOut):
            first_action = self.first_action.to_dict()
        else:
            first_action = self.first_action

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if first_action is not UNSET:
            field_dict["first_action"] = first_action

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.first_action_out import FirstActionOut

        d = dict(src_dict)

        def _parse_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_type_0 = datetime.datetime.fromisoformat(data)

                return time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        time = _parse_time(d.pop("time", UNSET))

        def _parse_first_action(data: object) -> FirstActionOut | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                first_action_type_0 = FirstActionOut.from_dict(data)

                return first_action_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FirstActionOut | None | Unset, data)

        first_action = _parse_first_action(d.pop("first_action", UNSET))

        first_login_out = cls(
            time=time,
            first_action=first_action,
        )

        first_login_out.additional_properties = d
        return first_login_out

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
