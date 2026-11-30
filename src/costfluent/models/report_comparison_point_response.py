from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportComparisonPointResponse")


@_attrs_define
class ReportComparisonPointResponse:
    """
    Attributes:
        date (datetime.date):
        previous_date (datetime.date):
        cost (str):
        hour (datetime.datetime | None | Unset):
        previous_hour (datetime.datetime | None | Unset):
    """

    date: datetime.date
    previous_date: datetime.date
    cost: str
    hour: datetime.datetime | None | Unset = UNSET
    previous_hour: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        previous_date = self.previous_date.isoformat()

        cost = self.cost

        hour: None | str | Unset
        if isinstance(self.hour, Unset):
            hour = UNSET
        elif isinstance(self.hour, datetime.datetime):
            hour = self.hour.isoformat()
        else:
            hour = self.hour

        previous_hour: None | str | Unset
        if isinstance(self.previous_hour, Unset):
            previous_hour = UNSET
        elif isinstance(self.previous_hour, datetime.datetime):
            previous_hour = self.previous_hour.isoformat()
        else:
            previous_hour = self.previous_hour

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "previousDate": previous_date,
                "cost": cost,
            }
        )
        if hour is not UNSET:
            field_dict["hour"] = hour
        if previous_hour is not UNSET:
            field_dict["previousHour"] = previous_hour

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        previous_date = datetime.date.fromisoformat(d.pop("previousDate"))

        cost = d.pop("cost")

        def _parse_hour(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                hour_type_0 = datetime.datetime.fromisoformat(data)

                return hour_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        hour = _parse_hour(d.pop("hour", UNSET))

        def _parse_previous_hour(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_hour_type_0 = datetime.datetime.fromisoformat(data)

                return previous_hour_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        previous_hour = _parse_previous_hour(d.pop("previousHour", UNSET))

        report_comparison_point_response = cls(
            date=date,
            previous_date=previous_date,
            cost=cost,
            hour=hour,
            previous_hour=previous_hour,
        )

        return report_comparison_point_response
