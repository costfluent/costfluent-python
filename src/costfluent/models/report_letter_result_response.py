from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_formula_point_response import ReportFormulaPointResponse


T = TypeVar("T", bound="ReportLetterResultResponse")


@_attrs_define
class ReportLetterResultResponse:
    """
    Attributes:
        letter (str):
        kind (str):
        shift (int):
        series (list[ReportFormulaPointResponse]):
        unit (None | str | Unset):
        total (None | str | Unset):
    """

    letter: str
    kind: str
    shift: int
    series: list[ReportFormulaPointResponse]
    unit: None | str | Unset = UNSET
    total: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        letter = self.letter

        kind = self.kind

        shift = self.shift

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        total: None | str | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "letter": letter,
                "kind": kind,
                "shift": shift,
                "series": series,
            }
        )
        if unit is not UNSET:
            field_dict["unit"] = unit
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_formula_point_response import ReportFormulaPointResponse

        d = dict(src_dict)
        letter = d.pop("letter")

        kind = d.pop("kind")

        shift = d.pop("shift")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportFormulaPointResponse.from_dict(series_item_data)

            series.append(series_item)

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        def _parse_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total = _parse_total(d.pop("total", UNSET))

        report_letter_result_response = cls(
            letter=letter,
            kind=kind,
            shift=shift,
            series=series,
            unit=unit,
            total=total,
        )

        return report_letter_result_response
