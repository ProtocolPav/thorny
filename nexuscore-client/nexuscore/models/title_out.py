from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.title_out_key import TitleOutKey

T = TypeVar("T", bound="TitleOut")


@_attrs_define
class TitleOut:
    """
    Attributes:
        key (TitleOutKey):
        name (str):
        reason (str):
        metric (str): The metric this title was won on
        value (float | int): The player's value for the metric. Shares are 0-1
        percentile (float): Share of the server's players with a strictly lower value, 0-1
        rarity (int): How many players on the server won this same title
        players (int): How many players the server baseline has
    """

    key: TitleOutKey
    name: str
    reason: str
    metric: str
    value: float | int
    percentile: float
    rarity: int
    players: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key.value

        name = self.name

        reason = self.reason

        metric = self.metric

        value: float | int
        value = self.value

        percentile = self.percentile

        rarity = self.rarity

        players = self.players

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "name": name,
                "reason": reason,
                "metric": metric,
                "value": value,
                "percentile": percentile,
                "rarity": rarity,
                "players": players,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = TitleOutKey(d.pop("key"))

        name = d.pop("name")

        reason = d.pop("reason")

        metric = d.pop("metric")

        def _parse_value(data: object) -> float | int:
            return cast(float | int, data)

        value = _parse_value(d.pop("value"))

        percentile = d.pop("percentile")

        rarity = d.pop("rarity")

        players = d.pop("players")

        title_out = cls(
            key=key,
            name=name,
            reason=reason,
            metric=metric,
            value=value,
            percentile=percentile,
            rarity=rarity,
            players=players,
        )

        title_out.additional_properties = d
        return title_out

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
