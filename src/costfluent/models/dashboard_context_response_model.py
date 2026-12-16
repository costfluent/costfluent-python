from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_grouping_response import ReportGroupingResponse


T = TypeVar("T", bound="DashboardContextResponseModel")


@_attrs_define
class DashboardContextResponseModel:
    """
    Attributes:
        group_by (list[ReportGroupingResponse]):
        comparison_mode (None | str | Unset):
        amount (None | str | Unset):
    """

    group_by: list[ReportGroupingResponse]
    comparison_mode: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        group_by = []
        for group_by_item_data in self.group_by:
            group_by_item = group_by_item_data.to_dict()
            group_by.append(group_by_item)

        comparison_mode: None | str | Unset
        if isinstance(self.comparison_mode, Unset):
            comparison_mode = UNSET
        else:
            comparison_mode = self.comparison_mode

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "groupBy": group_by,
            }
        )
        if comparison_mode is not UNSET:
            field_dict["comparisonMode"] = comparison_mode
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_grouping_response import ReportGroupingResponse

        d = dict(src_dict)
        group_by = []
        _group_by = d.pop("groupBy")
        for group_by_item_data in _group_by:
            group_by_item = ReportGroupingResponse.from_dict(group_by_item_data)

            group_by.append(group_by_item)

        def _parse_comparison_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comparison_mode = _parse_comparison_mode(d.pop("comparisonMode", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        dashboard_context_response_model = cls(
            group_by=group_by,
            comparison_mode=comparison_mode,
            amount=amount,
        )

        return dashboard_context_response_model
