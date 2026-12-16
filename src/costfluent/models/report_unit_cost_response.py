from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_unit_cost_point_response import ReportUnitCostPointResponse


T = TypeVar("T", bound="ReportUnitCostResponse")


@_attrs_define
class ReportUnitCostResponse:
    """
    Attributes:
        metric_id (str):
        name (str):
        unit (str):
        calculation (str):
        scale (int):
        series (list[ReportUnitCostPointResponse]):
        currency (None | str | Unset):
        average (None | str | Unset):
        metric_change_percent (float | None | Unset):
        target_min (None | str | Unset):
        target_max (None | str | Unset):
        target_state (None | str | Unset):
    """

    metric_id: str
    name: str
    unit: str
    calculation: str
    scale: int
    series: list[ReportUnitCostPointResponse]
    currency: None | str | Unset = UNSET
    average: None | str | Unset = UNSET
    metric_change_percent: float | None | Unset = UNSET
    target_min: None | str | Unset = UNSET
    target_max: None | str | Unset = UNSET
    target_state: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        metric_id = self.metric_id

        name = self.name

        unit = self.unit

        calculation = self.calculation

        scale = self.scale

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        average: None | str | Unset
        if isinstance(self.average, Unset):
            average = UNSET
        else:
            average = self.average

        metric_change_percent: float | None | Unset
        if isinstance(self.metric_change_percent, Unset):
            metric_change_percent = UNSET
        else:
            metric_change_percent = self.metric_change_percent

        target_min: None | str | Unset
        if isinstance(self.target_min, Unset):
            target_min = UNSET
        else:
            target_min = self.target_min

        target_max: None | str | Unset
        if isinstance(self.target_max, Unset):
            target_max = UNSET
        else:
            target_max = self.target_max

        target_state: None | str | Unset
        if isinstance(self.target_state, Unset):
            target_state = UNSET
        else:
            target_state = self.target_state

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "metricId": metric_id,
                "name": name,
                "unit": unit,
                "calculation": calculation,
                "scale": scale,
                "series": series,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if average is not UNSET:
            field_dict["average"] = average
        if metric_change_percent is not UNSET:
            field_dict["metricChangePercent"] = metric_change_percent
        if target_min is not UNSET:
            field_dict["targetMin"] = target_min
        if target_max is not UNSET:
            field_dict["targetMax"] = target_max
        if target_state is not UNSET:
            field_dict["targetState"] = target_state

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_unit_cost_point_response import ReportUnitCostPointResponse

        d = dict(src_dict)
        metric_id = d.pop("metricId")

        name = d.pop("name")

        unit = d.pop("unit")

        calculation = d.pop("calculation")

        scale = d.pop("scale")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportUnitCostPointResponse.from_dict(series_item_data)

            series.append(series_item)

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_average(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        average = _parse_average(d.pop("average", UNSET))

        def _parse_metric_change_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        metric_change_percent = _parse_metric_change_percent(
            d.pop("metricChangePercent", UNSET)
        )

        def _parse_target_min(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_min = _parse_target_min(d.pop("targetMin", UNSET))

        def _parse_target_max(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_max = _parse_target_max(d.pop("targetMax", UNSET))

        def _parse_target_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_state = _parse_target_state(d.pop("targetState", UNSET))

        report_unit_cost_response = cls(
            metric_id=metric_id,
            name=name,
            unit=unit,
            calculation=calculation,
            scale=scale,
            series=series,
            currency=currency,
            average=average,
            metric_change_percent=metric_change_percent,
            target_min=target_min,
            target_max=target_max,
            target_state=target_state,
        )

        return report_unit_cost_response
