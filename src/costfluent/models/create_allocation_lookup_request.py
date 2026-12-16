from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.allocation_lookup_column_request import AllocationLookupColumnRequest
    from ..models.allocation_lookup_entry_request import AllocationLookupEntryRequest
    from ..models.allocation_lookup_pattern_request import (
        AllocationLookupPatternRequest,
    )


T = TypeVar("T", bound="CreateAllocationLookupRequest")


@_attrs_define
class CreateAllocationLookupRequest:
    """
    Attributes:
        workspace_id (str):
        name (str):
        key_field (str):
        columns (list[AllocationLookupColumnRequest]):
        key_tag_key (None | str | Unset):
        filter_ (None | str | Unset):
        entries (list[AllocationLookupEntryRequest] | None | Unset):
        patterns (list[AllocationLookupPatternRequest] | None | Unset):
    """

    workspace_id: str
    name: str
    key_field: str
    columns: list[AllocationLookupColumnRequest]
    key_tag_key: None | str | Unset = UNSET
    filter_: None | str | Unset = UNSET
    entries: list[AllocationLookupEntryRequest] | None | Unset = UNSET
    patterns: list[AllocationLookupPatternRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        name = self.name

        key_field = self.key_field

        columns = []
        for columns_item_data in self.columns:
            columns_item = columns_item_data.to_dict()
            columns.append(columns_item)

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

        patterns: list[dict[str, Any]] | None | Unset
        if isinstance(self.patterns, Unset):
            patterns = UNSET
        elif isinstance(self.patterns, list):
            patterns = []
            for patterns_type_0_item_data in self.patterns:
                patterns_type_0_item = patterns_type_0_item_data.to_dict()
                patterns.append(patterns_type_0_item)

        else:
            patterns = self.patterns

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
                "keyField": key_field,
                "columns": columns,
            }
        )
        if key_tag_key is not UNSET:
            field_dict["keyTagKey"] = key_tag_key
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if entries is not UNSET:
            field_dict["entries"] = entries
        if patterns is not UNSET:
            field_dict["patterns"] = patterns

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.allocation_lookup_column_request import (
            AllocationLookupColumnRequest,
        )
        from ..models.allocation_lookup_entry_request import (
            AllocationLookupEntryRequest,
        )
        from ..models.allocation_lookup_pattern_request import (
            AllocationLookupPatternRequest,
        )

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        key_field = d.pop("keyField")

        columns = []
        _columns = d.pop("columns")
        for columns_item_data in _columns:
            columns_item = AllocationLookupColumnRequest.from_dict(columns_item_data)

            columns.append(columns_item)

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

        def _parse_entries(
            data: object,
        ) -> list[AllocationLookupEntryRequest] | None | Unset:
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
                    entries_type_0_item = AllocationLookupEntryRequest.from_dict(
                        entries_type_0_item_data
                    )

                    entries_type_0.append(entries_type_0_item)

                return entries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AllocationLookupEntryRequest] | None | Unset, data)

        entries = _parse_entries(d.pop("entries", UNSET))

        def _parse_patterns(
            data: object,
        ) -> list[AllocationLookupPatternRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                patterns_type_0 = []
                _patterns_type_0 = data
                for patterns_type_0_item_data in _patterns_type_0:
                    patterns_type_0_item = AllocationLookupPatternRequest.from_dict(
                        patterns_type_0_item_data
                    )

                    patterns_type_0.append(patterns_type_0_item)

                return patterns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AllocationLookupPatternRequest] | None | Unset, data)

        patterns = _parse_patterns(d.pop("patterns", UNSET))

        create_allocation_lookup_request = cls(
            workspace_id=workspace_id,
            name=name,
            key_field=key_field,
            columns=columns,
            key_tag_key=key_tag_key,
            filter_=filter_,
            entries=entries,
            patterns=patterns,
        )

        return create_allocation_lookup_request
