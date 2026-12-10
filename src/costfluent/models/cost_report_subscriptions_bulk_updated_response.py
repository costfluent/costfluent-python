from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostReportSubscriptionsBulkUpdatedResponse")


@_attrs_define
class CostReportSubscriptionsBulkUpdatedResponse:
    """
    Attributes:
        updated (int):
    """

    updated: int

    def to_dict(self) -> dict[str, Any]:
        updated = self.updated

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "updated": updated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        updated = d.pop("updated")

        cost_report_subscriptions_bulk_updated_response = cls(
            updated=updated,
        )

        return cost_report_subscriptions_bulk_updated_response
