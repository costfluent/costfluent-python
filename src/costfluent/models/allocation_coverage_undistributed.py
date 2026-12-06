from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.allocation_coverage_group_without_usage import (
        AllocationCoverageGroupWithoutUsage,
    )


T = TypeVar("T", bound="AllocationCoverageUndistributed")


@_attrs_define
class AllocationCoverageUndistributed:
    """
    Attributes:
        unmapped_labels (str):
        no_usage (str):
        empty_join_value (str):
        groups_without_usage (list[AllocationCoverageGroupWithoutUsage]):
        groups_beyond_cap (int):
        beyond_cap_share (float):
    """

    unmapped_labels: str
    no_usage: str
    empty_join_value: str
    groups_without_usage: list[AllocationCoverageGroupWithoutUsage]
    groups_beyond_cap: int
    beyond_cap_share: float

    def to_dict(self) -> dict[str, Any]:
        unmapped_labels = self.unmapped_labels

        no_usage = self.no_usage

        empty_join_value = self.empty_join_value

        groups_without_usage = []
        for groups_without_usage_item_data in self.groups_without_usage:
            groups_without_usage_item = groups_without_usage_item_data.to_dict()
            groups_without_usage.append(groups_without_usage_item)

        groups_beyond_cap = self.groups_beyond_cap

        beyond_cap_share = self.beyond_cap_share

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "unmappedLabels": unmapped_labels,
                "noUsage": no_usage,
                "emptyJoinValue": empty_join_value,
                "groupsWithoutUsage": groups_without_usage,
                "groupsBeyondCap": groups_beyond_cap,
                "beyondCapShare": beyond_cap_share,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.allocation_coverage_group_without_usage import (
            AllocationCoverageGroupWithoutUsage,
        )

        d = dict(src_dict)
        unmapped_labels = d.pop("unmappedLabels")

        no_usage = d.pop("noUsage")

        empty_join_value = d.pop("emptyJoinValue")

        groups_without_usage = []
        _groups_without_usage = d.pop("groupsWithoutUsage")
        for groups_without_usage_item_data in _groups_without_usage:
            groups_without_usage_item = AllocationCoverageGroupWithoutUsage.from_dict(
                groups_without_usage_item_data
            )

            groups_without_usage.append(groups_without_usage_item)

        groups_beyond_cap = d.pop("groupsBeyondCap")

        beyond_cap_share = d.pop("beyondCapShare")

        allocation_coverage_undistributed = cls(
            unmapped_labels=unmapped_labels,
            no_usage=no_usage,
            empty_join_value=empty_join_value,
            groups_without_usage=groups_without_usage,
            groups_beyond_cap=groups_beyond_cap,
            beyond_cap_share=beyond_cap_share,
        )

        return allocation_coverage_undistributed
