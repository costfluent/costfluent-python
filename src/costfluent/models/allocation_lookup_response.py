from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.allocation_lookup_column_response import (
        AllocationLookupColumnResponse,
    )
    from ..models.allocation_lookup_entry_response import AllocationLookupEntryResponse
    from ..models.allocation_lookup_pattern_response import (
        AllocationLookupPatternResponse,
    )


T = TypeVar("T", bound="AllocationLookupResponse")


@_attrs_define
class AllocationLookupResponse:
    """
    Attributes:
        id (str):
        name (str):
        key_field (str):
        columns (list[AllocationLookupColumnResponse]):
        patterns (list[AllocationLookupPatternResponse]):
        created_at (datetime.datetime):
        key_tag_key (None | str | Unset):
        filter_ (None | str | Unset):
        entry_count (int | None | Unset):
        entries (list[AllocationLookupEntryResponse] | None | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    id: str
    name: str
    key_field: str
    columns: list[AllocationLookupColumnResponse]
    patterns: list[AllocationLookupPatternResponse]
    created_at: datetime.datetime
    key_tag_key: None | str | Unset = UNSET
    filter_: None | str | Unset = UNSET
    entry_count: int | None | Unset = UNSET
    entries: list[AllocationLookupEntryResponse] | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        key_field = self.key_field

        columns = []
        for columns_item_data in self.columns:
            columns_item = columns_item_data.to_dict()
            columns.append(columns_item)

        patterns = []
        for patterns_item_data in self.patterns:
            patterns_item = patterns_item_data.to_dict()
            patterns.append(patterns_item)

        created_at = self.created_at.isoformat()

        key_tag_key: None | str | Unset
        if isinstance(self.key_tag_key, Unset):
            key_tag_key = UNSET
        else:
            key_tag_key = self.key_tag_key

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        entry_count: int | None | Unset
        if isinstance(self.entry_count, Unset):
            entry_count = UNSET
        else:
            entry_count = self.entry_count

        entries: list[dict[str, Any]] | None | Unset
        if isinstance(self.entries, Unset):
            entries = UNSET
        elif isinstance(self.entries, list):
            entries = []
            for entries_type_0_item_data in self.entries:
                entries_type_0_item = entries_type_0_item_data.to_dict()
                entries.append(entries_type_0_item)

        else:
            entries = self.entries

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "keyField": key_field,
                "columns": columns,
                "patterns": patterns,
                "createdAt": created_at,
            }
        )
        if key_tag_key is not UNSET:
            field_dict["keyTagKey"] = key_tag_key
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if entry_count is not UNSET:
            field_dict["entryCount"] = entry_count
        if entries is not UNSET:
            field_dict["entries"] = entries
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.allocation_lookup_column_response import (
            AllocationLookupColumnResponse,
        )
        from ..models.allocation_lookup_entry_response import (
            AllocationLookupEntryResponse,
        )
        from ..models.allocation_lookup_pattern_response import (
            AllocationLookupPatternResponse,
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        key_field = d.pop("keyField")

        columns = []
        _columns = d.pop("columns")
        for columns_item_data in _columns:
            columns_item = AllocationLookupColumnResponse.from_dict(columns_item_data)

            columns.append(columns_item)

        patterns = []
        _patterns = d.pop("patterns")
        for patterns_item_data in _patterns:
            patterns_item = AllocationLookupPatternResponse.from_dict(
                patterns_item_data
            )

            patterns.append(patterns_item)

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_key_tag_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key_tag_key = _parse_key_tag_key(d.pop("keyTagKey", UNSET))

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_entry_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        entry_count = _parse_entry_count(d.pop("entryCount", UNSET))

        def _parse_entries(
            data: object,
        ) -> list[AllocationLookupEntryResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                entries_type_0 = []
                _entries_type_0 = data
                for entries_type_0_item_data in _entries_type_0:
                    entries_type_0_item = AllocationLookupEntryResponse.from_dict(
                        entries_type_0_item_data
                    )

                    entries_type_0.append(entries_type_0_item)

                return entries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AllocationLookupEntryResponse] | None | Unset, data)

        entries = _parse_entries(d.pop("entries", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

        allocation_lookup_response = cls(
            id=id,
            name=name,
            key_field=key_field,
            columns=columns,
            patterns=patterns,
            created_at=created_at,
            key_tag_key=key_tag_key,
            filter_=filter_,
            entry_count=entry_count,
            entries=entries,
            updated_at=updated_at,
        )

        return allocation_lookup_response
