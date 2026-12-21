from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mob_count import MobCount
    from ..models.rarest_kill_out import RarestKillOut


T = TypeVar("T", bound="BestiaryOut")


@_attrs_define
class BestiaryOut:
    """
    Attributes:
        kills (int):
        percentile (float): Share of the server's players with a strictly lower value, 0-1
        mobs (list[MobCount]):
        rarest_kill (None | RarestKillOut | Unset):
    """

    kills: int
    percentile: float
    mobs: list[MobCount]
    rarest_kill: None | RarestKillOut | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.rarest_kill_out import RarestKillOut

        kills = self.kills

        percentile = self.percentile

        mobs = []
        for mobs_item_data in self.mobs:
            mobs_item = mobs_item_data.to_dict()
            mobs.append(mobs_item)

        rarest_kill: dict[str, Any] | None | Unset
        if isinstance(self.rarest_kill, Unset):
            rarest_kill = UNSET
        elif isinstance(self.rarest_kill, RarestKillOut):
            rarest_kill = self.rarest_kill.to_dict()
        else:
            rarest_kill = self.rarest_kill

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kills": kills,
                "percentile": percentile,
                "mobs": mobs,
            }
        )
        if rarest_kill is not UNSET:
            field_dict["rarest_kill"] = rarest_kill

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mob_count import MobCount
        from ..models.rarest_kill_out import RarestKillOut

        d = dict(src_dict)
        kills = d.pop("kills")

        percentile = d.pop("percentile")

        mobs = []
        _mobs = d.pop("mobs")
        for mobs_item_data in _mobs:
            mobs_item = MobCount.from_dict(mobs_item_data)

            mobs.append(mobs_item)

        def _parse_rarest_kill(data: object) -> None | RarestKillOut | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rarest_kill_type_0 = RarestKillOut.from_dict(data)

                return rarest_kill_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RarestKillOut | Unset, data)

        rarest_kill = _parse_rarest_kill(d.pop("rarest_kill", UNSET))

        bestiary_out = cls(
            kills=kills,
            percentile=percentile,
            mobs=mobs,
            rarest_kill=rarest_kill,
        )

        bestiary_out.additional_properties = d
        return bestiary_out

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
