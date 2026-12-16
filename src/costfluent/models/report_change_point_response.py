from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportChangePointResponse")


@_attrs_define
class ReportChangePointResponse:
    """
    Attributes:
        date (datetime.date):
        before (str):
        after (str):
        hour (datetime.datetime | None | Unset):
        change_percent (None | str | Unset):
    """

    date: datetime.date
    before: str
    after: str
    hour: datetime.datetime | None | Unset = UNSET
    change_percent: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        before = self.before

        after = self.after

        hour: None | str | Unset
        if isinstance(self.hour, Unset):
            hour = UNSET
        elif isinstance(self.hour, datetime.datetime):
            hour = self.hour.isoformat()
        else:
            hour = self.hour

        change_percent: None | str | Unset
        if isinstance(self.change_percent, Unset):
            change_percent = UNSET
        else:
            change_percent = self.change_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "before": before,
                "after": after,
            }
        )
        if hour is not UNSET:
            field_dict["hour"] = hour
        if change_percent is not UNSET:
            field_dict["changePercent"] = change_percent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        before = d.pop("before")

        after = d.pop("after")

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

        def _parse_change_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        change_percent = _parse_change_percent(d.pop("changePercent", UNSET))

        report_change_point_response = cls(
            date=date,
            before=before,
            after=after,
            hour=hour,
            change_percent=change_percent,
        )

        return report_change_point_response
