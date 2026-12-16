from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_formula_group_response import ReportFormulaGroupResponse
    from ..models.report_formula_line_response import ReportFormulaLineResponse
    from ..models.report_formula_point_response import ReportFormulaPointResponse


T = TypeVar("T", bound="ReportFormulaResultResponse")


@_attrs_define
class ReportFormulaResultResponse:
    """
    Attributes:
        text (str):
        series (list[ReportFormulaPointResponse]):
        lines (list[ReportFormulaLineResponse]):
        groups (list[ReportFormulaGroupResponse]):
        unit (None | str | Unset):
        total (None | str | Unset):
        problem (None | str | Unset):
    """

    text: str
    series: list[ReportFormulaPointResponse]
    lines: list[ReportFormulaLineResponse]
    groups: list[ReportFormulaGroupResponse]
    unit: None | str | Unset = UNSET
    total: None | str | Unset = UNSET
    problem: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)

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

        problem: None | str | Unset
        if isinstance(self.problem, Unset):
            problem = UNSET
        else:
            problem = self.problem

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "text": text,
                "series": series,
                "lines": lines,
                "groups": groups,
            }
        )
        if unit is not UNSET:
            field_dict["unit"] = unit
        if total is not UNSET:
            field_dict["total"] = total
        if problem is not UNSET:
            field_dict["problem"] = problem

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_formula_group_response import ReportFormulaGroupResponse
        from ..models.report_formula_line_response import ReportFormulaLineResponse
        from ..models.report_formula_point_response import ReportFormulaPointResponse

        d = dict(src_dict)
        text = d.pop("text")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportFormulaPointResponse.from_dict(series_item_data)

            series.append(series_item)

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = ReportFormulaLineResponse.from_dict(lines_item_data)

            lines.append(lines_item)

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = ReportFormulaGroupResponse.from_dict(groups_item_data)

            groups.append(groups_item)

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

        def _parse_problem(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        problem = _parse_problem(d.pop("problem", UNSET))

        report_formula_result_response = cls(
            text=text,
            series=series,
            lines=lines,
            groups=groups,
            unit=unit,
            total=total,
            problem=problem,
        )

        return report_formula_result_response
