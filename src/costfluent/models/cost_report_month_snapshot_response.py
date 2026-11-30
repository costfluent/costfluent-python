from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.month_snapshot_moved_by_response import MonthSnapshotMovedByResponse
    from ..models.month_snapshot_row_response import MonthSnapshotRowResponse
    from ..models.month_snapshot_still_reread_response import (
        MonthSnapshotStillRereadResponse,
    )


T = TypeVar("T", bound="CostReportMonthSnapshotResponse")


@_attrs_define
class CostReportMonthSnapshotResponse:
    """
    Attributes:
        month (str):
        recorded_at (datetime.datetime):
        conversion_notes (list[str]):
        rows (list[MonthSnapshotRowResponse]):
        still_reread (list[MonthSnapshotStillRereadResponse]):
        moved_by (MonthSnapshotMovedByResponse):
        total (None | str | Unset):
        currency (None | str | Unset):
    """

    month: str
    recorded_at: datetime.datetime
    conversion_notes: list[str]
    rows: list[MonthSnapshotRowResponse]
    still_reread: list[MonthSnapshotStillRereadResponse]
    moved_by: MonthSnapshotMovedByResponse
    total: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        recorded_at = self.recorded_at.isoformat()

        conversion_notes = self.conversion_notes

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        still_reread = []
        for still_reread_item_data in self.still_reread:
            still_reread_item = still_reread_item_data.to_dict()
            still_reread.append(still_reread_item)

        moved_by = self.moved_by.to_dict()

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
                "conversionNotes": conversion_notes,
                "rows": rows,
                "stillReread": still_reread,
                "movedBy": moved_by,
            }
        )
        if total is not UNSET:
            field_dict["total"] = total
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.month_snapshot_moved_by_response import (
            MonthSnapshotMovedByResponse,
        )
        from ..models.month_snapshot_row_response import MonthSnapshotRowResponse
        from ..models.month_snapshot_still_reread_response import (
            MonthSnapshotStillRereadResponse,
        )

        d = dict(src_dict)
        month = d.pop("month")

        recorded_at = datetime.datetime.fromisoformat(d.pop("recordedAt"))

        conversion_notes = cast(list[str], d.pop("conversionNotes"))

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = MonthSnapshotRowResponse.from_dict(rows_item_data)

            rows.append(rows_item)

        still_reread = []
        _still_reread = d.pop("stillReread")
        for still_reread_item_data in _still_reread:
            still_reread_item = MonthSnapshotStillRereadResponse.from_dict(
                still_reread_item_data
            )

            still_reread.append(still_reread_item)

        moved_by = MonthSnapshotMovedByResponse.from_dict(d.pop("movedBy"))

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

        cost_report_month_snapshot_response = cls(
            month=month,
            recorded_at=recorded_at,
            conversion_notes=conversion_notes,
            rows=rows,
            still_reread=still_reread,
            moved_by=moved_by,
            total=total,
            currency=currency,
        )

        return cost_report_month_snapshot_response
