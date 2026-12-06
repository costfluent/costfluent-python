from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.comparison_period import ComparisonPeriod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_alert_condition_request import CostAlertConditionRequest
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="PreviewCostAlertRequest")


@_attrs_define
class PreviewCostAlertRequest:
    """
    Attributes:
        workspace_id (str):
        threshold_type (str):
        threshold_value (str):
        comparison_period (ComparisonPeriod | None | Unset):
        minimum_amount (None | str | Unset):
        provider_ids (list[str] | None | Unset):
        filter_ (None | str | Unset):
        days (int | None | Unset):
        condition (CostAlertConditionRequest | None | Unset):
        group_by (None | ReportGroupingRequest | Unset):
    """

    workspace_id: str
    threshold_type: str
    threshold_value: str
    comparison_period: ComparisonPeriod | None | Unset = UNSET
    minimum_amount: None | str | Unset = UNSET
    provider_ids: list[str] | None | Unset = UNSET
    filter_: None | str | Unset = UNSET
    days: int | None | Unset = UNSET
    condition: CostAlertConditionRequest | None | Unset = UNSET
    group_by: None | ReportGroupingRequest | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_alert_condition_request import CostAlertConditionRequest
        from ..models.report_grouping_request import ReportGroupingRequest

        workspace_id = self.workspace_id

        threshold_type = self.threshold_type

        threshold_value = self.threshold_value

        comparison_period: None | str | Unset
        if isinstance(self.comparison_period, Unset):
            comparison_period = UNSET
        elif isinstance(self.comparison_period, ComparisonPeriod):
            comparison_period = self.comparison_period.value
        else:
            comparison_period = self.comparison_period

        minimum_amount: None | str | Unset
        if isinstance(self.minimum_amount, Unset):
            minimum_amount = UNSET
        else:
            minimum_amount = self.minimum_amount

        provider_ids: list[str] | None | Unset
        if isinstance(self.provider_ids, Unset):
            provider_ids = UNSET
        elif isinstance(self.provider_ids, list):
            provider_ids = self.provider_ids

        else:
            provider_ids = self.provider_ids

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        days: int | None | Unset
        if isinstance(self.days, Unset):
            days = UNSET
        else:
            days = self.days

        condition: dict[str, Any] | None | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        elif isinstance(self.condition, CostAlertConditionRequest):
            condition = self.condition.to_dict()
        else:
            condition = self.condition

        group_by: dict[str, Any] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, ReportGroupingRequest):
            group_by = self.group_by.to_dict()
        else:
            group_by = self.group_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "thresholdType": threshold_type,
                "thresholdValue": threshold_value,
            }
        )
        if comparison_period is not UNSET:
            field_dict["comparisonPeriod"] = comparison_period
        if minimum_amount is not UNSET:
            field_dict["minimumAmount"] = minimum_amount
        if provider_ids is not UNSET:
            field_dict["providerIds"] = provider_ids
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if days is not UNSET:
            field_dict["days"] = days
        if condition is not UNSET:
            field_dict["condition"] = condition
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_condition_request import CostAlertConditionRequest
        from ..models.report_grouping_request import ReportGroupingRequest

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        threshold_type = d.pop("thresholdType")

        threshold_value = d.pop("thresholdValue")

        def _parse_comparison_period(data: object) -> ComparisonPeriod | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                comparison_period_type_0 = ComparisonPeriod(data)

                return comparison_period_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ComparisonPeriod | None | Unset, data)

        comparison_period = _parse_comparison_period(d.pop("comparisonPeriod", UNSET))

        def _parse_minimum_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        minimum_amount = _parse_minimum_amount(d.pop("minimumAmount", UNSET))

        def _parse_provider_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                provider_ids_type_0 = cast(list[str], data)

                return provider_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        provider_ids = _parse_provider_ids(d.pop("providerIds", UNSET))

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        days = _parse_days(d.pop("days", UNSET))

        def _parse_condition(data: object) -> CostAlertConditionRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                condition_type_0 = CostAlertConditionRequest.from_dict(data)

                return condition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostAlertConditionRequest | None | Unset, data)

        condition = _parse_condition(d.pop("condition", UNSET))

        def _parse_group_by(data: object) -> None | ReportGroupingRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                group_by_type_0 = ReportGroupingRequest.from_dict(data)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGroupingRequest | Unset, data)

        group_by = _parse_group_by(d.pop("groupBy", UNSET))

        preview_cost_alert_request = cls(
            workspace_id=workspace_id,
            threshold_type=threshold_type,
            threshold_value=threshold_value,
            comparison_period=comparison_period,
            minimum_amount=minimum_amount,
            provider_ids=provider_ids,
            filter_=filter_,
            days=days,
            condition=condition,
            group_by=group_by,
        )

        return preview_cost_alert_request
