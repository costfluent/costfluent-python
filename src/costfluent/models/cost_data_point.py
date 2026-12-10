from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_data_point_dimensions import CostDataPointDimensions


T = TypeVar("T", bound="CostDataPoint")


@_attrs_define
class CostDataPoint:
    """
    Attributes:
        date (datetime.date):
        cost (str):
        list_cost (str):
        amortized_cost (str):
        currency (str):
        dimensions (CostDataPointDimensions):
        hour (datetime.datetime | None | Unset):
        estimated_cost (None | str | Unset):
        quantity (float | None | Unset):
        unit (None | str | Unset):
    """

    date: datetime.date
    cost: str
    list_cost: str
    amortized_cost: str
    currency: str
    dimensions: CostDataPointDimensions
    hour: datetime.datetime | None | Unset = UNSET
    estimated_cost: None | str | Unset = UNSET
    quantity: float | None | Unset = UNSET
    unit: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        cost = self.cost

        list_cost = self.list_cost

        amortized_cost = self.amortized_cost

        currency = self.currency

        dimensions = self.dimensions.to_dict()

        hour: None | str | Unset
        if isinstance(self.hour, Unset):
            hour = UNSET
        elif isinstance(self.hour, datetime.datetime):
            hour = self.hour.isoformat()
        else:
            hour = self.hour

        estimated_cost: None | str | Unset
        if isinstance(self.estimated_cost, Unset):
            estimated_cost = UNSET
        else:
            estimated_cost = self.estimated_cost

        quantity: float | None | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "cost": cost,
                "listCost": list_cost,
                "amortizedCost": amortized_cost,
                "currency": currency,
                "dimensions": dimensions,
            }
        )
        if hour is not UNSET:
            field_dict["hour"] = hour
        if estimated_cost is not UNSET:
            field_dict["estimatedCost"] = estimated_cost
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_data_point_dimensions import CostDataPointDimensions

        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        cost = d.pop("cost")

        list_cost = d.pop("listCost")

        amortized_cost = d.pop("amortizedCost")

        currency = d.pop("currency")

        dimensions = CostDataPointDimensions.from_dict(d.pop("dimensions"))

        def _parse_hour(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                hour_type_0 = datetime.datetime.fromisoformat(data)

                return hour_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        hour = _parse_hour(d.pop("hour", UNSET))

        def _parse_estimated_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimated_cost = _parse_estimated_cost(d.pop("estimatedCost", UNSET))

        def _parse_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        cost_data_point = cls(
            date=date,
            cost=cost,
            list_cost=list_cost,
            amortized_cost=amortized_cost,
            currency=currency,
            dimensions=dimensions,
            hour=hour,
            estimated_cost=estimated_cost,
            quantity=quantity,
            unit=unit,
        )

        return cost_data_point
