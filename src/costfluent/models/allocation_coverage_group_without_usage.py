from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AllocationCoverageGroupWithoutUsage")


@_attrs_define
class AllocationCoverageGroupWithoutUsage:
    """
    Attributes:
        values (list[str]):
        cost (str):
        beyond_cap (bool):
    """

    values: list[str]
    cost: str
    beyond_cap: bool

    def to_dict(self) -> dict[str, Any]:
        values = self.values

        cost = self.cost

        beyond_cap = self.beyond_cap

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
                "cost": cost,
                "beyondCap": beyond_cap,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        values = cast(list[str], d.pop("values"))

        cost = d.pop("cost")

        beyond_cap = d.pop("beyondCap")

        allocation_coverage_group_without_usage = cls(
            values=values,
            cost=cost,
            beyond_cap=beyond_cap,
        )

        return allocation_coverage_group_without_usage
