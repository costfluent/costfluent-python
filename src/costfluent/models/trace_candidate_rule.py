from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceCandidateRule")


@_attrs_define
class TraceCandidateRule:
    """
    Attributes:
        filter_ (str | Unset):
        segment_id (str | Unset):
        priority (int | Unset):
    """

    filter_: str | Unset = UNSET
    segment_id: str | Unset = UNSET
    priority: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        filter_ = self.filter_

        segment_id = self.segment_id

        priority = self.priority

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if segment_id is not UNSET:
            field_dict["segmentId"] = segment_id
        if priority is not UNSET:
            field_dict["priority"] = priority

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        filter_ = d.pop("filter", UNSET)

        segment_id = d.pop("segmentId", UNSET)

        priority = d.pop("priority", UNSET)

        trace_candidate_rule = cls(
            filter_=filter_,
            segment_id=segment_id,
            priority=priority,
        )

        return trace_candidate_rule
