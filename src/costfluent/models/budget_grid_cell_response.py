from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BudgetGridCellResponse")


@_attrs_define
class BudgetGridCellResponse:
    """
    Attributes:
        budget (str):
        actual (None | str | Unset):
        forecast (None | str | Unset):
        forecast_lower_bound (None | str | Unset):
        forecast_upper_bound (None | str | Unset):
        delta (None | str | Unset):
        spend_availability (None | str | Unset):
    """

    budget: str
    actual: None | str | Unset = UNSET
    forecast: None | str | Unset = UNSET
    forecast_lower_bound: None | str | Unset = UNSET
    forecast_upper_bound: None | str | Unset = UNSET
    delta: None | str | Unset = UNSET
    spend_availability: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        budget = self.budget

        actual: None | str | Unset
        if isinstance(self.actual, Unset):
            actual = UNSET
        else:
            actual = self.actual

        forecast: None | str | Unset
        if isinstance(self.forecast, Unset):
            forecast = UNSET
        else:
            forecast = self.forecast

        forecast_lower_bound: None | str | Unset
        if isinstance(self.forecast_lower_bound, Unset):
            forecast_lower_bound = UNSET
        else:
            forecast_lower_bound = self.forecast_lower_bound

        forecast_upper_bound: None | str | Unset
        if isinstance(self.forecast_upper_bound, Unset):
            forecast_upper_bound = UNSET
        else:
            forecast_upper_bound = self.forecast_upper_bound

        delta: None | str | Unset
        if isinstance(self.delta, Unset):
            delta = UNSET
        else:
            delta = self.delta

        spend_availability: None | str | Unset
        if isinstance(self.spend_availability, Unset):
            spend_availability = UNSET
        else:
            spend_availability = self.spend_availability

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "budget": budget,
            }
        )
        if actual is not UNSET:
            field_dict["actual"] = actual
        if forecast is not UNSET:
            field_dict["forecast"] = forecast
        if forecast_lower_bound is not UNSET:
            field_dict["forecastLowerBound"] = forecast_lower_bound
        if forecast_upper_bound is not UNSET:
            field_dict["forecastUpperBound"] = forecast_upper_bound
        if delta is not UNSET:
            field_dict["delta"] = delta
        if spend_availability is not UNSET:
            field_dict["spendAvailability"] = spend_availability

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        budget = d.pop("budget")

        def _parse_actual(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        actual = _parse_actual(d.pop("actual", UNSET))

        def _parse_forecast(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        forecast = _parse_forecast(d.pop("forecast", UNSET))

        def _parse_forecast_lower_bound(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        forecast_lower_bound = _parse_forecast_lower_bound(
            d.pop("forecastLowerBound", UNSET)
        )

        def _parse_forecast_upper_bound(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        forecast_upper_bound = _parse_forecast_upper_bound(
            d.pop("forecastUpperBound", UNSET)
        )

        def _parse_delta(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delta = _parse_delta(d.pop("delta", UNSET))

        def _parse_spend_availability(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        spend_availability = _parse_spend_availability(
            d.pop("spendAvailability", UNSET)
        )

        budget_grid_cell_response = cls(
            budget=budget,
            actual=actual,
            forecast=forecast,
            forecast_lower_bound=forecast_lower_bound,
            forecast_upper_bound=forecast_upper_bound,
            delta=delta,
            spend_availability=spend_availability,
        )

        return budget_grid_cell_response
