from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.cost_alert_event_response import CostAlertEventResponse
    from ..models.noted_report_response import NotedReportResponse


T = TypeVar("T", bound="CostAlertEventMarkedExpectedResponse")


@_attrs_define
class CostAlertEventMarkedExpectedResponse:
    """
    Attributes:
        event (CostAlertEventResponse):
        reports (list[NotedReportResponse]):
    """

    event: CostAlertEventResponse
    reports: list[NotedReportResponse]

    def to_dict(self) -> dict[str, Any]:
        event = self.event.to_dict()

        reports = []
        for reports_item_data in self.reports:
            reports_item = reports_item_data.to_dict()
            reports.append(reports_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "event": event,
                "reports": reports,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_event_response import CostAlertEventResponse
        from ..models.noted_report_response import NotedReportResponse

        d = dict(src_dict)
        event = CostAlertEventResponse.from_dict(d.pop("event"))

        reports = []
        _reports = d.pop("reports")
        for reports_item_data in _reports:
            reports_item = NotedReportResponse.from_dict(reports_item_data)

            reports.append(reports_item)

        cost_alert_event_marked_expected_response = cls(
            event=event,
            reports=reports,
        )

        return cost_alert_event_marked_expected_response
