from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_alert_request import BudgetAlertRequest
    from ..models.budget_line_request import BudgetLineRequest
    from ..models.budget_period_request import BudgetPeriodRequest
    from ..models.budget_split_request import BudgetSplitRequest


T = TypeVar("T", bound="UpdateBudgetRequest")


@_attrs_define
class UpdateBudgetRequest:
    """
    Attributes:
        name (None | str | Unset):
        amount (None | str | Unset):
        periods (list[BudgetPeriodRequest] | None | Unset):
        segment_id (None | str | Unset):
        clear_segment (bool | Unset):
        cost_report_id (None | str | Unset):
        clear_cost_report (bool | Unset):
        app_ids (list[str] | None | Unset):
        usage_unit (None | str | Unset):
        cost_amount (None | str | Unset):
        alerts (list[BudgetAlertRequest] | None | Unset):
        split (BudgetSplitRequest | None | Unset):
        lines (list[BudgetLineRequest] | None | Unset):
        clear_split (bool | None | Unset):
        carry_on (bool | None | Unset):
    """

    name: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET
    periods: list[BudgetPeriodRequest] | None | Unset = UNSET
    segment_id: None | str | Unset = UNSET
    clear_segment: bool | Unset = UNSET
    cost_report_id: None | str | Unset = UNSET
    clear_cost_report: bool | Unset = UNSET
    app_ids: list[str] | None | Unset = UNSET
    usage_unit: None | str | Unset = UNSET
    cost_amount: None | str | Unset = UNSET
    alerts: list[BudgetAlertRequest] | None | Unset = UNSET
    split: BudgetSplitRequest | None | Unset = UNSET
    lines: list[BudgetLineRequest] | None | Unset = UNSET
    clear_split: bool | None | Unset = UNSET
    carry_on: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_split_request import BudgetSplitRequest

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        periods: list[dict[str, Any]] | None | Unset
        if isinstance(self.periods, Unset):
            periods = UNSET
        elif isinstance(self.periods, list):
            periods = []
            for periods_type_0_item_data in self.periods:
                periods_type_0_item = periods_type_0_item_data.to_dict()
                periods.append(periods_type_0_item)

        else:
            periods = self.periods

        segment_id: None | str | Unset
        if isinstance(self.segment_id, Unset):
            segment_id = UNSET
        else:
            segment_id = self.segment_id

        clear_segment = self.clear_segment

        cost_report_id: None | str | Unset
        if isinstance(self.cost_report_id, Unset):
            cost_report_id = UNSET
        else:
            cost_report_id = self.cost_report_id

        clear_cost_report = self.clear_cost_report

        app_ids: list[str] | None | Unset
        if isinstance(self.app_ids, Unset):
            app_ids = UNSET
        elif isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

        usage_unit: None | str | Unset
        if isinstance(self.usage_unit, Unset):
            usage_unit = UNSET
        else:
            usage_unit = self.usage_unit

        cost_amount: None | str | Unset
        if isinstance(self.cost_amount, Unset):
            cost_amount = UNSET
        else:
            cost_amount = self.cost_amount

        alerts: list[dict[str, Any]] | None | Unset
        if isinstance(self.alerts, Unset):
            alerts = UNSET
        elif isinstance(self.alerts, list):
            alerts = []
            for alerts_type_0_item_data in self.alerts:
                alerts_type_0_item = alerts_type_0_item_data.to_dict()
                alerts.append(alerts_type_0_item)

        else:
            alerts = self.alerts

        split: dict[str, Any] | None | Unset
        if isinstance(self.split, Unset):
            split = UNSET
        elif isinstance(self.split, BudgetSplitRequest):
            split = self.split.to_dict()
        else:
            split = self.split

        lines: list[dict[str, Any]] | None | Unset
        if isinstance(self.lines, Unset):
            lines = UNSET
        elif isinstance(self.lines, list):
            lines = []
            for lines_type_0_item_data in self.lines:
                lines_type_0_item = lines_type_0_item_data.to_dict()
                lines.append(lines_type_0_item)

        else:
            lines = self.lines

        clear_split: bool | None | Unset
        if isinstance(self.clear_split, Unset):
            clear_split = UNSET
        else:
            clear_split = self.clear_split

        carry_on: bool | None | Unset
        if isinstance(self.carry_on, Unset):
            carry_on = UNSET
        else:
            carry_on = self.carry_on

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if amount is not UNSET:
            field_dict["amount"] = amount
        if periods is not UNSET:
            field_dict["periods"] = periods
        if segment_id is not UNSET:
            field_dict["segmentId"] = segment_id
        if clear_segment is not UNSET:
            field_dict["clearSegment"] = clear_segment
        if cost_report_id is not UNSET:
            field_dict["costReportId"] = cost_report_id
        if clear_cost_report is not UNSET:
            field_dict["clearCostReport"] = clear_cost_report
        if app_ids is not UNSET:
            field_dict["appIds"] = app_ids
        if usage_unit is not UNSET:
            field_dict["usageUnit"] = usage_unit
        if cost_amount is not UNSET:
            field_dict["costAmount"] = cost_amount
        if alerts is not UNSET:
            field_dict["alerts"] = alerts
        if split is not UNSET:
            field_dict["split"] = split
        if lines is not UNSET:
            field_dict["lines"] = lines
        if clear_split is not UNSET:
            field_dict["clearSplit"] = clear_split
        if carry_on is not UNSET:
            field_dict["carryOn"] = carry_on

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_alert_request import BudgetAlertRequest
        from ..models.budget_line_request import BudgetLineRequest
        from ..models.budget_period_request import BudgetPeriodRequest
        from ..models.budget_split_request import BudgetSplitRequest

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_periods(data: object) -> list[BudgetPeriodRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                periods_type_0 = []
                _periods_type_0 = data
                for periods_type_0_item_data in _periods_type_0:
                    periods_type_0_item = BudgetPeriodRequest.from_dict(
                        periods_type_0_item_data
                    )

                    periods_type_0.append(periods_type_0_item)

                return periods_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetPeriodRequest] | None | Unset, data)

        periods = _parse_periods(d.pop("periods", UNSET))

        def _parse_segment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        segment_id = _parse_segment_id(d.pop("segmentId", UNSET))

        clear_segment = d.pop("clearSegment", UNSET)

        def _parse_cost_report_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_report_id = _parse_cost_report_id(d.pop("costReportId", UNSET))

        clear_cost_report = d.pop("clearCostReport", UNSET)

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

        def _parse_usage_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        usage_unit = _parse_usage_unit(d.pop("usageUnit", UNSET))

        def _parse_cost_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_amount = _parse_cost_amount(d.pop("costAmount", UNSET))

        def _parse_alerts(data: object) -> list[BudgetAlertRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                alerts_type_0 = []
                _alerts_type_0 = data
                for alerts_type_0_item_data in _alerts_type_0:
                    alerts_type_0_item = BudgetAlertRequest.from_dict(
                        alerts_type_0_item_data
                    )

                    alerts_type_0.append(alerts_type_0_item)

                return alerts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetAlertRequest] | None | Unset, data)

        alerts = _parse_alerts(d.pop("alerts", UNSET))

        def _parse_split(data: object) -> BudgetSplitRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                split_type_0 = BudgetSplitRequest.from_dict(data)

                return split_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BudgetSplitRequest | None | Unset, data)

        split = _parse_split(d.pop("split", UNSET))

        def _parse_lines(data: object) -> list[BudgetLineRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lines_type_0 = []
                _lines_type_0 = data
                for lines_type_0_item_data in _lines_type_0:
                    lines_type_0_item = BudgetLineRequest.from_dict(
                        lines_type_0_item_data
                    )

                    lines_type_0.append(lines_type_0_item)

                return lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetLineRequest] | None | Unset, data)

        lines = _parse_lines(d.pop("lines", UNSET))

        def _parse_clear_split(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        clear_split = _parse_clear_split(d.pop("clearSplit", UNSET))

        def _parse_carry_on(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        carry_on = _parse_carry_on(d.pop("carryOn", UNSET))

        update_budget_request = cls(
            name=name,
            amount=amount,
            periods=periods,
            segment_id=segment_id,
            clear_segment=clear_segment,
            cost_report_id=cost_report_id,
            clear_cost_report=clear_cost_report,
            app_ids=app_ids,
            usage_unit=usage_unit,
            cost_amount=cost_amount,
            alerts=alerts,
            split=split,
            lines=lines,
            clear_split=clear_split,
            carry_on=carry_on,
        )

        return update_budget_request
