from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostReportSubscriptionPreviewFigures")


@_attrs_define
class CostReportSubscriptionPreviewFigures:
    """
    Attributes:
        period (None | str | Unset):
        total (None | str | Unset):
        change (None | str | Unset):
        data_through (None | str | Unset):
    """

    period: None | str | Unset = UNSET
    total: None | str | Unset = UNSET
    change: None | str | Unset = UNSET
    data_through: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        period: None | str | Unset
        if isinstance(self.period, Unset):
            period = UNSET
        else:
            period = self.period

        total: None | str | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        change: None | str | Unset
        if isinstance(self.change, Unset):
            change = UNSET
        else:
            change = self.change

        data_through: None | str | Unset
        if isinstance(self.data_through, Unset):
            data_through = UNSET
        else:
            data_through = self.data_through

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if period is not UNSET:
            field_dict["period"] = period
        if total is not UNSET:
            field_dict["total"] = total
        if change is not UNSET:
            field_dict["change"] = change
        if data_through is not UNSET:
            field_dict["dataThrough"] = data_through

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_period(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        period = _parse_period(d.pop("period", UNSET))

        def _parse_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total = _parse_total(d.pop("total", UNSET))

        def _parse_change(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        change = _parse_change(d.pop("change", UNSET))

        def _parse_data_through(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_through = _parse_data_through(d.pop("dataThrough", UNSET))

        cost_report_subscription_preview_figures = cls(
            period=period,
            total=total,
            change=change,
            data_through=data_through,
        )

        return cost_report_subscription_preview_figures
