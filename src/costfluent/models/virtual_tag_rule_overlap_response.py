from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.virtual_tag_rule_claim_response import VirtualTagRuleClaimResponse


T = TypeVar("T", bound="VirtualTagRuleOverlapResponse")


@_attrs_define
class VirtualTagRuleOverlapResponse:
    """
    Attributes:
        rule_index (int):
        matched_cost (str):
        claimed_cost (str):
        claimed_earlier (list[VirtualTagRuleClaimResponse]):
    """

    rule_index: int
    matched_cost: str
    claimed_cost: str
    claimed_earlier: list[VirtualTagRuleClaimResponse]

    def to_dict(self) -> dict[str, Any]:
        rule_index = self.rule_index

        matched_cost = self.matched_cost

        claimed_cost = self.claimed_cost

        claimed_earlier = []
        for claimed_earlier_item_data in self.claimed_earlier:
            claimed_earlier_item = claimed_earlier_item_data.to_dict()
            claimed_earlier.append(claimed_earlier_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ruleIndex": rule_index,
                "matchedCost": matched_cost,
                "claimedCost": claimed_cost,
                "claimedEarlier": claimed_earlier,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.virtual_tag_rule_claim_response import VirtualTagRuleClaimResponse

        d = dict(src_dict)
        rule_index = d.pop("ruleIndex")

        matched_cost = d.pop("matchedCost")

        claimed_cost = d.pop("claimedCost")

        claimed_earlier = []
        _claimed_earlier = d.pop("claimedEarlier")
        for claimed_earlier_item_data in _claimed_earlier:
            claimed_earlier_item = VirtualTagRuleClaimResponse.from_dict(
                claimed_earlier_item_data
            )

            claimed_earlier.append(claimed_earlier_item)

        virtual_tag_rule_overlap_response = cls(
            rule_index=rule_index,
            matched_cost=matched_cost,
            claimed_cost=claimed_cost,
            claimed_earlier=claimed_earlier,
        )

        return virtual_tag_rule_overlap_response
