from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="VirtualTagRuleClaimResponse")


@_attrs_define
class VirtualTagRuleClaimResponse:
    """
    Attributes:
        cost (str):
        by_rule_index (int | None | Unset):
    """

    cost: str
    by_rule_index: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cost = self.cost

        by_rule_index: int | None | Unset
        if isinstance(self.by_rule_index, Unset):
            by_rule_index = UNSET
        else:
            by_rule_index = self.by_rule_index

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cost": cost,
            }
        )
        if by_rule_index is not UNSET:
            field_dict["byRuleIndex"] = by_rule_index

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        cost = d.pop("cost")

        def _parse_by_rule_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        by_rule_index = _parse_by_rule_index(d.pop("byRuleIndex", UNSET))

        virtual_tag_rule_claim_response = cls(
            cost=cost,
            by_rule_index=by_rule_index,
        )

        return virtual_tag_rule_claim_response
