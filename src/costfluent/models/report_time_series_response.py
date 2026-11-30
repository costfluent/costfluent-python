from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_group_response import ReportGroupResponse


T = TypeVar("T", bound="ReportTimeSeriesResponse")


@_attrs_define
class ReportTimeSeriesResponse:
    """
    Attributes:
        date (datetime.date):
        groups (list[ReportGroupResponse]):
        hour (datetime.datetime | None | Unset):
    """

    date: datetime.date
    groups: list[ReportGroupResponse]
    hour: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)

        hour: None | str | Unset
        if isinstance(self.hour, Unset):
            hour = UNSET
        elif isinstance(self.hour, datetime.datetime):
            hour = self.hour.isoformat()
        else:
            hour = self.hour

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "groups": groups,
            }
        )
        if hour is not UNSET:
            field_dict["hour"] = hour

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_group_response import ReportGroupResponse

        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = ReportGroupResponse.from_dict(groups_item_data)

            groups.append(groups_item)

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

        report_time_series_response = cls(
            date=date,
            groups=groups,
            hour=hour,
        )

        return report_time_series_response
