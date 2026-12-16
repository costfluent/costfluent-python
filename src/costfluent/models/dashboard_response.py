from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_context_response_model import DashboardContextResponseModel
    from ..models.widget_response import WidgetResponse


T = TypeVar("T", bound="DashboardResponse")


@_attrs_define
class DashboardResponse:
    """
    Attributes:
        id (str):
        title (str):
        is_default (bool):
        restricted (bool):
        date_interval (str):
        date_bin (str):
        tags (list[str]):
        context (DashboardContextResponseModel):
        widgets (list[WidgetResponse]):
        created_at (datetime.datetime):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        saved_filter_id (None | str | Unset):
        description (None | str | Unset):
        owner_id (None | str | Unset):
    """

    id: str
    title: str
    is_default: bool
    restricted: bool
    date_interval: str
    date_bin: str
    tags: list[str]
    context: DashboardContextResponseModel
    widgets: list[WidgetResponse]
    created_at: datetime.datetime
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    owner_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        is_default = self.is_default

        restricted = self.restricted

        date_interval = self.date_interval

        date_bin = self.date_bin

        tags = self.tags

        context = self.context.to_dict()

        widgets = []
        for widgets_item_data in self.widgets:
            widgets_item = widgets_item_data.to_dict()
            widgets.append(widgets_item)

        created_at = self.created_at.isoformat()

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        owner_id: None | str | Unset
        if isinstance(self.owner_id, Unset):
            owner_id = UNSET
        else:
            owner_id = self.owner_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "title": title,
                "isDefault": is_default,
                "restricted": restricted,
                "dateInterval": date_interval,
                "dateBin": date_bin,
                "tags": tags,
                "context": context,
                "widgets": widgets,
                "createdAt": created_at,
            }
        )
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id
        if description is not UNSET:
            field_dict["description"] = description
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dashboard_context_response_model import (
            DashboardContextResponseModel,
        )
        from ..models.widget_response import WidgetResponse

        d = dict(src_dict)
        id = d.pop("id")

        title = d.pop("title")

        is_default = d.pop("isDefault")

        restricted = d.pop("restricted")

        date_interval = d.pop("dateInterval")

        date_bin = d.pop("dateBin")

        tags = cast(list[str], d.pop("tags"))

        context = DashboardContextResponseModel.from_dict(d.pop("context"))

        widgets = []
        _widgets = d.pop("widgets")
        for widgets_item_data in _widgets:
            widgets_item = WidgetResponse.from_dict(widgets_item_data)

            widgets.append(widgets_item)

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))

        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_owner_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_id = _parse_owner_id(d.pop("ownerId", UNSET))

        dashboard_response = cls(
            id=id,
            title=title,
            is_default=is_default,
            restricted=restricted,
            date_interval=date_interval,
            date_bin=date_bin,
            tags=tags,
            context=context,
            widgets=widgets,
            created_at=created_at,
            start_date=start_date,
            end_date=end_date,
            saved_filter_id=saved_filter_id,
            description=description,
            owner_id=owner_id,
        )

        return dashboard_response
