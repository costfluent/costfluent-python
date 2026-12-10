from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostReportSubscriptionRunResentResponse")


@_attrs_define
class CostReportSubscriptionRunResentResponse:
    """
    Attributes:
        resent (int):
        added (int):
    """

    resent: int
    added: int

    def to_dict(self) -> dict[str, Any]:
        resent = self.resent

        added = self.added

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resent": resent,
                "added": added,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        resent = d.pop("resent")

        added = d.pop("added")

        cost_report_subscription_run_resent_response = cls(
            resent=resent,
            added=added,
        )

        return cost_report_subscription_run_resent_response
