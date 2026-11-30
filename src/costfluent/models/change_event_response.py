from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChangeEventResponse")


@_attrs_define
class ChangeEventResponse:
    """
    Attributes:
        kind (str):
        subject (str):
        label (str):
        occurred_at (datetime.datetime):
        url (None | str | Unset):
    """

    kind: str
    subject: str
    label: str
    occurred_at: datetime.datetime
    url: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        subject = self.subject

        label = self.label

        occurred_at = self.occurred_at.isoformat()

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "subject": subject,
                "label": label,
                "occurredAt": occurred_at,
            }
        )
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = d.pop("kind")

        subject = d.pop("subject")

        label = d.pop("label")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        change_event_response = cls(
            kind=kind,
            subject=subject,
            label=label,
            occurred_at=occurred_at,
            url=url,
        )

        return change_event_response
