from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_alert_preview_day_response import CostAlertPreviewDayResponse
    from ..models.cost_alert_preview_group_response import CostAlertPreviewGroupResponse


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
        groups_left_out (bool):
        groups (list[CostAlertPreviewGroupResponse] | None | Unset):
    """

    currency: str
    start_date: datetime.date
    end_date: datetime.date
    firing_days: int
    notifications: int
    days: list[CostAlertPreviewDayResponse]
    groups_left_out: bool
    groups: list[CostAlertPreviewGroupResponse] | None | Unset = UNSET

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

        groups_left_out = self.groups_left_out

        groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.groups, Unset):
            groups = UNSET
        elif isinstance(self.groups, list):
            groups = []
            for groups_type_0_item_data in self.groups:
                groups_type_0_item = groups_type_0_item_data.to_dict()
                groups.append(groups_type_0_item)

        else:
            groups = self.groups

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currency": currency,
                "startDate": start_date,
                "endDate": end_date,
                "firingDays": firing_days,
                "notifications": notifications,
                "days": days,
                "groupsLeftOut": groups_left_out,
            }
        )
        if groups is not UNSET:
            field_dict["groups"] = groups

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_preview_day_response import CostAlertPreviewDayResponse
        from ..models.cost_alert_preview_group_response import (
            CostAlertPreviewGroupResponse,
        )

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

        groups_left_out = d.pop("groupsLeftOut")

        def _parse_groups(
            data: object,
        ) -> list[CostAlertPreviewGroupResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                groups_type_0 = []
                _groups_type_0 = data
                for groups_type_0_item_data in _groups_type_0:
                    groups_type_0_item = CostAlertPreviewGroupResponse.from_dict(
                        groups_type_0_item_data
                    )

                    groups_type_0.append(groups_type_0_item)

                return groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CostAlertPreviewGroupResponse] | None | Unset, data)

        groups = _parse_groups(d.pop("groups", UNSET))

        cost_alert_preview_response = cls(
            currency=currency,
            start_date=start_date,
            end_date=end_date,
            firing_days=firing_days,
            notifications=notifications,
            days=days,
            groups_left_out=groups_left_out,
            groups=groups,
        )

        return cost_alert_preview_response
