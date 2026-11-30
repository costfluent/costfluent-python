from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostAlertPreviewDayResponse")


@_attrs_define
class CostAlertPreviewDayResponse:
    """
    Attributes:
        date (datetime.date):
        notifies (bool):
        suppressed (bool):
        actual (None | str | Unset):
        comparison (None | str | Unset):
        breached (bool | None | Unset):
    """

    date: datetime.date
    notifies: bool
    suppressed: bool
    actual: None | str | Unset = UNSET
    comparison: None | str | Unset = UNSET
    breached: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        notifies = self.notifies

        suppressed = self.suppressed

        actual: None | str | Unset
        if isinstance(self.actual, Unset):
            actual = UNSET
        else:
            actual = self.actual

        comparison: None | str | Unset
        if isinstance(self.comparison, Unset):
            comparison = UNSET
        else:
            comparison = self.comparison

        breached: bool | None | Unset
        if isinstance(self.breached, Unset):
            breached = UNSET
        else:
            breached = self.breached

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "notifies": notifies,
                "suppressed": suppressed,
            }
        )
        if actual is not UNSET:
            field_dict["actual"] = actual
        if comparison is not UNSET:
            field_dict["comparison"] = comparison
        if breached is not UNSET:
            field_dict["breached"] = breached

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        notifies = d.pop("notifies")

        suppressed = d.pop("suppressed")

        def _parse_actual(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        actual = _parse_actual(d.pop("actual", UNSET))

        def _parse_comparison(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comparison = _parse_comparison(d.pop("comparison", UNSET))

        def _parse_breached(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        breached = _parse_breached(d.pop("breached", UNSET))

        cost_alert_preview_day_response = cls(
            date=date,
            notifies=notifies,
            suppressed=suppressed,
            actual=actual,
            comparison=comparison,
            breached=breached,
        )

        return cost_alert_preview_day_response
