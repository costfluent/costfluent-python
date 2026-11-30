from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostMover")


@_attrs_define
class CostMover:
    """
    Attributes:
        value (str):
        current_cost (str):
        previous_cost (str):
        change (str):
        change_percent (float | None | Unset):
    """

    value: str
    current_cost: str
    previous_cost: str
    change: str
    change_percent: float | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        current_cost = self.current_cost

        previous_cost = self.previous_cost

        change = self.change

        change_percent: float | None | Unset
        if isinstance(self.change_percent, Unset):
            change_percent = UNSET
        else:
            change_percent = self.change_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "currentCost": current_cost,
                "previousCost": previous_cost,
                "change": change,
            }
        )
        if change_percent is not UNSET:
            field_dict["changePercent"] = change_percent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        value = d.pop("value")

        current_cost = d.pop("currentCost")

        previous_cost = d.pop("previousCost")

        change = d.pop("change")

        def _parse_change_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        change_percent = _parse_change_percent(d.pop("changePercent", UNSET))

        cost_mover = cls(
            value=value,
            current_cost=current_cost,
            previous_cost=previous_cost,
            change=change,
            change_percent=change_percent,
        )

        return cost_mover
