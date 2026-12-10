from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_report_subscription_block_request import (
        CostReportSubscriptionBlockRequest,
    )


T = TypeVar("T", bound="PreviewCostReportSubscriptionRequest")


@_attrs_define
class PreviewCostReportSubscriptionRequest:
    """
    Attributes:
        cost_report_id (str):
        schedule_type (str):
        app_key (None | str | Unset):
        name (None | str | Unset):
        time_zone (None | str | Unset):
        language (None | str | Unset):
        blocks (list[CostReportSubscriptionBlockRequest] | None | Unset):
    """

    cost_report_id: str
    schedule_type: str
    app_key: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    time_zone: None | str | Unset = UNSET
    language: None | str | Unset = UNSET
    blocks: list[CostReportSubscriptionBlockRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cost_report_id = self.cost_report_id

        schedule_type = self.schedule_type

        app_key: None | str | Unset
        if isinstance(self.app_key, Unset):
            app_key = UNSET
        else:
            app_key = self.app_key

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        time_zone: None | str | Unset
        if isinstance(self.time_zone, Unset):
            time_zone = UNSET
        else:
            time_zone = self.time_zone

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        else:
            language = self.language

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
                "costReportId": cost_report_id,
                "scheduleType": schedule_type,
            }
        )
        if app_key is not UNSET:
            field_dict["appKey"] = app_key
        if name is not UNSET:
            field_dict["name"] = name
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if language is not UNSET:
            field_dict["language"] = language
        if blocks is not UNSET:
            field_dict["blocks"] = blocks

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_subscription_block_request import (
            CostReportSubscriptionBlockRequest,
        )

        d = dict(src_dict)
        cost_report_id = d.pop("costReportId")

        schedule_type = d.pop("scheduleType")

        def _parse_app_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        app_key = _parse_app_key(d.pop("appKey", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_time_zone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_zone = _parse_time_zone(d.pop("timeZone", UNSET))

        def _parse_language(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        language = _parse_language(d.pop("language", UNSET))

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

        preview_cost_report_subscription_request = cls(
            cost_report_id=cost_report_id,
            schedule_type=schedule_type,
            app_key=app_key,
            name=name,
            time_zone=time_zone,
            language=language,
            blocks=blocks,
        )

        return preview_cost_report_subscription_request
