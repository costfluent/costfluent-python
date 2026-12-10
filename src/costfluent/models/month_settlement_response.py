from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="MonthSettlementResponse")


@_attrs_define
class MonthSettlementResponse:
    """
    Attributes:
        currency (str):
        estimated (str):
        billed (str):
        difference (str):
    """

    currency: str
    estimated: str
    billed: str
    difference: str

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        estimated = self.estimated

        billed = self.billed

        difference = self.difference

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currency": currency,
                "estimated": estimated,
                "billed": billed,
                "difference": difference,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        currency = d.pop("currency")

        estimated = d.pop("estimated")

        billed = d.pop("billed")

        difference = d.pop("difference")

        month_settlement_response = cls(
            currency=currency,
            estimated=estimated,
            billed=billed,
            difference=difference,
        )

        return month_settlement_response
