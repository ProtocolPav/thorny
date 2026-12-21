from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.balance_distribution import BalanceDistribution
    from ..models.reward_usage_out import RewardUsageOut


T = TypeVar("T", bound="RewardStatisticsOut")


@_attrs_define
class RewardStatisticsOut:
    """
    Attributes:
        generated_at (datetime.datetime): When these statistics were calculated
        window_start (datetime.datetime): Start of the recent window
        rewards (list[RewardUsageOut]): Usage per reward, most given recently first. Only rewards that have been given
            at least once
        balance_distribution (BalanceDistribution):
    """

    generated_at: datetime.datetime
    window_start: datetime.datetime
    rewards: list[RewardUsageOut]
    balance_distribution: BalanceDistribution
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        generated_at = self.generated_at.isoformat()

        window_start = self.window_start.isoformat()

        rewards = []
        for rewards_item_data in self.rewards:
            rewards_item = rewards_item_data.to_dict()
            rewards.append(rewards_item)

        balance_distribution = self.balance_distribution.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "generated_at": generated_at,
                "window_start": window_start,
                "rewards": rewards,
                "balance_distribution": balance_distribution,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.balance_distribution import BalanceDistribution
        from ..models.reward_usage_out import RewardUsageOut

        d = dict(src_dict)
        generated_at = datetime.datetime.fromisoformat(d.pop("generated_at"))

        window_start = datetime.datetime.fromisoformat(d.pop("window_start"))

        rewards = []
        _rewards = d.pop("rewards")
        for rewards_item_data in _rewards:
            rewards_item = RewardUsageOut.from_dict(rewards_item_data)

            rewards.append(rewards_item)

        balance_distribution = BalanceDistribution.from_dict(d.pop("balance_distribution"))

        reward_statistics_out = cls(
            generated_at=generated_at,
            window_start=window_start,
            rewards=rewards,
            balance_distribution=balance_distribution,
        )

        reward_statistics_out.additional_properties = d
        return reward_statistics_out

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
