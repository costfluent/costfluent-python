from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TracedLookupColumnResponse")


@_attrs_define
class TracedLookupColumnResponse:
    """
    Attributes:
        lookup_id (str):
        lookup_name (str):
        column (str):
        value (str):
        source (str):
        entry_key (None | str | Unset):
        valid_from (datetime.date | None | Unset):
        valid_until (datetime.date | None | Unset):
    """

    lookup_id: str
    lookup_name: str
    column: str
    value: str
    source: str
    entry_key: None | str | Unset = UNSET
    valid_from: datetime.date | None | Unset = UNSET
    valid_until: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        lookup_id = self.lookup_id

        lookup_name = self.lookup_name

        column = self.column

        value = self.value

        source = self.source

        entry_key: None | str | Unset
        if isinstance(self.entry_key, Unset):
            entry_key = UNSET
        else:
            entry_key = self.entry_key

        valid_from: None | str | Unset
        if isinstance(self.valid_from, Unset):
            valid_from = UNSET
        elif isinstance(self.valid_from, datetime.date):
            valid_from = self.valid_from.isoformat()
        else:
            valid_from = self.valid_from

        valid_until: None | str | Unset
        if isinstance(self.valid_until, Unset):
            valid_until = UNSET
        elif isinstance(self.valid_until, datetime.date):
            valid_until = self.valid_until.isoformat()
        else:
            valid_until = self.valid_until

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "lookupId": lookup_id,
                "lookupName": lookup_name,
                "column": column,
                "value": value,
                "source": source,
            }
        )
        if entry_key is not UNSET:
            field_dict["entryKey"] = entry_key
        if valid_from is not UNSET:
            field_dict["validFrom"] = valid_from
        if valid_until is not UNSET:
            field_dict["validUntil"] = valid_until

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        lookup_id = d.pop("lookupId")

        lookup_name = d.pop("lookupName")

        column = d.pop("column")

        value = d.pop("value")

        source = d.pop("source")

        def _parse_entry_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        entry_key = _parse_entry_key(d.pop("entryKey", UNSET))

        def _parse_valid_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_from_type_0 = datetime.date.fromisoformat(data)

                return valid_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        valid_from = _parse_valid_from(d.pop("validFrom", UNSET))

        def _parse_valid_until(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_until_type_0 = datetime.date.fromisoformat(data)

                return valid_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        valid_until = _parse_valid_until(d.pop("validUntil", UNSET))

        traced_lookup_column_response = cls(
            lookup_id=lookup_id,
            lookup_name=lookup_name,
            column=column,
            value=value,
            source=source,
            entry_key=entry_key,
            valid_from=valid_from,
            valid_until=valid_until,
        )

        return traced_lookup_column_response
