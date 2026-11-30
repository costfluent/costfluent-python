from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostReportMonthSnapshotSummaryResponse")


@_attrs_define
class CostReportMonthSnapshotSummaryResponse:
    """
    Attributes:
        month (str):
        recorded_at (datetime.datetime):
        total (None | str | Unset):
        currency (None | str | Unset):
    """

    month: str
    recorded_at: datetime.datetime
    total: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        recorded_at = self.recorded_at.isoformat()

        total: None | str | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "month": month,
                "recordedAt": recorded_at,
            }
        )
        if total is not UNSET:
            field_dict["total"] = total
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        month = d.pop("month")

        recorded_at = datetime.datetime.fromisoformat(d.pop("recordedAt"))

        def _parse_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total = _parse_total(d.pop("total", UNSET))

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        cost_report_month_snapshot_summary_response = cls(
            month=month,
            recorded_at=recorded_at,
            total=total,
            currency=currency,
        )

        return cost_report_month_snapshot_summary_response
