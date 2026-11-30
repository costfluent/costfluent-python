from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="BudgetLineAmountResponse")


@_attrs_define
class BudgetLineAmountResponse:
    """
    Attributes:
        period_start (datetime.date):
        amount (str):
    """

    period_start: datetime.date
    amount: str

    def to_dict(self) -> dict[str, Any]:
        period_start = self.period_start.isoformat()

        amount = self.amount

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "periodStart": period_start,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        period_start = datetime.date.fromisoformat(d.pop("periodStart"))

        amount = d.pop("amount")

        budget_line_amount_response = cls(
            period_start=period_start,
            amount=amount,
        )

        return budget_line_amount_response
