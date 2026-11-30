from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_line_amount_request import BudgetLineAmountRequest


T = TypeVar("T", bound="BudgetLineRequest")


@_attrs_define
class BudgetLineRequest:
    """
    Attributes:
        value (str):
        team_id (None | str | Unset):
        app_ids (list[str] | None | Unset):
        amount (None | str | Unset):
        amounts (list[BudgetLineAmountRequest] | None | Unset):
    """

    value: str
    team_id: None | str | Unset = UNSET
    app_ids: list[str] | None | Unset = UNSET
    amount: None | str | Unset = UNSET
    amounts: list[BudgetLineAmountRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        app_ids: list[str] | None | Unset
        if isinstance(self.app_ids, Unset):
            app_ids = UNSET
        elif isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        amounts: list[dict[str, Any]] | None | Unset
        if isinstance(self.amounts, Unset):
            amounts = UNSET
        elif isinstance(self.amounts, list):
            amounts = []
            for amounts_type_0_item_data in self.amounts:
                amounts_type_0_item = amounts_type_0_item_data.to_dict()
                amounts.append(amounts_type_0_item)

        else:
            amounts = self.amounts

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
            }
        )
        if team_id is not UNSET:
            field_dict["teamId"] = team_id
        if app_ids is not UNSET:
            field_dict["appIds"] = app_ids
        if amount is not UNSET:
            field_dict["amount"] = amount
        if amounts is not UNSET:
            field_dict["amounts"] = amounts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_line_amount_request import BudgetLineAmountRequest

        d = dict(src_dict)
        value = d.pop("value")

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("teamId", UNSET))

        def _parse_app_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                app_ids_type_0 = cast(list[str], data)

                return app_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        app_ids = _parse_app_ids(d.pop("appIds", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_amounts(
            data: object,
        ) -> list[BudgetLineAmountRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                amounts_type_0 = []
                _amounts_type_0 = data
                for amounts_type_0_item_data in _amounts_type_0:
                    amounts_type_0_item = BudgetLineAmountRequest.from_dict(
                        amounts_type_0_item_data
                    )

                    amounts_type_0.append(amounts_type_0_item)

                return amounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetLineAmountRequest] | None | Unset, data)

        amounts = _parse_amounts(d.pop("amounts", UNSET))

        budget_line_request = cls(
            value=value,
            team_id=team_id,
            app_ids=app_ids,
            amount=amount,
            amounts=amounts,
        )

        return budget_line_request
