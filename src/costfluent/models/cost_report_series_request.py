from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.unit_cost_label_condition_request import UnitCostLabelConditionRequest


T = TypeVar("T", bound="CostReportSeriesRequest")


@_attrs_define
class CostReportSeriesRequest:
    """
    Attributes:
        letter (str):
        kind (str):
        filter_ (None | str | Unset):
        measure (None | str | Unset):
        amount (None | str | Unset):
        shift (int | None | Unset):
        metric_id (None | str | Unset):
        metric_label_filter (list[UnitCostLabelConditionRequest] | None | Unset):
        budget_id (None | str | Unset):
    """

    letter: str
    kind: str
    filter_: None | str | Unset = UNSET
    measure: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET
    shift: int | None | Unset = UNSET
    metric_id: None | str | Unset = UNSET
    metric_label_filter: list[UnitCostLabelConditionRequest] | None | Unset = UNSET
    budget_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        letter = self.letter

        kind = self.kind

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        measure: None | str | Unset
        if isinstance(self.measure, Unset):
            measure = UNSET
        else:
            measure = self.measure

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        shift: int | None | Unset
        if isinstance(self.shift, Unset):
            shift = UNSET
        else:
            shift = self.shift

        metric_id: None | str | Unset
        if isinstance(self.metric_id, Unset):
            metric_id = UNSET
        else:
            metric_id = self.metric_id

        metric_label_filter: list[dict[str, Any]] | None | Unset
        if isinstance(self.metric_label_filter, Unset):
            metric_label_filter = UNSET
        elif isinstance(self.metric_label_filter, list):
            metric_label_filter = []
            for metric_label_filter_type_0_item_data in self.metric_label_filter:
                metric_label_filter_type_0_item = (
                    metric_label_filter_type_0_item_data.to_dict()
                )
                metric_label_filter.append(metric_label_filter_type_0_item)

        else:
            metric_label_filter = self.metric_label_filter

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
            }
        )
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if measure is not UNSET:
            field_dict["measure"] = measure
        if amount is not UNSET:
            field_dict["amount"] = amount
        if shift is not UNSET:
            field_dict["shift"] = shift
        if metric_id is not UNSET:
            field_dict["metricId"] = metric_id
        if metric_label_filter is not UNSET:
            field_dict["metricLabelFilter"] = metric_label_filter
        if budget_id is not UNSET:
            field_dict["budgetId"] = budget_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unit_cost_label_condition_request import (
            UnitCostLabelConditionRequest,
        )

        d = dict(src_dict)
        letter = d.pop("letter")

        kind = d.pop("kind")

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_measure(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        measure = _parse_measure(d.pop("measure", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_shift(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        shift = _parse_shift(d.pop("shift", UNSET))

        def _parse_metric_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_id = _parse_metric_id(d.pop("metricId", UNSET))

        def _parse_metric_label_filter(
            data: object,
        ) -> list[UnitCostLabelConditionRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                metric_label_filter_type_0 = []
                _metric_label_filter_type_0 = data
                for metric_label_filter_type_0_item_data in _metric_label_filter_type_0:
                    metric_label_filter_type_0_item = (
                        UnitCostLabelConditionRequest.from_dict(
                            metric_label_filter_type_0_item_data
                        )
                    )

                    metric_label_filter_type_0.append(metric_label_filter_type_0_item)

                return metric_label_filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UnitCostLabelConditionRequest] | None | Unset, data)

        metric_label_filter = _parse_metric_label_filter(
            d.pop("metricLabelFilter", UNSET)
        )

        def _parse_budget_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        budget_id = _parse_budget_id(d.pop("budgetId", UNSET))

        cost_report_series_request = cls(
            letter=letter,
            kind=kind,
            filter_=filter_,
            measure=measure,
            amount=amount,
            shift=shift,
            metric_id=metric_id,
            metric_label_filter=metric_label_filter,
            budget_id=budget_id,
        )

        return cost_report_series_request
