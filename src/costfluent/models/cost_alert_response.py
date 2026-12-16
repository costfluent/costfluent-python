from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_alert_condition_response import CostAlertConditionResponse
    from ..models.cost_report_subscription_block_response import (
        CostReportSubscriptionBlockResponse,
    )
    from ..models.report_grouping_response import ReportGroupingResponse
    from ..models.unit_cost_label_condition_response import (
        UnitCostLabelConditionResponse,
    )


T = TypeVar("T", bound="CostAlertResponse")


@_attrs_define
class CostAlertResponse:
    """
    Attributes:
        id (str):
        name (str):
        restricted (bool):
        threshold_type (str):
        threshold_value (str):
        app_ids (list[str]):
        evaluation_frequency_minutes (int):
        status (str):
        created_at (datetime.datetime):
        unit_cost_label_filter (list[UnitCostLabelConditionResponse]):
        unit_cost_scale (int):
        provider_ids (list[str] | None | Unset):
        filter_ (None | str | Unset):
        comparison_period (None | str | Unset):
        minimum_amount (None | str | Unset):
        last_evaluated_at (datetime.datetime | None | Unset):
        updated_at (datetime.datetime | None | Unset):
        unit_cost_metric_id (None | str | Unset):
        saved_filter_id (None | str | Unset):
        condition (CostAlertConditionResponse | None | Unset):
        group_by (None | ReportGroupingResponse | Unset):
        severity (None | str | Unset):
        archived_at (datetime.datetime | None | Unset):
        amount (None | str | Unset):
        blocks (list[CostReportSubscriptionBlockResponse] | None | Unset):
    """

    id: str
    name: str
    restricted: bool
    threshold_type: str
    threshold_value: str
    app_ids: list[str]
    evaluation_frequency_minutes: int
    status: str
    created_at: datetime.datetime
    unit_cost_label_filter: list[UnitCostLabelConditionResponse]
    unit_cost_scale: int
    provider_ids: list[str] | None | Unset = UNSET
    filter_: None | str | Unset = UNSET
    comparison_period: None | str | Unset = UNSET
    minimum_amount: None | str | Unset = UNSET
    last_evaluated_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    unit_cost_metric_id: None | str | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET
    condition: CostAlertConditionResponse | None | Unset = UNSET
    group_by: None | ReportGroupingResponse | Unset = UNSET
    severity: None | str | Unset = UNSET
    archived_at: datetime.datetime | None | Unset = UNSET
    amount: None | str | Unset = UNSET
    blocks: list[CostReportSubscriptionBlockResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_alert_condition_response import CostAlertConditionResponse
        from ..models.report_grouping_response import ReportGroupingResponse

        id = self.id

        name = self.name

        restricted = self.restricted

        threshold_type = self.threshold_type

        threshold_value = self.threshold_value

        app_ids = self.app_ids

        evaluation_frequency_minutes = self.evaluation_frequency_minutes

        status = self.status

        created_at = self.created_at.isoformat()

        unit_cost_label_filter = []
        for unit_cost_label_filter_item_data in self.unit_cost_label_filter:
            unit_cost_label_filter_item = unit_cost_label_filter_item_data.to_dict()
            unit_cost_label_filter.append(unit_cost_label_filter_item)

        unit_cost_scale = self.unit_cost_scale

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

        comparison_period: None | str | Unset
        if isinstance(self.comparison_period, Unset):
            comparison_period = UNSET
        else:
            comparison_period = self.comparison_period

        minimum_amount: None | str | Unset
        if isinstance(self.minimum_amount, Unset):
            minimum_amount = UNSET
        else:
            minimum_amount = self.minimum_amount

        last_evaluated_at: None | str | Unset
        if isinstance(self.last_evaluated_at, Unset):
            last_evaluated_at = UNSET
        elif isinstance(self.last_evaluated_at, datetime.datetime):
            last_evaluated_at = self.last_evaluated_at.isoformat()
        else:
            last_evaluated_at = self.last_evaluated_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        unit_cost_metric_id: None | str | Unset
        if isinstance(self.unit_cost_metric_id, Unset):
            unit_cost_metric_id = UNSET
        else:
            unit_cost_metric_id = self.unit_cost_metric_id

        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        condition: dict[str, Any] | None | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        elif isinstance(self.condition, CostAlertConditionResponse):
            condition = self.condition.to_dict()
        else:
            condition = self.condition

        group_by: dict[str, Any] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, ReportGroupingResponse):
            group_by = self.group_by.to_dict()
        else:
            group_by = self.group_by

        severity: None | str | Unset
        if isinstance(self.severity, Unset):
            severity = UNSET
        else:
            severity = self.severity

        archived_at: None | str | Unset
        if isinstance(self.archived_at, Unset):
            archived_at = UNSET
        elif isinstance(self.archived_at, datetime.datetime):
            archived_at = self.archived_at.isoformat()
        else:
            archived_at = self.archived_at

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

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "restricted": restricted,
                "thresholdType": threshold_type,
                "thresholdValue": threshold_value,
                "appIds": app_ids,
                "evaluationFrequencyMinutes": evaluation_frequency_minutes,
                "status": status,
                "createdAt": created_at,
                "unitCostLabelFilter": unit_cost_label_filter,
                "unitCostScale": unit_cost_scale,
            }
        )
        if provider_ids is not UNSET:
            field_dict["providerIds"] = provider_ids
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if comparison_period is not UNSET:
            field_dict["comparisonPeriod"] = comparison_period
        if minimum_amount is not UNSET:
            field_dict["minimumAmount"] = minimum_amount
        if last_evaluated_at is not UNSET:
            field_dict["lastEvaluatedAt"] = last_evaluated_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if unit_cost_metric_id is not UNSET:
            field_dict["unitCostMetricId"] = unit_cost_metric_id
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id
        if condition is not UNSET:
            field_dict["condition"] = condition
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if severity is not UNSET:
            field_dict["severity"] = severity
        if archived_at is not UNSET:
            field_dict["archivedAt"] = archived_at
        if amount is not UNSET:
            field_dict["amount"] = amount
        if blocks is not UNSET:
            field_dict["blocks"] = blocks

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_condition_response import CostAlertConditionResponse
        from ..models.cost_report_subscription_block_response import (
            CostReportSubscriptionBlockResponse,
        )
        from ..models.report_grouping_response import ReportGroupingResponse
        from ..models.unit_cost_label_condition_response import (
            UnitCostLabelConditionResponse,
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        restricted = d.pop("restricted")

        threshold_type = d.pop("thresholdType")

        threshold_value = d.pop("thresholdValue")

        app_ids = cast(list[str], d.pop("appIds"))

        evaluation_frequency_minutes = d.pop("evaluationFrequencyMinutes")

        status = d.pop("status")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        unit_cost_label_filter = []
        _unit_cost_label_filter = d.pop("unitCostLabelFilter")
        for unit_cost_label_filter_item_data in _unit_cost_label_filter:
            unit_cost_label_filter_item = UnitCostLabelConditionResponse.from_dict(
                unit_cost_label_filter_item_data
            )

            unit_cost_label_filter.append(unit_cost_label_filter_item)

        unit_cost_scale = d.pop("unitCostScale")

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

        def _parse_comparison_period(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comparison_period = _parse_comparison_period(d.pop("comparisonPeriod", UNSET))

        def _parse_minimum_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        minimum_amount = _parse_minimum_amount(d.pop("minimumAmount", UNSET))

        def _parse_last_evaluated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_evaluated_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_evaluated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_evaluated_at = _parse_last_evaluated_at(d.pop("lastEvaluatedAt", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

        def _parse_unit_cost_metric_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_cost_metric_id = _parse_unit_cost_metric_id(
            d.pop("unitCostMetricId", UNSET)
        )

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        def _parse_condition(data: object) -> CostAlertConditionResponse | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                condition_type_0 = CostAlertConditionResponse.from_dict(data)

                return condition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostAlertConditionResponse | None | Unset, data)

        condition = _parse_condition(d.pop("condition", UNSET))

        def _parse_group_by(data: object) -> None | ReportGroupingResponse | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                group_by_type_0 = ReportGroupingResponse.from_dict(data)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGroupingResponse | Unset, data)

        group_by = _parse_group_by(d.pop("groupBy", UNSET))

        def _parse_severity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        severity = _parse_severity(d.pop("severity", UNSET))

        def _parse_archived_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                archived_at_type_0 = datetime.datetime.fromisoformat(data)

                return archived_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        archived_at = _parse_archived_at(d.pop("archivedAt", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_blocks(
            data: object,
        ) -> list[CostReportSubscriptionBlockResponse] | None | Unset:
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
                    blocks_type_0_item = CostReportSubscriptionBlockResponse.from_dict(
                        blocks_type_0_item_data
                    )

                    blocks_type_0.append(blocks_type_0_item)

                return blocks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CostReportSubscriptionBlockResponse] | None | Unset, data)

        blocks = _parse_blocks(d.pop("blocks", UNSET))

        cost_alert_response = cls(
            id=id,
            name=name,
            restricted=restricted,
            threshold_type=threshold_type,
            threshold_value=threshold_value,
            app_ids=app_ids,
            evaluation_frequency_minutes=evaluation_frequency_minutes,
            status=status,
            created_at=created_at,
            unit_cost_label_filter=unit_cost_label_filter,
            unit_cost_scale=unit_cost_scale,
            provider_ids=provider_ids,
            filter_=filter_,
            comparison_period=comparison_period,
            minimum_amount=minimum_amount,
            last_evaluated_at=last_evaluated_at,
            updated_at=updated_at,
            unit_cost_metric_id=unit_cost_metric_id,
            saved_filter_id=saved_filter_id,
            condition=condition,
            group_by=group_by,
            severity=severity,
            archived_at=archived_at,
            amount=amount,
            blocks=blocks,
        )

        return cost_alert_response
