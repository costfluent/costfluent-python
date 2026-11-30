from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AllocationDryRunClaimResponse")


@_attrs_define
class AllocationDryRunClaimResponse:
    """
    Attributes:
        rule_id (str):
        name (str):
        cost (str):
    """

    rule_id: str
    name: str
    cost: str

    def to_dict(self) -> dict[str, Any]:
        rule_id = self.rule_id

        name = self.name

        cost = self.cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ruleId": rule_id,
                "name": name,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rule_id = d.pop("ruleId")

        name = d.pop("name")

        cost = d.pop("cost")

        allocation_dry_run_claim_response = cls(
            rule_id=rule_id,
            name=name,
            cost=cost,
        )

        return allocation_dry_run_claim_response
