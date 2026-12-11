from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.annotation_context_entry import AnnotationContextEntry


T = TypeVar("T", bound="UpdateAnnotationRequest")


@_attrs_define
class UpdateAnnotationRequest:
    """
    Attributes:
        text (str):
        cost_report_ids (list[str]):
        date (datetime.date | None | Unset):
        whole_workspace (bool | None | Unset):
        tags (list[str] | None | Unset):
        url (None | str | Unset):
        context (list[AnnotationContextEntry] | None | Unset):
        occurred_at (datetime.datetime | None | Unset):
        applies_to (None | str | Unset):
        category (None | str | Unset):
    """

    text: str
    cost_report_ids: list[str]
    date: datetime.date | None | Unset = UNSET
    whole_workspace: bool | None | Unset = UNSET
    tags: list[str] | None | Unset = UNSET
    url: None | str | Unset = UNSET
    context: list[AnnotationContextEntry] | None | Unset = UNSET
    occurred_at: datetime.datetime | None | Unset = UNSET
    applies_to: None | str | Unset = UNSET
    category: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        cost_report_ids = self.cost_report_ids

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        elif isinstance(self.date, datetime.date):
            date = self.date.isoformat()
        else:
            date = self.date

        whole_workspace: bool | None | Unset
        if isinstance(self.whole_workspace, Unset):
            whole_workspace = UNSET
        else:
            whole_workspace = self.whole_workspace

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        context: list[dict[str, Any]] | None | Unset
        if isinstance(self.context, Unset):
            context = UNSET
        elif isinstance(self.context, list):
            context = []
            for context_type_0_item_data in self.context:
                context_type_0_item = context_type_0_item_data.to_dict()
                context.append(context_type_0_item)

        else:
            context = self.context

        occurred_at: None | str | Unset
        if isinstance(self.occurred_at, Unset):
            occurred_at = UNSET
        elif isinstance(self.occurred_at, datetime.datetime):
            occurred_at = self.occurred_at.isoformat()
        else:
            occurred_at = self.occurred_at

        applies_to: None | str | Unset
        if isinstance(self.applies_to, Unset):
            applies_to = UNSET
        else:
            applies_to = self.applies_to

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "text": text,
                "costReportIds": cost_report_ids,
            }
        )
        if date is not UNSET:
            field_dict["date"] = date
        if whole_workspace is not UNSET:
            field_dict["wholeWorkspace"] = whole_workspace
        if tags is not UNSET:
            field_dict["tags"] = tags
        if url is not UNSET:
            field_dict["url"] = url
        if context is not UNSET:
            field_dict["context"] = context
        if occurred_at is not UNSET:
            field_dict["occurredAt"] = occurred_at
        if applies_to is not UNSET:
            field_dict["appliesTo"] = applies_to
        if category is not UNSET:
            field_dict["category"] = category

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.annotation_context_entry import AnnotationContextEntry

        d = dict(src_dict)
        text = d.pop("text")

        cost_report_ids = cast(list[str], d.pop("costReportIds"))

        def _parse_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_type_0 = datetime.date.fromisoformat(data)

                return date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date = _parse_date(d.pop("date", UNSET))

        def _parse_whole_workspace(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        whole_workspace = _parse_whole_workspace(d.pop("wholeWorkspace", UNSET))

        def _parse_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        def _parse_context(data: object) -> list[AnnotationContextEntry] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                context_type_0 = []
                _context_type_0 = data
                for context_type_0_item_data in _context_type_0:
                    context_type_0_item = AnnotationContextEntry.from_dict(
                        context_type_0_item_data
                    )

                    context_type_0.append(context_type_0_item)

                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AnnotationContextEntry] | None | Unset, data)

        context = _parse_context(d.pop("context", UNSET))

        def _parse_occurred_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                occurred_at_type_0 = datetime.datetime.fromisoformat(data)

                return occurred_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        occurred_at = _parse_occurred_at(d.pop("occurredAt", UNSET))

        def _parse_applies_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        applies_to = _parse_applies_to(d.pop("appliesTo", UNSET))

        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))

        update_annotation_request = cls(
            text=text,
            cost_report_ids=cost_report_ids,
            date=date,
            whole_workspace=whole_workspace,
            tags=tags,
            url=url,
            context=context,
            occurred_at=occurred_at,
            applies_to=applies_to,
            category=category,
        )

        return update_annotation_request
