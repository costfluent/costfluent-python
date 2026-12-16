from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_grouping_response import ReportGroupingResponse


T = TypeVar("T", bound="CostReportSubscriptionBlockResponse")


@_attrs_define
class CostReportSubscriptionBlockResponse:
    """
    Attributes:
        kind (str):
        limit (int | None | Unset):
        group_by (list[ReportGroupingResponse] | None | Unset):
        min_amount (None | str | Unset):
        min_percent (None | str | Unset):
        direction (None | str | Unset):
        layout (None | str | Unset):
        text (None | str | Unset):
        savings_view_id (None | str | Unset):
    """

    kind: str
    limit: int | None | Unset = UNSET
    group_by: list[ReportGroupingResponse] | None | Unset = UNSET
    min_amount: None | str | Unset = UNSET
    min_percent: None | str | Unset = UNSET
    direction: None | str | Unset = UNSET
    layout: None | str | Unset = UNSET
    text: None | str | Unset = UNSET
    savings_view_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        group_by: list[dict[str, Any]] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, list):
            group_by = []
            for group_by_type_0_item_data in self.group_by:
                group_by_type_0_item = group_by_type_0_item_data.to_dict()
                group_by.append(group_by_type_0_item)

        else:
            group_by = self.group_by

        min_amount: None | str | Unset
        if isinstance(self.min_amount, Unset):
            min_amount = UNSET
        else:
            min_amount = self.min_amount

        min_percent: None | str | Unset
        if isinstance(self.min_percent, Unset):
            min_percent = UNSET
        else:
            min_percent = self.min_percent

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        else:
            direction = self.direction

        layout: None | str | Unset
        if isinstance(self.layout, Unset):
            layout = UNSET
        else:
            layout = self.layout

        text: None | str | Unset
        if isinstance(self.text, Unset):
            text = UNSET
        else:
            text = self.text

        savings_view_id: None | str | Unset
        if isinstance(self.savings_view_id, Unset):
            savings_view_id = UNSET
        else:
            savings_view_id = self.savings_view_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if limit is not UNSET:
            field_dict["limit"] = limit
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if min_amount is not UNSET:
            field_dict["minAmount"] = min_amount
        if min_percent is not UNSET:
            field_dict["minPercent"] = min_percent
        if direction is not UNSET:
            field_dict["direction"] = direction
        if layout is not UNSET:
            field_dict["layout"] = layout
        if text is not UNSET:
            field_dict["text"] = text
        if savings_view_id is not UNSET:
            field_dict["savingsViewId"] = savings_view_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_grouping_response import ReportGroupingResponse

        d = dict(src_dict)
        kind = d.pop("kind")

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_group_by(
            data: object,
        ) -> list[ReportGroupingResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_by_type_0 = []
                _group_by_type_0 = data
                for group_by_type_0_item_data in _group_by_type_0:
                    group_by_type_0_item = ReportGroupingResponse.from_dict(
                        group_by_type_0_item_data
                    )

                    group_by_type_0.append(group_by_type_0_item)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportGroupingResponse] | None | Unset, data)

        group_by = _parse_group_by(d.pop("groupBy", UNSET))

        def _parse_min_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        min_amount = _parse_min_amount(d.pop("minAmount", UNSET))

        def _parse_min_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        min_percent = _parse_min_percent(d.pop("minPercent", UNSET))

        def _parse_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))

        def _parse_layout(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        layout = _parse_layout(d.pop("layout", UNSET))

        def _parse_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text = _parse_text(d.pop("text", UNSET))

        def _parse_savings_view_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        savings_view_id = _parse_savings_view_id(d.pop("savingsViewId", UNSET))

        cost_report_subscription_block_response = cls(
            kind=kind,
            limit=limit,
            group_by=group_by,
            min_amount=min_amount,
            min_percent=min_percent,
            direction=direction,
            layout=layout,
            text=text,
            savings_view_id=savings_view_id,
        )

        return cost_report_subscription_block_response
