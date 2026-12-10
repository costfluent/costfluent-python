from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BilledThroughConnection")


@_attrs_define
class BilledThroughConnection:
    """
    Attributes:
        provider_id (str):
        provider_name (str):
        provider_key (str):
        billed_through (datetime.date | None | Unset):
    """

    provider_id: str
    provider_name: str
    provider_key: str
    billed_through: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        provider_id = self.provider_id

        provider_name = self.provider_name

        provider_key = self.provider_key

        billed_through: None | str | Unset
        if isinstance(self.billed_through, Unset):
            billed_through = UNSET
        elif isinstance(self.billed_through, datetime.date):
            billed_through = self.billed_through.isoformat()
        else:
            billed_through = self.billed_through

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "providerId": provider_id,
                "providerName": provider_name,
                "providerKey": provider_key,
            }
        )
        if billed_through is not UNSET:
            field_dict["billedThrough"] = billed_through

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider_id = d.pop("providerId")

        provider_name = d.pop("providerName")

        provider_key = d.pop("providerKey")

        def _parse_billed_through(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billed_through_type_0 = datetime.date.fromisoformat(data)

                return billed_through_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        billed_through = _parse_billed_through(d.pop("billedThrough", UNSET))

        billed_through_connection = cls(
            provider_id=provider_id,
            provider_name=provider_name,
            provider_key=provider_key,
            billed_through=billed_through,
        )

        return billed_through_connection
