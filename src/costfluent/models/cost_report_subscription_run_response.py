from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.cost_report_subscription_run_destination_response import (
        CostReportSubscriptionRunDestinationResponse,
    )


T = TypeVar("T", bound="CostReportSubscriptionRunResponse")


@_attrs_define
class CostReportSubscriptionRunResponse:
    """
    Attributes:
        id (str):
        at (datetime.datetime):
        requested (bool):
        destinations (list[CostReportSubscriptionRunDestinationResponse]):
    """

    id: str
    at: datetime.datetime
    requested: bool
    destinations: list[CostReportSubscriptionRunDestinationResponse]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        at = self.at.isoformat()

        requested = self.requested

        destinations = []
        for destinations_item_data in self.destinations:
            destinations_item = destinations_item_data.to_dict()
            destinations.append(destinations_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "at": at,
                "requested": requested,
                "destinations": destinations,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_subscription_run_destination_response import (
            CostReportSubscriptionRunDestinationResponse,
        )

        d = dict(src_dict)
        id = d.pop("id")

        at = datetime.datetime.fromisoformat(d.pop("at"))

        requested = d.pop("requested")

        destinations = []
        _destinations = d.pop("destinations")
        for destinations_item_data in _destinations:
            destinations_item = CostReportSubscriptionRunDestinationResponse.from_dict(
                destinations_item_data
            )

            destinations.append(destinations_item)

        cost_report_subscription_run_response = cls(
            id=id,
            at=at,
            requested=requested,
            destinations=destinations,
        )

        return cost_report_subscription_run_response
