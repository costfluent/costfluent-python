from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostRunRate")


@_attrs_define
class CostRunRate:
    """
    Attributes:
        projected_period_cost (str):
        lower_bound (str):
        upper_bound (str):
        observed_days (int):
        period_days (int):
        method (str):
    """

    projected_period_cost: str
    lower_bound: str
    upper_bound: str
    observed_days: int
    period_days: int
    method: str

    def to_dict(self) -> dict[str, Any]:
        projected_period_cost = self.projected_period_cost

        lower_bound = self.lower_bound

        upper_bound = self.upper_bound

        observed_days = self.observed_days

        period_days = self.period_days

        method = self.method

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "projectedPeriodCost": projected_period_cost,
                "lowerBound": lower_bound,
                "upperBound": upper_bound,
                "observedDays": observed_days,
                "periodDays": period_days,
                "method": method,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        projected_period_cost = d.pop("projectedPeriodCost")

        lower_bound = d.pop("lowerBound")

        upper_bound = d.pop("upperBound")

        observed_days = d.pop("observedDays")

        period_days = d.pop("periodDays")

        method = d.pop("method")

        cost_run_rate = cls(
            projected_period_cost=projected_period_cost,
            lower_bound=lower_bound,
            upper_bound=upper_bound,
            observed_days=observed_days,
            period_days=period_days,
            method=method,
        )

        return cost_run_rate
