from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_grid_cell_response import BudgetGridCellResponse


T = TypeVar("T", bound="BudgetGridRowResponse")


@_attrs_define
class BudgetGridRowResponse:
    """
    Attributes:
        kind (str):
        cells (list[BudgetGridCellResponse]):
        value (None | str | Unset):
        team_id (None | str | Unset):
    """

    kind: str
    cells: list[BudgetGridCellResponse]
    value: None | str | Unset = UNSET
    team_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        cells = []
        for cells_item_data in self.cells:
            cells_item = cells_item_data.to_dict()
            cells.append(cells_item)

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "cells": cells,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value
        if team_id is not UNSET:
            field_dict["teamId"] = team_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_grid_cell_response import BudgetGridCellResponse

        d = dict(src_dict)
        kind = d.pop("kind")

        cells = []
        _cells = d.pop("cells")
        for cells_item_data in _cells:
            cells_item = BudgetGridCellResponse.from_dict(cells_item_data)

            cells.append(cells_item)

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("teamId", UNSET))

        budget_grid_row_response = cls(
            kind=kind,
            cells=cells,
            value=value,
            team_id=team_id,
        )

        return budget_grid_row_response
