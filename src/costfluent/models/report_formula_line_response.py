from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_formula_point_response import ReportFormulaPointResponse


T = TypeVar("T", bound="ReportFormulaLineResponse")


@_attrs_define
class ReportFormulaLineResponse:
    """
    Attributes:
        keys (list[str]):
        is_other (bool):
        series (list[ReportFormulaPointResponse]):
        currency (None | str | Unset):
        unit (None | str | Unset):
    """

    keys: list[str]
    is_other: bool
    series: list[ReportFormulaPointResponse]
    currency: None | str | Unset = UNSET
    unit: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        keys = self.keys

        is_other = self.is_other

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "keys": keys,
                "isOther": is_other,
                "series": series,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_formula_point_response import ReportFormulaPointResponse

        d = dict(src_dict)
        keys = cast(list[str], d.pop("keys"))

        is_other = d.pop("isOther")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportFormulaPointResponse.from_dict(series_item_data)

            series.append(series_item)

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        report_formula_line_response = cls(
            keys=keys,
            is_other=is_other,
            series=series,
            currency=currency,
            unit=unit,
        )

        return report_formula_line_response
