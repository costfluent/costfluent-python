from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_report_subscription_bulk_action import (
    CostReportSubscriptionBulkAction,
)

T = TypeVar("T", bound="BulkUpdateCostReportSubscriptionsRequest")


@_attrs_define
class BulkUpdateCostReportSubscriptionsRequest:
    """
    Attributes:
        workspace_id (str):
        subscription_ids (list[str]):
        action (CostReportSubscriptionBulkAction):
    """

    workspace_id: str
    subscription_ids: list[str]
    action: CostReportSubscriptionBulkAction

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        subscription_ids = self.subscription_ids

        action = self.action.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "subscriptionIds": subscription_ids,
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        subscription_ids = cast(list[str], d.pop("subscriptionIds"))

        action = CostReportSubscriptionBulkAction(d.pop("action"))

        bulk_update_cost_report_subscriptions_request = cls(
            workspace_id=workspace_id,
            subscription_ids=subscription_ids,
            action=action,
        )

        return bulk_update_cost_report_subscriptions_request
