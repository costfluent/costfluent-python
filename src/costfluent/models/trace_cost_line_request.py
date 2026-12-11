from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_candidate_rule import TraceCandidateRule
    from ..models.trace_cost_line_row import TraceCostLineRow


T = TypeVar("T", bound="TraceCostLineRequest")


@_attrs_define
class TraceCostLineRequest:
    """
    Attributes:
        workspace_id (str):
        row (TraceCostLineRow):
        draft_virtual_tag_id (None | str | Unset):
        candidate_rule (None | TraceCandidateRule | Unset):
    """

    workspace_id: str
    row: TraceCostLineRow
    draft_virtual_tag_id: None | str | Unset = UNSET
    candidate_rule: None | TraceCandidateRule | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.trace_candidate_rule import TraceCandidateRule

        workspace_id = self.workspace_id

        row = self.row.to_dict()

        draft_virtual_tag_id: None | str | Unset
        if isinstance(self.draft_virtual_tag_id, Unset):
            draft_virtual_tag_id = UNSET
        else:
            draft_virtual_tag_id = self.draft_virtual_tag_id

        candidate_rule: dict[str, Any] | None | Unset
        if isinstance(self.candidate_rule, Unset):
            candidate_rule = UNSET
        elif isinstance(self.candidate_rule, TraceCandidateRule):
            candidate_rule = self.candidate_rule.to_dict()
        else:
            candidate_rule = self.candidate_rule

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "row": row,
            }
        )
        if draft_virtual_tag_id is not UNSET:
            field_dict["draftVirtualTagId"] = draft_virtual_tag_id
        if candidate_rule is not UNSET:
            field_dict["candidateRule"] = candidate_rule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.trace_candidate_rule import TraceCandidateRule
        from ..models.trace_cost_line_row import TraceCostLineRow

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        row = TraceCostLineRow.from_dict(d.pop("row"))

        def _parse_draft_virtual_tag_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        draft_virtual_tag_id = _parse_draft_virtual_tag_id(
            d.pop("draftVirtualTagId", UNSET)
        )

        def _parse_candidate_rule(data: object) -> None | TraceCandidateRule | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                candidate_rule_type_0 = TraceCandidateRule.from_dict(data)

                return candidate_rule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TraceCandidateRule | Unset, data)

        candidate_rule = _parse_candidate_rule(d.pop("candidateRule", UNSET))

        trace_cost_line_request = cls(
            workspace_id=workspace_id,
            row=row,
            draft_virtual_tag_id=draft_virtual_tag_id,
            candidate_rule=candidate_rule,
        )

        return trace_cost_line_request
