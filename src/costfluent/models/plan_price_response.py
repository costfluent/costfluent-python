from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PlanPriceResponse")


@_attrs_define
class PlanPriceResponse:
    """
    Attributes:
        interval (str):
        currency (str):
        amount (str):
    """

    interval: str
    currency: str
    amount: str

    def to_dict(self) -> dict[str, Any]:
        interval = self.interval

        currency = self.currency

        amount = self.amount

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "interval": interval,
                "currency": currency,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        interval = d.pop("interval")

        currency = d.pop("currency")

        amount = d.pop("amount")

        plan_price_response = cls(
            interval=interval,
            currency=currency,
            amount=amount,
        )

        return plan_price_response
