from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_line_amount_response import BudgetLineAmountResponse


T = TypeVar("T", bound="BudgetLineResponse")


@_attrs_define
class BudgetLineResponse:
    """
    Attributes:
        value (str):
        app_ids (list[str]):
        amounts (list[BudgetLineAmountResponse]):
        team_id (None | str | Unset):
    """

    value: str
    app_ids: list[str]
    amounts: list[BudgetLineAmountResponse]
    team_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        app_ids = self.app_ids

        amounts = []
        for amounts_item_data in self.amounts:
            amounts_item = amounts_item_data.to_dict()
            amounts.append(amounts_item)

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "appIds": app_ids,
                "amounts": amounts,
            }
        )
        if team_id is not UNSET:
            field_dict["teamId"] = team_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_line_amount_response import BudgetLineAmountResponse

        d = dict(src_dict)
        value = d.pop("value")

        app_ids = cast(list[str], d.pop("appIds"))

        amounts = []
        _amounts = d.pop("amounts")
        for amounts_item_data in _amounts:
            amounts_item = BudgetLineAmountResponse.from_dict(amounts_item_data)

            amounts.append(amounts_item)

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("teamId", UNSET))

        budget_line_response = cls(
            value=value,
            app_ids=app_ids,
            amounts=amounts,
            team_id=team_id,
        )

        return budget_line_response
