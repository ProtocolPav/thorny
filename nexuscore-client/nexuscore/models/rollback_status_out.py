from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rollback_status_out_status import RollbackStatusOutStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="RollbackStatusOut")


@_attrs_define
class RollbackStatusOut:
    """
    Attributes:
        status (RollbackStatusOutStatus):
        position (int): Place in the compute queue, from 1. 0 when computing or done
        progress (float): Rough progress of the computation, 0-1
        error (None | str | Unset): Why the last computation failed
    """

    status: RollbackStatusOutStatus
    position: int
    progress: float
    error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        position = self.position

        progress = self.progress

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "position": position,
                "progress": progress,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = RollbackStatusOutStatus(d.pop("status"))

        position = d.pop("position")

        progress = d.pop("progress")

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        rollback_status_out = cls(
            status=status,
            position=position,
            progress=progress,
            error=error,
        )

        rollback_status_out.additional_properties = d
        return rollback_status_out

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
