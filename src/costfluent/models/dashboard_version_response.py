from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DashboardVersionResponse")


@_attrs_define
class DashboardVersionResponse:
    """
    Attributes:
        id (str):
        saved_at (datetime.datetime):
        title (str):
        widget_count (int):
        name (None | str | Unset):
        author_name (None | str | Unset):
    """

    id: str
    saved_at: datetime.datetime
    title: str
    widget_count: int
    name: None | str | Unset = UNSET
    author_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        saved_at = self.saved_at.isoformat()

        title = self.title

        widget_count = self.widget_count

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        author_name: None | str | Unset
        if isinstance(self.author_name, Unset):
            author_name = UNSET
        else:
            author_name = self.author_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "savedAt": saved_at,
                "title": title,
                "widgetCount": widget_count,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if author_name is not UNSET:
            field_dict["authorName"] = author_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        saved_at = datetime.datetime.fromisoformat(d.pop("savedAt"))

        title = d.pop("title")

        widget_count = d.pop("widgetCount")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_author_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        author_name = _parse_author_name(d.pop("authorName", UNSET))

        dashboard_version_response = cls(
            id=id,
            saved_at=saved_at,
            title=title,
            widget_count=widget_count,
            name=name,
            author_name=author_name,
        )

        return dashboard_version_response
