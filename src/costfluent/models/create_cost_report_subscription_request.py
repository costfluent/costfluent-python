from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_report_subscription_block_request import (
        CostReportSubscriptionBlockRequest,
    )


T = TypeVar("T", bound="CreateCostReportSubscriptionRequest")


@_attrs_define
class CreateCostReportSubscriptionRequest:
    """
    Attributes:
        workspace_id (str):
        cost_report_id (str):
        name (str):
        schedule_type (str):
        app_ids (list[str]):
        delivery_hour (int | None | Unset):
        time_zone (None | str | Unset):
        day_of_week (None | str | Unset):
        day_of_month (int | None | Unset):
        week_of_month (None | str | Unset):
        blocks (list[CostReportSubscriptionBlockRequest] | None | Unset):
    """

    workspace_id: str
    cost_report_id: str
    name: str
    schedule_type: str
    app_ids: list[str]
    delivery_hour: int | None | Unset = UNSET
    time_zone: None | str | Unset = UNSET
    day_of_week: None | str | Unset = UNSET
    day_of_month: int | None | Unset = UNSET
    week_of_month: None | str | Unset = UNSET
    blocks: list[CostReportSubscriptionBlockRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        cost_report_id = self.cost_report_id

        name = self.name

        schedule_type = self.schedule_type

        app_ids = self.app_ids

        delivery_hour: int | None | Unset
        if isinstance(self.delivery_hour, Unset):
            delivery_hour = UNSET
        else:
            delivery_hour = self.delivery_hour

        time_zone: None | str | Unset
        if isinstance(self.time_zone, Unset):
            time_zone = UNSET
        else:
            time_zone = self.time_zone

        day_of_week: None | str | Unset
        if isinstance(self.day_of_week, Unset):
            day_of_week = UNSET
        else:
            day_of_week = self.day_of_week

        day_of_month: int | None | Unset
        if isinstance(self.day_of_month, Unset):
            day_of_month = UNSET
        else:
            day_of_month = self.day_of_month

        week_of_month: None | str | Unset
        if isinstance(self.week_of_month, Unset):
            week_of_month = UNSET
        else:
            week_of_month = self.week_of_month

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
                "workspaceId": workspace_id,
                "costReportId": cost_report_id,
                "name": name,
                "scheduleType": schedule_type,
                "appIds": app_ids,
            }
        )
        if delivery_hour is not UNSET:
            field_dict["deliveryHour"] = delivery_hour
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if day_of_week is not UNSET:
            field_dict["dayOfWeek"] = day_of_week
        if day_of_month is not UNSET:
            field_dict["dayOfMonth"] = day_of_month
        if week_of_month is not UNSET:
            field_dict["weekOfMonth"] = week_of_month
        if blocks is not UNSET:
            field_dict["blocks"] = blocks

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_subscription_block_request import (
            CostReportSubscriptionBlockRequest,
        )

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        cost_report_id = d.pop("costReportId")

        name = d.pop("name")

        schedule_type = d.pop("scheduleType")

        app_ids = cast(list[str], d.pop("appIds"))

        def _parse_delivery_hour(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        delivery_hour = _parse_delivery_hour(d.pop("deliveryHour", UNSET))

        def _parse_time_zone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_zone = _parse_time_zone(d.pop("timeZone", UNSET))

        def _parse_day_of_week(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        day_of_week = _parse_day_of_week(d.pop("dayOfWeek", UNSET))

        def _parse_day_of_month(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        day_of_month = _parse_day_of_month(d.pop("dayOfMonth", UNSET))

        def _parse_week_of_month(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        week_of_month = _parse_week_of_month(d.pop("weekOfMonth", UNSET))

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

        create_cost_report_subscription_request = cls(
            workspace_id=workspace_id,
            cost_report_id=cost_report_id,
            name=name,
            schedule_type=schedule_type,
            app_ids=app_ids,
            delivery_hour=delivery_hour,
            time_zone=time_zone,
            day_of_week=day_of_week,
            day_of_month=day_of_month,
            week_of_month=week_of_month,
            blocks=blocks,
        )

        return create_cost_report_subscription_request
