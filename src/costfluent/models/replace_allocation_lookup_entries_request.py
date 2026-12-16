from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.allocation_lookup_entry_request import AllocationLookupEntryRequest
    from ..models.allocation_lookup_pattern_request import (
        AllocationLookupPatternRequest,
    )


T = TypeVar("T", bound="ReplaceAllocationLookupEntriesRequest")


@_attrs_define
class ReplaceAllocationLookupEntriesRequest:
    """
    Attributes:
        entries (list[AllocationLookupEntryRequest]):
        patterns (list[AllocationLookupPatternRequest] | None | Unset):
    """

    entries: list[AllocationLookupEntryRequest]
    patterns: list[AllocationLookupPatternRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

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
                "entries": entries,
            }
        )
        if patterns is not UNSET:
            field_dict["patterns"] = patterns

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.allocation_lookup_entry_request import (
            AllocationLookupEntryRequest,
        )
        from ..models.allocation_lookup_pattern_request import (
            AllocationLookupPatternRequest,
        )

        d = dict(src_dict)
        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = AllocationLookupEntryRequest.from_dict(entries_item_data)

            entries.append(entries_item)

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

        replace_allocation_lookup_entries_request = cls(
            entries=entries,
            patterns=patterns,
        )

        return replace_allocation_lookup_entries_request
