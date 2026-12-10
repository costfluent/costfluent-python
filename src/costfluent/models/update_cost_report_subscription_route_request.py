from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_report_subscription_block_request import (
        CostReportSubscriptionBlockRequest,
    )


T = TypeVar("T", bound="UpdateCostReportSubscriptionRouteRequest")


@_attrs_define
class UpdateCostReportSubscriptionRouteRequest:
    """
    Attributes:
        workspace_id (str):
        name (None | str | Unset):
        schedule_type (None | str | Unset):
        delivery_hour (int | None | Unset):
        time_zone (None | str | Unset):
        app_ids (list[str] | None | Unset):
        day_of_week (None | str | Unset):
        day_of_month (int | None | Unset):
        week_of_month (None | str | Unset):
        blocks (list[CostReportSubscriptionBlockRequest] | None | Unset):
    """

    workspace_id: str
    name: None | str | Unset = UNSET
    schedule_type: None | str | Unset = UNSET
    delivery_hour: int | None | Unset = UNSET
    time_zone: None | str | Unset = UNSET
    app_ids: list[str] | None | Unset = UNSET
    day_of_week: None | str | Unset = UNSET
    day_of_month: int | None | Unset = UNSET
    week_of_month: None | str | Unset = UNSET
    blocks: list[CostReportSubscriptionBlockRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        schedule_type: None | str | Unset
        if isinstance(self.schedule_type, Unset):
            schedule_type = UNSET
        else:
            schedule_type = self.schedule_type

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

        app_ids: list[str] | None | Unset
        if isinstance(self.app_ids, Unset):
            app_ids = UNSET
        elif isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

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
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if schedule_type is not UNSET:
            field_dict["scheduleType"] = schedule_type
        if delivery_hour is not UNSET:
            field_dict["deliveryHour"] = delivery_hour
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if app_ids is not UNSET:
            field_dict["appIds"] = app_ids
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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_schedule_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule_type = _parse_schedule_type(d.pop("scheduleType", UNSET))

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

        update_cost_report_subscription_route_request = cls(
            workspace_id=workspace_id,
            name=name,
            schedule_type=schedule_type,
            delivery_hour=delivery_hour,
            time_zone=time_zone,
            app_ids=app_ids,
            day_of_week=day_of_week,
            day_of_month=day_of_month,
            week_of_month=week_of_month,
            blocks=blocks,
        )

        return update_cost_report_subscription_route_request
