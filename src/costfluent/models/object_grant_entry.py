from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.object_grant_principal import ObjectGrantPrincipal


T = TypeVar("T", bound="ObjectGrantEntry")


@_attrs_define
class ObjectGrantEntry:
    """
    Attributes:
        principal (ObjectGrantPrincipal):
        right (str):
    """

    principal: ObjectGrantPrincipal
    right: str

    def to_dict(self) -> dict[str, Any]:
        principal = self.principal.to_dict()

        right = self.right

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "principal": principal,
                "right": right,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_grant_principal import ObjectGrantPrincipal

        d = dict(src_dict)
        principal = ObjectGrantPrincipal.from_dict(d.pop("principal"))

        right = d.pop("right")

        object_grant_entry = cls(
            principal=principal,
            right=right,
        )

        return object_grant_entry
