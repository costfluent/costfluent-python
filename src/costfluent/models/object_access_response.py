from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.object_grant_entry import ObjectGrantEntry


T = TypeVar("T", bound="ObjectAccessResponse")


@_attrs_define
class ObjectAccessResponse:
    """
    Attributes:
        restricted (bool):
        grants (list[ObjectGrantEntry]):
    """

    restricted: bool
    grants: list[ObjectGrantEntry]

    def to_dict(self) -> dict[str, Any]:
        restricted = self.restricted

        grants = []
        for grants_item_data in self.grants:
            grants_item = grants_item_data.to_dict()
            grants.append(grants_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "restricted": restricted,
                "grants": grants,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_grant_entry import ObjectGrantEntry

        d = dict(src_dict)
        restricted = d.pop("restricted")

        grants = []
        _grants = d.pop("grants")
        for grants_item_data in _grants:
            grants_item = ObjectGrantEntry.from_dict(grants_item_data)

            grants.append(grants_item)

        object_access_response = cls(
            restricted=restricted,
            grants=grants,
        )

        return object_access_response
