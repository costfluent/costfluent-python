from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_grid_period_response import BudgetGridPeriodResponse
    from ..models.budget_grid_row_response import BudgetGridRowResponse


T = TypeVar("T", bound="BudgetGridResponse")


@_attrs_define
class BudgetGridResponse:
    """
    Attributes:
        budget_id (str):
        name (str):
        currency (str):
        periods (list[BudgetGridPeriodResponse]):
        rows (list[BudgetGridRowResponse]):
        version_id (None | str | Unset):
    """

    budget_id: str
    name: str
    currency: str
    periods: list[BudgetGridPeriodResponse]
    rows: list[BudgetGridRowResponse]
    version_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        budget_id = self.budget_id

        name = self.name

        currency = self.currency

        periods = []
        for periods_item_data in self.periods:
            periods_item = periods_item_data.to_dict()
            periods.append(periods_item)

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        else:
            version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "budgetId": budget_id,
                "name": name,
                "currency": currency,
                "periods": periods,
                "rows": rows,
            }
        )
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_grid_period_response import BudgetGridPeriodResponse
        from ..models.budget_grid_row_response import BudgetGridRowResponse

        d = dict(src_dict)
        budget_id = d.pop("budgetId")

        name = d.pop("name")

        currency = d.pop("currency")

        periods = []
        _periods = d.pop("periods")
        for periods_item_data in _periods:
            periods_item = BudgetGridPeriodResponse.from_dict(periods_item_data)

            periods.append(periods_item)

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = BudgetGridRowResponse.from_dict(rows_item_data)

            rows.append(rows_item)

        def _parse_version_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_id = _parse_version_id(d.pop("versionId", UNSET))

        budget_grid_response = cls(
            budget_id=budget_id,
            name=name,
            currency=currency,
            periods=periods,
            rows=rows,
            version_id=version_id,
        )

        return budget_grid_response
