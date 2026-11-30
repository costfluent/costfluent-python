from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="VirtualTagPreviewValue")


@_attrs_define
class VirtualTagPreviewValue:
    """
    Attributes:
        key (str):
        cost (str):
    """

    key: str
    cost: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        cost = self.cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        cost = d.pop("cost")

        virtual_tag_preview_value = cls(
            key=key,
            cost=cost,
        )

        return virtual_tag_preview_value
