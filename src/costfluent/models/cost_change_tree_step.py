from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostChangeTreeStep")


@_attrs_define
class CostChangeTreeStep:
    """
    Attributes:
        dimension (str):
        value (str):
        name (None | str | Unset):
    """

    dimension: str
    value: str
    name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        dimension = self.dimension

        value = self.value

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dimension": dimension,
                "value": value,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        dimension = d.pop("dimension")

        value = d.pop("value")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        cost_change_tree_step = cls(
            dimension=dimension,
            value=value,
            name=name,
        )

        return cost_change_tree_step
