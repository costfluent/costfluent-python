from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.unit_cost_label_condition_response import (
        UnitCostLabelConditionResponse,
    )


T = TypeVar("T", bound="CostReportSeriesResponse")


@_attrs_define
class CostReportSeriesResponse:
    """
    Attributes:
        letter (str):
        kind (str):
        measure (str):
        shift (int):
        metric_label_filter (list[UnitCostLabelConditionResponse]):
        filter_ (None | str | Unset):
        amount (None | str | Unset):
        metric_id (None | str | Unset):
        budget_id (None | str | Unset):
    """

    letter: str
    kind: str
    measure: str
    shift: int
    metric_label_filter: list[UnitCostLabelConditionResponse]
    filter_: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET
    metric_id: None | str | Unset = UNSET
    budget_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        letter = self.letter

        kind = self.kind

        measure = self.measure

        shift = self.shift

        metric_label_filter = []
        for metric_label_filter_item_data in self.metric_label_filter:
            metric_label_filter_item = metric_label_filter_item_data.to_dict()
            metric_label_filter.append(metric_label_filter_item)

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        metric_id: None | str | Unset
        if isinstance(self.metric_id, Unset):
            metric_id = UNSET
        else:
            metric_id = self.metric_id

        budget_id: None | str | Unset
        if isinstance(self.budget_id, Unset):
            budget_id = UNSET
        else:
            budget_id = self.budget_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "letter": letter,
                "kind": kind,
                "measure": measure,
                "shift": shift,
                "metricLabelFilter": metric_label_filter,
            }
        )
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if amount is not UNSET:
            field_dict["amount"] = amount
        if metric_id is not UNSET:
            field_dict["metricId"] = metric_id
        if budget_id is not UNSET:
            field_dict["budgetId"] = budget_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unit_cost_label_condition_response import (
            UnitCostLabelConditionResponse,
        )

        d = dict(src_dict)
        letter = d.pop("letter")

        kind = d.pop("kind")

        measure = d.pop("measure")

        shift = d.pop("shift")

        metric_label_filter = []
        _metric_label_filter = d.pop("metricLabelFilter")
        for metric_label_filter_item_data in _metric_label_filter:
            metric_label_filter_item = UnitCostLabelConditionResponse.from_dict(
                metric_label_filter_item_data
            )

            metric_label_filter.append(metric_label_filter_item)

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_metric_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_id = _parse_metric_id(d.pop("metricId", UNSET))

        def _parse_budget_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        budget_id = _parse_budget_id(d.pop("budgetId", UNSET))

        cost_report_series_response = cls(
            letter=letter,
            kind=kind,
            measure=measure,
            shift=shift,
            metric_label_filter=metric_label_filter,
            filter_=filter_,
            amount=amount,
            metric_id=metric_id,
            budget_id=budget_id,
        )

        return cost_report_series_response
