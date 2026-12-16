from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_report_series_response import CostReportSeriesResponse
    from ..models.report_grouping_response import ReportGroupingResponse
    from ..models.unit_cost_label_condition_response import (
        UnitCostLabelConditionResponse,
    )


T = TypeVar("T", bound="CostReportSettingsResponse")


@_attrs_define
class CostReportSettingsResponse:
    """
    Attributes:
        include_credits (bool):
        include_refunds (bool):
        include_tax (bool):
        amortize (bool):
        amount (str):
        show_forecast (bool):
        compare_to_last_period (bool):
        measure (str):
        unit_cost_label_filter (list[UnitCostLabelConditionResponse]):
        unit_cost_calculation (str):
        unit_cost_scale (int):
        comparison_mode (str):
        include_estimates (bool):
        show_change_points (bool):
        change_points_ignore_weekends (bool):
        series (list[CostReportSeriesResponse]):
        forecast_by_group (bool):
        comparison_start_date (datetime.date | None | Unset):
        comparison_end_date (datetime.date | None | Unset):
        count_of (None | ReportGroupingResponse | Unset):
        unit_cost_metric_id (None | str | Unset):
        formula (None | str | Unset):
        unit_cost_target_min (None | str | Unset):
        unit_cost_target_max (None | str | Unset):
    """

    include_credits: bool
    include_refunds: bool
    include_tax: bool
    amortize: bool
    amount: str
    show_forecast: bool
    compare_to_last_period: bool
    measure: str
    unit_cost_label_filter: list[UnitCostLabelConditionResponse]
    unit_cost_calculation: str
    unit_cost_scale: int
    comparison_mode: str
    include_estimates: bool
    show_change_points: bool
    change_points_ignore_weekends: bool
    series: list[CostReportSeriesResponse]
    forecast_by_group: bool
    comparison_start_date: datetime.date | None | Unset = UNSET
    comparison_end_date: datetime.date | None | Unset = UNSET
    count_of: None | ReportGroupingResponse | Unset = UNSET
    unit_cost_metric_id: None | str | Unset = UNSET
    formula: None | str | Unset = UNSET
    unit_cost_target_min: None | str | Unset = UNSET
    unit_cost_target_max: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_grouping_response import ReportGroupingResponse

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        amortize = self.amortize

        amount = self.amount

        show_forecast = self.show_forecast

        compare_to_last_period = self.compare_to_last_period

        measure = self.measure

        unit_cost_label_filter = []
        for unit_cost_label_filter_item_data in self.unit_cost_label_filter:
            unit_cost_label_filter_item = unit_cost_label_filter_item_data.to_dict()
            unit_cost_label_filter.append(unit_cost_label_filter_item)

        unit_cost_calculation = self.unit_cost_calculation

        unit_cost_scale = self.unit_cost_scale

        comparison_mode = self.comparison_mode

        include_estimates = self.include_estimates

        show_change_points = self.show_change_points

        change_points_ignore_weekends = self.change_points_ignore_weekends

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        forecast_by_group = self.forecast_by_group

        comparison_start_date: None | str | Unset
        if isinstance(self.comparison_start_date, Unset):
            comparison_start_date = UNSET
        elif isinstance(self.comparison_start_date, datetime.date):
            comparison_start_date = self.comparison_start_date.isoformat()
        else:
            comparison_start_date = self.comparison_start_date

        comparison_end_date: None | str | Unset
        if isinstance(self.comparison_end_date, Unset):
            comparison_end_date = UNSET
        elif isinstance(self.comparison_end_date, datetime.date):
            comparison_end_date = self.comparison_end_date.isoformat()
        else:
            comparison_end_date = self.comparison_end_date

        count_of: dict[str, Any] | None | Unset
        if isinstance(self.count_of, Unset):
            count_of = UNSET
        elif isinstance(self.count_of, ReportGroupingResponse):
            count_of = self.count_of.to_dict()
        else:
            count_of = self.count_of

        unit_cost_metric_id: None | str | Unset
        if isinstance(self.unit_cost_metric_id, Unset):
            unit_cost_metric_id = UNSET
        else:
            unit_cost_metric_id = self.unit_cost_metric_id

        formula: None | str | Unset
        if isinstance(self.formula, Unset):
            formula = UNSET
        else:
            formula = self.formula

        unit_cost_target_min: None | str | Unset
        if isinstance(self.unit_cost_target_min, Unset):
            unit_cost_target_min = UNSET
        else:
            unit_cost_target_min = self.unit_cost_target_min

        unit_cost_target_max: None | str | Unset
        if isinstance(self.unit_cost_target_max, Unset):
            unit_cost_target_max = UNSET
        else:
            unit_cost_target_max = self.unit_cost_target_max

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "amortize": amortize,
                "amount": amount,
                "showForecast": show_forecast,
                "compareToLastPeriod": compare_to_last_period,
                "measure": measure,
                "unitCostLabelFilter": unit_cost_label_filter,
                "unitCostCalculation": unit_cost_calculation,
                "unitCostScale": unit_cost_scale,
                "comparisonMode": comparison_mode,
                "includeEstimates": include_estimates,
                "showChangePoints": show_change_points,
                "changePointsIgnoreWeekends": change_points_ignore_weekends,
                "series": series,
                "forecastByGroup": forecast_by_group,
            }
        )
        if comparison_start_date is not UNSET:
            field_dict["comparisonStartDate"] = comparison_start_date
        if comparison_end_date is not UNSET:
            field_dict["comparisonEndDate"] = comparison_end_date
        if count_of is not UNSET:
            field_dict["countOf"] = count_of
        if unit_cost_metric_id is not UNSET:
            field_dict["unitCostMetricId"] = unit_cost_metric_id
        if formula is not UNSET:
            field_dict["formula"] = formula
        if unit_cost_target_min is not UNSET:
            field_dict["unitCostTargetMin"] = unit_cost_target_min
        if unit_cost_target_max is not UNSET:
            field_dict["unitCostTargetMax"] = unit_cost_target_max

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_series_response import CostReportSeriesResponse
        from ..models.report_grouping_response import ReportGroupingResponse
        from ..models.unit_cost_label_condition_response import (
            UnitCostLabelConditionResponse,
        )

        d = dict(src_dict)
        include_credits = d.pop("includeCredits")

        include_refunds = d.pop("includeRefunds")

        include_tax = d.pop("includeTax")

        amortize = d.pop("amortize")

        amount = d.pop("amount")

        show_forecast = d.pop("showForecast")

        compare_to_last_period = d.pop("compareToLastPeriod")

        measure = d.pop("measure")

        unit_cost_label_filter = []
        _unit_cost_label_filter = d.pop("unitCostLabelFilter")
        for unit_cost_label_filter_item_data in _unit_cost_label_filter:
            unit_cost_label_filter_item = UnitCostLabelConditionResponse.from_dict(
                unit_cost_label_filter_item_data
            )

            unit_cost_label_filter.append(unit_cost_label_filter_item)

        unit_cost_calculation = d.pop("unitCostCalculation")

        unit_cost_scale = d.pop("unitCostScale")

        comparison_mode = d.pop("comparisonMode")

        include_estimates = d.pop("includeEstimates")

        show_change_points = d.pop("showChangePoints")

        change_points_ignore_weekends = d.pop("changePointsIgnoreWeekends")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = CostReportSeriesResponse.from_dict(series_item_data)

            series.append(series_item)

        forecast_by_group = d.pop("forecastByGroup")

        def _parse_comparison_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                comparison_start_date_type_0 = datetime.date.fromisoformat(data)

                return comparison_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        comparison_start_date = _parse_comparison_start_date(
            d.pop("comparisonStartDate", UNSET)
        )

        def _parse_comparison_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                comparison_end_date_type_0 = datetime.date.fromisoformat(data)

                return comparison_end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        comparison_end_date = _parse_comparison_end_date(
            d.pop("comparisonEndDate", UNSET)
        )

        def _parse_count_of(data: object) -> None | ReportGroupingResponse | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                count_of_type_0 = ReportGroupingResponse.from_dict(data)

                return count_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGroupingResponse | Unset, data)

        count_of = _parse_count_of(d.pop("countOf", UNSET))

        def _parse_unit_cost_metric_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_cost_metric_id = _parse_unit_cost_metric_id(
            d.pop("unitCostMetricId", UNSET)
        )

        def _parse_formula(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula = _parse_formula(d.pop("formula", UNSET))

        def _parse_unit_cost_target_min(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_cost_target_min = _parse_unit_cost_target_min(
            d.pop("unitCostTargetMin", UNSET)
        )

        def _parse_unit_cost_target_max(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_cost_target_max = _parse_unit_cost_target_max(
            d.pop("unitCostTargetMax", UNSET)
        )

        cost_report_settings_response = cls(
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            amortize=amortize,
            amount=amount,
            show_forecast=show_forecast,
            compare_to_last_period=compare_to_last_period,
            measure=measure,
            unit_cost_label_filter=unit_cost_label_filter,
            unit_cost_calculation=unit_cost_calculation,
            unit_cost_scale=unit_cost_scale,
            comparison_mode=comparison_mode,
            include_estimates=include_estimates,
            show_change_points=show_change_points,
            change_points_ignore_weekends=change_points_ignore_weekends,
            series=series,
            forecast_by_group=forecast_by_group,
            comparison_start_date=comparison_start_date,
            comparison_end_date=comparison_end_date,
            count_of=count_of,
            unit_cost_metric_id=unit_cost_metric_id,
            formula=formula,
            unit_cost_target_min=unit_cost_target_min,
            unit_cost_target_max=unit_cost_target_max,
        )

        return cost_report_settings_response
