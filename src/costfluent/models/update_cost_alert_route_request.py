from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.comparison_period import ComparisonPeriod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_alert_condition_request import CostAlertConditionRequest
    from ..models.cost_report_subscription_block_request import (
        CostReportSubscriptionBlockRequest,
    )
    from ..models.report_grouping_request import ReportGroupingRequest
    from ..models.unit_cost_label_condition_request import UnitCostLabelConditionRequest


T = TypeVar("T", bound="UpdateCostAlertRouteRequest")


@_attrs_define
class UpdateCostAlertRouteRequest:
    """
    Attributes:
        name (None | str | Unset):
        threshold_type (None | str | Unset):
        threshold_value (None | str | Unset):
        comparison_period (ComparisonPeriod | None | Unset):
        clear_comparison_period (bool | Unset):
        minimum_amount (None | str | Unset):
        clear_minimum_amount (bool | Unset):
        provider_ids (list[str] | None | Unset):
        filter_ (None | str | Unset):
        clear_filter (bool | Unset):
        app_ids (list[str] | None | Unset):
        evaluation_frequency_minutes (int | None | Unset):
        condition (CostAlertConditionRequest | None | Unset):
        group_by (None | ReportGroupingRequest | Unset):
        clear_group_by (bool | None | Unset):
        severity (None | str | Unset):
        unit_cost_metric_id (None | str | Unset):
        unit_cost_label_filter (list[UnitCostLabelConditionRequest] | None | Unset):
        unit_cost_scale (int | None | Unset):
        amount (None | str | Unset):
        blocks (list[CostReportSubscriptionBlockRequest] | None | Unset):
        saved_filter_id (None | str | Unset):
        clear_saved_filter (bool | None | Unset):
    """

    name: None | str | Unset = UNSET
    threshold_type: None | str | Unset = UNSET
    threshold_value: None | str | Unset = UNSET
    comparison_period: ComparisonPeriod | None | Unset = UNSET
    clear_comparison_period: bool | Unset = UNSET
    minimum_amount: None | str | Unset = UNSET
    clear_minimum_amount: bool | Unset = UNSET
    provider_ids: list[str] | None | Unset = UNSET
    filter_: None | str | Unset = UNSET
    clear_filter: bool | Unset = UNSET
    app_ids: list[str] | None | Unset = UNSET
    evaluation_frequency_minutes: int | None | Unset = UNSET
    condition: CostAlertConditionRequest | None | Unset = UNSET
    group_by: None | ReportGroupingRequest | Unset = UNSET
    clear_group_by: bool | None | Unset = UNSET
    severity: None | str | Unset = UNSET
    unit_cost_metric_id: None | str | Unset = UNSET
    unit_cost_label_filter: list[UnitCostLabelConditionRequest] | None | Unset = UNSET
    unit_cost_scale: int | None | Unset = UNSET
    amount: None | str | Unset = UNSET
    blocks: list[CostReportSubscriptionBlockRequest] | None | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET
    clear_saved_filter: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_alert_condition_request import CostAlertConditionRequest
        from ..models.report_grouping_request import ReportGroupingRequest

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        threshold_type: None | str | Unset
        if isinstance(self.threshold_type, Unset):
            threshold_type = UNSET
        else:
            threshold_type = self.threshold_type

        threshold_value: None | str | Unset
        if isinstance(self.threshold_value, Unset):
            threshold_value = UNSET
        else:
            threshold_value = self.threshold_value

        comparison_period: None | str | Unset
        if isinstance(self.comparison_period, Unset):
            comparison_period = UNSET
        elif isinstance(self.comparison_period, ComparisonPeriod):
            comparison_period = self.comparison_period.value
        else:
            comparison_period = self.comparison_period

        clear_comparison_period = self.clear_comparison_period

        minimum_amount: None | str | Unset
        if isinstance(self.minimum_amount, Unset):
            minimum_amount = UNSET
        else:
            minimum_amount = self.minimum_amount

        clear_minimum_amount = self.clear_minimum_amount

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

        clear_filter = self.clear_filter

        app_ids: list[str] | None | Unset
        if isinstance(self.app_ids, Unset):
            app_ids = UNSET
        elif isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

        evaluation_frequency_minutes: int | None | Unset
        if isinstance(self.evaluation_frequency_minutes, Unset):
            evaluation_frequency_minutes = UNSET
        else:
            evaluation_frequency_minutes = self.evaluation_frequency_minutes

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

        clear_group_by: bool | None | Unset
        if isinstance(self.clear_group_by, Unset):
            clear_group_by = UNSET
        else:
            clear_group_by = self.clear_group_by

        severity: None | str | Unset
        if isinstance(self.severity, Unset):
            severity = UNSET
        else:
            severity = self.severity

        unit_cost_metric_id: None | str | Unset
        if isinstance(self.unit_cost_metric_id, Unset):
            unit_cost_metric_id = UNSET
        else:
            unit_cost_metric_id = self.unit_cost_metric_id

        unit_cost_label_filter: list[dict[str, Any]] | None | Unset
        if isinstance(self.unit_cost_label_filter, Unset):
            unit_cost_label_filter = UNSET
        elif isinstance(self.unit_cost_label_filter, list):
            unit_cost_label_filter = []
            for unit_cost_label_filter_type_0_item_data in self.unit_cost_label_filter:
                unit_cost_label_filter_type_0_item = (
                    unit_cost_label_filter_type_0_item_data.to_dict()
                )
                unit_cost_label_filter.append(unit_cost_label_filter_type_0_item)

        else:
            unit_cost_label_filter = self.unit_cost_label_filter

        unit_cost_scale: int | None | Unset
        if isinstance(self.unit_cost_scale, Unset):
            unit_cost_scale = UNSET
        else:
            unit_cost_scale = self.unit_cost_scale

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        blocks: list[dict[str, Any]] | None | Unset
        if isinstance(self.blocks, Unset):
            blocks = UNSET
        elif isinstance(self.blocks, list):
            blocks = []
            for blocks_type_0_item_data in self.blocks:
                blocks_type_0_item = blocks_type_0_item_data.to_dict()
                blocks.append(blocks_type_0_item)

        else:
            blocks = self.blocks

        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        clear_saved_filter: bool | None | Unset
        if isinstance(self.clear_saved_filter, Unset):
            clear_saved_filter = UNSET
        else:
            clear_saved_filter = self.clear_saved_filter

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if threshold_type is not UNSET:
            field_dict["thresholdType"] = threshold_type
        if threshold_value is not UNSET:
            field_dict["thresholdValue"] = threshold_value
        if comparison_period is not UNSET:
            field_dict["comparisonPeriod"] = comparison_period
        if clear_comparison_period is not UNSET:
            field_dict["clearComparisonPeriod"] = clear_comparison_period
        if minimum_amount is not UNSET:
            field_dict["minimumAmount"] = minimum_amount
        if clear_minimum_amount is not UNSET:
            field_dict["clearMinimumAmount"] = clear_minimum_amount
        if provider_ids is not UNSET:
            field_dict["providerIds"] = provider_ids
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if clear_filter is not UNSET:
            field_dict["clearFilter"] = clear_filter
        if app_ids is not UNSET:
            field_dict["appIds"] = app_ids
        if evaluation_frequency_minutes is not UNSET:
            field_dict["evaluationFrequencyMinutes"] = evaluation_frequency_minutes
        if condition is not UNSET:
            field_dict["condition"] = condition
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if clear_group_by is not UNSET:
            field_dict["clearGroupBy"] = clear_group_by
        if severity is not UNSET:
            field_dict["severity"] = severity
        if unit_cost_metric_id is not UNSET:
            field_dict["unitCostMetricId"] = unit_cost_metric_id
        if unit_cost_label_filter is not UNSET:
            field_dict["unitCostLabelFilter"] = unit_cost_label_filter
        if unit_cost_scale is not UNSET:
            field_dict["unitCostScale"] = unit_cost_scale
        if amount is not UNSET:
            field_dict["amount"] = amount
        if blocks is not UNSET:
            field_dict["blocks"] = blocks
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id
        if clear_saved_filter is not UNSET:
            field_dict["clearSavedFilter"] = clear_saved_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_condition_request import CostAlertConditionRequest
        from ..models.cost_report_subscription_block_request import (
            CostReportSubscriptionBlockRequest,
        )
        from ..models.report_grouping_request import ReportGroupingRequest
        from ..models.unit_cost_label_condition_request import (
            UnitCostLabelConditionRequest,
        )

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_threshold_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        threshold_type = _parse_threshold_type(d.pop("thresholdType", UNSET))

        def _parse_threshold_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        threshold_value = _parse_threshold_value(d.pop("thresholdValue", UNSET))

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

        clear_comparison_period = d.pop("clearComparisonPeriod", UNSET)

        def _parse_minimum_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        minimum_amount = _parse_minimum_amount(d.pop("minimumAmount", UNSET))

        clear_minimum_amount = d.pop("clearMinimumAmount", UNSET)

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

        clear_filter = d.pop("clearFilter", UNSET)

        def _parse_app_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                app_ids_type_0 = cast(list[str], data)

                return app_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        app_ids = _parse_app_ids(d.pop("appIds", UNSET))

        def _parse_evaluation_frequency_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        evaluation_frequency_minutes = _parse_evaluation_frequency_minutes(
            d.pop("evaluationFrequencyMinutes", UNSET)
        )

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

        def _parse_clear_group_by(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        clear_group_by = _parse_clear_group_by(d.pop("clearGroupBy", UNSET))

        def _parse_severity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        severity = _parse_severity(d.pop("severity", UNSET))

        def _parse_unit_cost_metric_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_cost_metric_id = _parse_unit_cost_metric_id(
            d.pop("unitCostMetricId", UNSET)
        )

        def _parse_unit_cost_label_filter(
            data: object,
        ) -> list[UnitCostLabelConditionRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unit_cost_label_filter_type_0 = []
                _unit_cost_label_filter_type_0 = data
                for (
                    unit_cost_label_filter_type_0_item_data
                ) in _unit_cost_label_filter_type_0:
                    unit_cost_label_filter_type_0_item = (
                        UnitCostLabelConditionRequest.from_dict(
                            unit_cost_label_filter_type_0_item_data
                        )
                    )

                    unit_cost_label_filter_type_0.append(
                        unit_cost_label_filter_type_0_item
                    )

                return unit_cost_label_filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UnitCostLabelConditionRequest] | None | Unset, data)

        unit_cost_label_filter = _parse_unit_cost_label_filter(
            d.pop("unitCostLabelFilter", UNSET)
        )

        def _parse_unit_cost_scale(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unit_cost_scale = _parse_unit_cost_scale(d.pop("unitCostScale", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_blocks(
            data: object,
        ) -> list[CostReportSubscriptionBlockRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                blocks_type_0 = []
                _blocks_type_0 = data
                for blocks_type_0_item_data in _blocks_type_0:
                    blocks_type_0_item = CostReportSubscriptionBlockRequest.from_dict(
                        blocks_type_0_item_data
                    )

                    blocks_type_0.append(blocks_type_0_item)

                return blocks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CostReportSubscriptionBlockRequest] | None | Unset, data)

        blocks = _parse_blocks(d.pop("blocks", UNSET))

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        def _parse_clear_saved_filter(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        clear_saved_filter = _parse_clear_saved_filter(d.pop("clearSavedFilter", UNSET))

        update_cost_alert_route_request = cls(
            name=name,
            threshold_type=threshold_type,
            threshold_value=threshold_value,
            comparison_period=comparison_period,
            clear_comparison_period=clear_comparison_period,
            minimum_amount=minimum_amount,
            clear_minimum_amount=clear_minimum_amount,
            provider_ids=provider_ids,
            filter_=filter_,
            clear_filter=clear_filter,
            app_ids=app_ids,
            evaluation_frequency_minutes=evaluation_frequency_minutes,
            condition=condition,
            group_by=group_by,
            clear_group_by=clear_group_by,
            severity=severity,
            unit_cost_metric_id=unit_cost_metric_id,
            unit_cost_label_filter=unit_cost_label_filter,
            unit_cost_scale=unit_cost_scale,
            amount=amount,
            blocks=blocks,
            saved_filter_id=saved_filter_id,
            clear_saved_filter=clear_saved_filter,
        )

        return update_cost_alert_route_request
