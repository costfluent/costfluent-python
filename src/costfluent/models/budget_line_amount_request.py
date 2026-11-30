from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BudgetLineAmountRequest")


@_attrs_define
class BudgetLineAmountRequest:
    """
    Attributes:
        period_start (datetime.date | Unset):
        amount (str | Unset):
    """

    period_start: datetime.date | Unset = UNSET
    amount: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        amount = self.amount

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _period_start = d.pop("periodStart", UNSET)
        period_start: datetime.date | Unset
        if isinstance(_period_start, Unset):
            period_start = UNSET
        else:
            period_start = datetime.date.fromisoformat(_period_start)

        amount = d.pop("amount", UNSET)

        budget_line_amount_request = cls(
            period_start=period_start,
            amount=amount,
        )

        return budget_line_amount_request
