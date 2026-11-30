from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_mover import CostMover
    from ..models.currency_amount import CurrencyAmount


T = TypeVar("T", bound="CostMoversResponse")


@_attrs_define
class CostMoversResponse:
    """
    Attributes:
        current_start (datetime.date):
        current_end (datetime.date):
        previous_start (datetime.date):
        previous_end (datetime.date):
        services (list[CostMover]):
        accounts (list[CostMover]):
        unconverted (list[CurrencyAmount]):
        currency (None | str | Unset):
        history_floor (datetime.date | None | Unset):
    """

    current_start: datetime.date
    current_end: datetime.date
    previous_start: datetime.date
    previous_end: datetime.date
    services: list[CostMover]
    accounts: list[CostMover]
    unconverted: list[CurrencyAmount]
    currency: None | str | Unset = UNSET
    history_floor: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        current_start = self.current_start.isoformat()

        current_end = self.current_end.isoformat()

        previous_start = self.previous_start.isoformat()

        previous_end = self.previous_end.isoformat()

        services = []
        for services_item_data in self.services:
            services_item = services_item_data.to_dict()
            services.append(services_item)

        accounts = []
        for accounts_item_data in self.accounts:
            accounts_item = accounts_item_data.to_dict()
            accounts.append(accounts_item)

        unconverted = []
        for unconverted_item_data in self.unconverted:
            unconverted_item = unconverted_item_data.to_dict()
            unconverted.append(unconverted_item)

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        history_floor: None | str | Unset
        if isinstance(self.history_floor, Unset):
            history_floor = UNSET
        elif isinstance(self.history_floor, datetime.date):
            history_floor = self.history_floor.isoformat()
        else:
            history_floor = self.history_floor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currentStart": current_start,
                "currentEnd": current_end,
                "previousStart": previous_start,
                "previousEnd": previous_end,
                "services": services,
                "accounts": accounts,
                "unconverted": unconverted,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if history_floor is not UNSET:
            field_dict["historyFloor"] = history_floor

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_mover import CostMover
        from ..models.currency_amount import CurrencyAmount

        d = dict(src_dict)
        current_start = datetime.date.fromisoformat(d.pop("currentStart"))

        current_end = datetime.date.fromisoformat(d.pop("currentEnd"))

        previous_start = datetime.date.fromisoformat(d.pop("previousStart"))

        previous_end = datetime.date.fromisoformat(d.pop("previousEnd"))

        services = []
        _services = d.pop("services")
        for services_item_data in _services:
            services_item = CostMover.from_dict(services_item_data)

            services.append(services_item)

        accounts = []
        _accounts = d.pop("accounts")
        for accounts_item_data in _accounts:
            accounts_item = CostMover.from_dict(accounts_item_data)

            accounts.append(accounts_item)

        unconverted = []
        _unconverted = d.pop("unconverted")
        for unconverted_item_data in _unconverted:
            unconverted_item = CurrencyAmount.from_dict(unconverted_item_data)

            unconverted.append(unconverted_item)

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_history_floor(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                history_floor_type_0 = datetime.date.fromisoformat(data)

                return history_floor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        history_floor = _parse_history_floor(d.pop("historyFloor", UNSET))

        cost_movers_response = cls(
            current_start=current_start,
            current_end=current_end,
            previous_start=previous_start,
            previous_end=previous_end,
            services=services,
            accounts=accounts,
            unconverted=unconverted,
            currency=currency,
            history_floor=history_floor,
        )

        return cost_movers_response
