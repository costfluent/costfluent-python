from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.traced_allocation_response import TracedAllocationResponse
    from ..models.traced_lookup_column_response import TracedLookupColumnResponse
    from ..models.traced_virtual_tag_response import TracedVirtualTagResponse


T = TypeVar("T", bound="TraceCostLineResponse")


@_attrs_define
class TraceCostLineResponse:
    """
    Attributes:
        virtual_tags (list[TracedVirtualTagResponse]):
        allocation (TracedAllocationResponse):
        lookups (list[TracedLookupColumnResponse]):
        draft (None | TracedVirtualTagResponse | Unset):
        candidate_claims (bool | None | Unset):
    """

    virtual_tags: list[TracedVirtualTagResponse]
    allocation: TracedAllocationResponse
    lookups: list[TracedLookupColumnResponse]
    draft: None | TracedVirtualTagResponse | Unset = UNSET
    candidate_claims: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.traced_virtual_tag_response import TracedVirtualTagResponse

        virtual_tags = []
        for virtual_tags_item_data in self.virtual_tags:
            virtual_tags_item = virtual_tags_item_data.to_dict()
            virtual_tags.append(virtual_tags_item)

        allocation = self.allocation.to_dict()

        lookups = []
        for lookups_item_data in self.lookups:
            lookups_item = lookups_item_data.to_dict()
            lookups.append(lookups_item)

        draft: dict[str, Any] | None | Unset
        if isinstance(self.draft, Unset):
            draft = UNSET
        elif isinstance(self.draft, TracedVirtualTagResponse):
            draft = self.draft.to_dict()
        else:
            draft = self.draft

        candidate_claims: bool | None | Unset
        if isinstance(self.candidate_claims, Unset):
            candidate_claims = UNSET
        else:
            candidate_claims = self.candidate_claims

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "virtualTags": virtual_tags,
                "allocation": allocation,
                "lookups": lookups,
            }
        )
        if draft is not UNSET:
            field_dict["draft"] = draft
        if candidate_claims is not UNSET:
            field_dict["candidateClaims"] = candidate_claims

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.traced_allocation_response import TracedAllocationResponse
        from ..models.traced_lookup_column_response import TracedLookupColumnResponse
        from ..models.traced_virtual_tag_response import TracedVirtualTagResponse

        d = dict(src_dict)
        virtual_tags = []
        _virtual_tags = d.pop("virtualTags")
        for virtual_tags_item_data in _virtual_tags:
            virtual_tags_item = TracedVirtualTagResponse.from_dict(
                virtual_tags_item_data
            )

            virtual_tags.append(virtual_tags_item)

        allocation = TracedAllocationResponse.from_dict(d.pop("allocation"))

        lookups = []
        _lookups = d.pop("lookups")
        for lookups_item_data in _lookups:
            lookups_item = TracedLookupColumnResponse.from_dict(lookups_item_data)

            lookups.append(lookups_item)

        def _parse_draft(data: object) -> None | TracedVirtualTagResponse | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                draft_type_0 = TracedVirtualTagResponse.from_dict(data)

                return draft_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TracedVirtualTagResponse | Unset, data)

        draft = _parse_draft(d.pop("draft", UNSET))

        def _parse_candidate_claims(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        candidate_claims = _parse_candidate_claims(d.pop("candidateClaims", UNSET))

        trace_cost_line_response = cls(
            virtual_tags=virtual_tags,
            allocation=allocation,
            lookups=lookups,
            draft=draft,
            candidate_claims=candidate_claims,
        )

        return trace_cost_line_response
