from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.cost_alert_preview_day_response import CostAlertPreviewDayResponse


T = TypeVar("T", bound="CostAlertPreviewResponse")


@_attrs_define
class CostAlertPreviewResponse:
    """
    Attributes:
        currency (str):
        start_date (datetime.date):
        end_date (datetime.date):
        firing_days (int):
        notifications (int):
        days (list[CostAlertPreviewDayResponse]):
    """

    currency: str
    start_date: datetime.date
    end_date: datetime.date
    firing_days: int
    notifications: int
    days: list[CostAlertPreviewDayResponse]

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        start_date = self.start_date.isoformat()

        end_date = self.end_date.isoformat()

        firing_days = self.firing_days

        notifications = self.notifications

        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currency": currency,
                "startDate": start_date,
                "endDate": end_date,
                "firingDays": firing_days,
                "notifications": notifications,
                "days": days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_preview_day_response import CostAlertPreviewDayResponse

        d = dict(src_dict)
        currency = d.pop("currency")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        firing_days = d.pop("firingDays")

        notifications = d.pop("notifications")

        days = []
        _days = d.pop("days")
        for days_item_data in _days:
            days_item = CostAlertPreviewDayResponse.from_dict(days_item_data)

            days.append(days_item)

        cost_alert_preview_response = cls(
            currency=currency,
            start_date=start_date,
            end_date=end_date,
            firing_days=firing_days,
            notifications=notifications,
            days=days,
        )

        return cost_alert_preview_response
