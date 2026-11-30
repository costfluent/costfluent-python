from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_change_tree_step import CostChangeTreeStep


T = TypeVar("T", bound="CostChangeTreeNode")


@_attrs_define
class CostChangeTreeNode:
    """
    Attributes:
        direction (str):
        depth (int):
        path (list[CostChangeTreeStep]):
        cost (str):
        previous_cost (str):
        change (str):
        change_percent (float | None | Unset):
    """

    direction: str
    depth: int
    path: list[CostChangeTreeStep]
    cost: str
    previous_cost: str
    change: str
    change_percent: float | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        direction = self.direction

        depth = self.depth

        path = []
        for path_item_data in self.path:
            path_item = path_item_data.to_dict()
            path.append(path_item)

        cost = self.cost

        previous_cost = self.previous_cost

        change = self.change

        change_percent: float | None | Unset
        if isinstance(self.change_percent, Unset):
            change_percent = UNSET
        else:
            change_percent = self.change_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "direction": direction,
                "depth": depth,
                "path": path,
                "cost": cost,
                "previousCost": previous_cost,
                "change": change,
            }
        )
        if change_percent is not UNSET:
            field_dict["changePercent"] = change_percent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_change_tree_step import CostChangeTreeStep

        d = dict(src_dict)
        direction = d.pop("direction")

        depth = d.pop("depth")

        path = []
        _path = d.pop("path")
        for path_item_data in _path:
            path_item = CostChangeTreeStep.from_dict(path_item_data)

            path.append(path_item)

        cost = d.pop("cost")

        previous_cost = d.pop("previousCost")

        change = d.pop("change")

        def _parse_change_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        change_percent = _parse_change_percent(d.pop("changePercent", UNSET))

        cost_change_tree_node = cls(
            direction=direction,
            depth=depth,
            path=path,
            cost=cost,
            previous_cost=previous_cost,
            change=change,
            change_percent=change_percent,
        )

        return cost_change_tree_node
