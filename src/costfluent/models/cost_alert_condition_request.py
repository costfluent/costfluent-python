from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostAlertConditionRequest")


@_attrs_define
class CostAlertConditionRequest:
    """
    Attributes:
        compare (str):
        direction (str):
        by (str):
        measure (str):
        rolling_days (int | None | Unset):
        to_date (None | str | Unset):
        weekdays (list[str] | None | Unset):
        shift_days (int | None | Unset):
        compare_filter (None | str | Unset):
    """

    compare: str
    direction: str
    by: str
    measure: str
    rolling_days: int | None | Unset = UNSET
    to_date: None | str | Unset = UNSET
    weekdays: list[str] | None | Unset = UNSET
    shift_days: int | None | Unset = UNSET
    compare_filter: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        compare = self.compare

        direction = self.direction

        by = self.by

        measure = self.measure

        rolling_days: int | None | Unset
        if isinstance(self.rolling_days, Unset):
            rolling_days = UNSET
        else:
            rolling_days = self.rolling_days

        to_date: None | str | Unset
        if isinstance(self.to_date, Unset):
            to_date = UNSET
        else:
            to_date = self.to_date

        weekdays: list[str] | None | Unset
        if isinstance(self.weekdays, Unset):
            weekdays = UNSET
        elif isinstance(self.weekdays, list):
            weekdays = self.weekdays

        else:
            weekdays = self.weekdays

        shift_days: int | None | Unset
        if isinstance(self.shift_days, Unset):
            shift_days = UNSET
        else:
            shift_days = self.shift_days

        compare_filter: None | str | Unset
        if isinstance(self.compare_filter, Unset):
            compare_filter = UNSET
        else:
            compare_filter = self.compare_filter

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "compare": compare,
                "direction": direction,
                "by": by,
                "measure": measure,
            }
        )
        if rolling_days is not UNSET:
            field_dict["rollingDays"] = rolling_days
        if to_date is not UNSET:
            field_dict["toDate"] = to_date
        if weekdays is not UNSET:
            field_dict["weekdays"] = weekdays
        if shift_days is not UNSET:
            field_dict["shiftDays"] = shift_days
        if compare_filter is not UNSET:
            field_dict["compareFilter"] = compare_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        compare = d.pop("compare")

        direction = d.pop("direction")

        by = d.pop("by")

        measure = d.pop("measure")

        def _parse_rolling_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rolling_days = _parse_rolling_days(d.pop("rollingDays", UNSET))

        def _parse_to_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        to_date = _parse_to_date(d.pop("toDate", UNSET))

        def _parse_weekdays(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                weekdays_type_0 = cast(list[str], data)

                return weekdays_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        weekdays = _parse_weekdays(d.pop("weekdays", UNSET))

        def _parse_shift_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        shift_days = _parse_shift_days(d.pop("shiftDays", UNSET))

        def _parse_compare_filter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        compare_filter = _parse_compare_filter(d.pop("compareFilter", UNSET))

        cost_alert_condition_request = cls(
            compare=compare,
            direction=direction,
            by=by,
            measure=measure,
            rolling_days=rolling_days,
            to_date=to_date,
            weekdays=weekdays,
            shift_days=shift_days,
            compare_filter=compare_filter,
        )

        return cost_alert_condition_request
