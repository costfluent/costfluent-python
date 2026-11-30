from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.cost_change_currency import CostChangeCurrency


T = TypeVar("T", bound="CostChangeResponse")


@_attrs_define
class CostChangeResponse:
    """
    Attributes:
        workspace_id (str):
        dimension (str):
        month (str):
        current_start (datetime.date):
        current_end_exclusive (datetime.date):
        previous_start (datetime.date):
        previous_end_exclusive (datetime.date):
        cost_basis (str):
        currencies (list[CostChangeCurrency]):
    """

    workspace_id: str
    dimension: str
    month: str
    current_start: datetime.date
    current_end_exclusive: datetime.date
    previous_start: datetime.date
    previous_end_exclusive: datetime.date
    cost_basis: str
    currencies: list[CostChangeCurrency]

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        dimension = self.dimension

        month = self.month

        current_start = self.current_start.isoformat()

        current_end_exclusive = self.current_end_exclusive.isoformat()

        previous_start = self.previous_start.isoformat()

        previous_end_exclusive = self.previous_end_exclusive.isoformat()

        cost_basis = self.cost_basis

        currencies = []
        for currencies_item_data in self.currencies:
            currencies_item = currencies_item_data.to_dict()
            currencies.append(currencies_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "dimension": dimension,
                "month": month,
                "currentStart": current_start,
                "currentEndExclusive": current_end_exclusive,
                "previousStart": previous_start,
                "previousEndExclusive": previous_end_exclusive,
                "costBasis": cost_basis,
                "currencies": currencies,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_change_currency import CostChangeCurrency

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        dimension = d.pop("dimension")

        month = d.pop("month")

        current_start = datetime.date.fromisoformat(d.pop("currentStart"))

        current_end_exclusive = datetime.date.fromisoformat(
            d.pop("currentEndExclusive")
        )

        previous_start = datetime.date.fromisoformat(d.pop("previousStart"))

        previous_end_exclusive = datetime.date.fromisoformat(
            d.pop("previousEndExclusive")
        )

        cost_basis = d.pop("costBasis")

        currencies = []
        _currencies = d.pop("currencies")
        for currencies_item_data in _currencies:
            currencies_item = CostChangeCurrency.from_dict(currencies_item_data)

            currencies.append(currencies_item)

        cost_change_response = cls(
            workspace_id=workspace_id,
            dimension=dimension,
            month=month,
            current_start=current_start,
            current_end_exclusive=current_end_exclusive,
            previous_start=previous_start,
            previous_end_exclusive=previous_end_exclusive,
            cost_basis=cost_basis,
            currencies=currencies,
        )

        return cost_change_response
