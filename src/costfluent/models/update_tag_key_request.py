from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTagKeyRequest")


@_attrs_define
class UpdateTagKeyRequest:
    """
    Attributes:
        is_hidden (bool | None | Unset):
        is_preferred (bool | None | Unset):
        is_restricted (bool | None | Unset):
    """

    is_hidden: bool | None | Unset = UNSET
    is_preferred: bool | None | Unset = UNSET
    is_restricted: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_hidden: bool | None | Unset
        if isinstance(self.is_hidden, Unset):
            is_hidden = UNSET
        else:
            is_hidden = self.is_hidden

        is_preferred: bool | None | Unset
        if isinstance(self.is_preferred, Unset):
            is_preferred = UNSET
        else:
            is_preferred = self.is_preferred

        is_restricted: bool | None | Unset
        if isinstance(self.is_restricted, Unset):
            is_restricted = UNSET
        else:
            is_restricted = self.is_restricted

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_hidden is not UNSET:
            field_dict["isHidden"] = is_hidden
        if is_preferred is not UNSET:
            field_dict["isPreferred"] = is_preferred
        if is_restricted is not UNSET:
            field_dict["isRestricted"] = is_restricted

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_is_hidden(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_hidden = _parse_is_hidden(d.pop("isHidden", UNSET))

        def _parse_is_preferred(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_preferred = _parse_is_preferred(d.pop("isPreferred", UNSET))

        def _parse_is_restricted(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_restricted = _parse_is_restricted(d.pop("isRestricted", UNSET))

        update_tag_key_request = cls(
            is_hidden=is_hidden,
            is_preferred=is_preferred,
            is_restricted=is_restricted,
        )

        return update_tag_key_request
