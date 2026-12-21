from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.reward_usage_week import RewardUsageWeek


T = TypeVar("T", bound="RewardUsageOut")


@_attrs_define
class RewardUsageOut:
    """
    Attributes:
        item (None | str): The item ID. `null` means the balance (Nugs) reward
        total_amount (int): All-time amount given. Item count for items, Nugs for balance
        total_grants (int): All-time number of times this reward was given
        recent_amount (int): Amount given in the recent window
        recent_grants (int): Times given in the recent window
        recent_players (int): Distinct players who received it in the recent window
        baseline_amount (float | None): Average amount given per window over the `baseline_windows` windows before the
            recent one. `null` when the baseline is turned off
        last_given_at (datetime.datetime | None): When this reward was last given
        weekly (list[RewardUsageWeek]): Amount given per rolling 7-day bucket, oldest first
    """

    item: None | str
    total_amount: int
    total_grants: int
    recent_amount: int
    recent_grants: int
    recent_players: int
    baseline_amount: float | None
    last_given_at: datetime.datetime | None
    weekly: list[RewardUsageWeek]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item: None | str
        item = self.item

        total_amount = self.total_amount

        total_grants = self.total_grants

        recent_amount = self.recent_amount

        recent_grants = self.recent_grants

        recent_players = self.recent_players

        baseline_amount: float | None
        baseline_amount = self.baseline_amount

        last_given_at: None | str
        if isinstance(self.last_given_at, datetime.datetime):
            last_given_at = self.last_given_at.isoformat()
        else:
            last_given_at = self.last_given_at

        weekly = []
        for weekly_item_data in self.weekly:
            weekly_item = weekly_item_data.to_dict()
            weekly.append(weekly_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "item": item,
                "total_amount": total_amount,
                "total_grants": total_grants,
                "recent_amount": recent_amount,
                "recent_grants": recent_grants,
                "recent_players": recent_players,
                "baseline_amount": baseline_amount,
                "last_given_at": last_given_at,
                "weekly": weekly,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reward_usage_week import RewardUsageWeek

        d = dict(src_dict)

        def _parse_item(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        item = _parse_item(d.pop("item"))

        total_amount = d.pop("total_amount")

        total_grants = d.pop("total_grants")

        recent_amount = d.pop("recent_amount")

        recent_grants = d.pop("recent_grants")

        recent_players = d.pop("recent_players")

        def _parse_baseline_amount(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        baseline_amount = _parse_baseline_amount(d.pop("baseline_amount"))

        def _parse_last_given_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_given_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_given_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_given_at = _parse_last_given_at(d.pop("last_given_at"))

        weekly = []
        _weekly = d.pop("weekly")
        for weekly_item_data in _weekly:
            weekly_item = RewardUsageWeek.from_dict(weekly_item_data)

            weekly.append(weekly_item)

        reward_usage_out = cls(
            item=item,
            total_amount=total_amount,
            total_grants=total_grants,
            recent_amount=recent_amount,
            recent_grants=recent_grants,
            recent_players=recent_players,
            baseline_amount=baseline_amount,
            last_given_at=last_given_at,
            weekly=weekly,
        )

        reward_usage_out.additional_properties = d
        return reward_usage_out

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
