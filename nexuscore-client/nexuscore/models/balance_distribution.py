from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.quest_type_balance import QuestTypeBalance


T = TypeVar("T", bound="BalanceDistribution")


@_attrs_define
class BalanceDistribution:
    """
    Attributes:
        objective_median (float | None): Median Nugs reward on an objective
        objective_p90 (float | None): 90th percentile Nugs reward on an objective
        objective_max (int | None): Largest Nugs reward on an objective
        objectives (int): Number of objective Nugs rewards this is based on
        by_quest_type (list[QuestTypeBalance]): Median total Nugs per quest, by quest type
    """

    objective_median: float | None
    objective_p90: float | None
    objective_max: int | None
    objectives: int
    by_quest_type: list[QuestTypeBalance]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        objective_median: float | None
        objective_median = self.objective_median

        objective_p90: float | None
        objective_p90 = self.objective_p90

        objective_max: int | None
        objective_max = self.objective_max

        objectives = self.objectives

        by_quest_type = []
        for by_quest_type_item_data in self.by_quest_type:
            by_quest_type_item = by_quest_type_item_data.to_dict()
            by_quest_type.append(by_quest_type_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "objective_median": objective_median,
                "objective_p90": objective_p90,
                "objective_max": objective_max,
                "objectives": objectives,
                "by_quest_type": by_quest_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.quest_type_balance import QuestTypeBalance

        d = dict(src_dict)

        def _parse_objective_median(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        objective_median = _parse_objective_median(d.pop("objective_median"))

        def _parse_objective_p90(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        objective_p90 = _parse_objective_p90(d.pop("objective_p90"))

        def _parse_objective_max(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        objective_max = _parse_objective_max(d.pop("objective_max"))

        objectives = d.pop("objectives")

        by_quest_type = []
        _by_quest_type = d.pop("by_quest_type")
        for by_quest_type_item_data in _by_quest_type:
            by_quest_type_item = QuestTypeBalance.from_dict(by_quest_type_item_data)

            by_quest_type.append(by_quest_type_item)

        balance_distribution = cls(
            objective_median=objective_median,
            objective_p90=objective_p90,
            objective_max=objective_max,
            objectives=objectives,
            by_quest_type=by_quest_type,
        )

        balance_distribution.additional_properties = d
        return balance_distribution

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
