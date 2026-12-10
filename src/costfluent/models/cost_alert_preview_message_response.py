from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostAlertPreviewMessageResponse")


@_attrs_define
class CostAlertPreviewMessageResponse:
    """
    Attributes:
        day (datetime.date):
        app_key (str):
        language (str):
        subject (str):
        lines (list[str]):
        link_label (str):
        report_path (None | str | Unset):
    """

    day: datetime.date
    app_key: str
    language: str
    subject: str
    lines: list[str]
    link_label: str
    report_path: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        day = self.day.isoformat()

        app_key = self.app_key

        language = self.language

        subject = self.subject

        lines = self.lines

        link_label = self.link_label

        report_path: None | str | Unset
        if isinstance(self.report_path, Unset):
            report_path = UNSET
        else:
            report_path = self.report_path

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "day": day,
                "appKey": app_key,
                "language": language,
                "subject": subject,
                "lines": lines,
                "linkLabel": link_label,
            }
        )
        if report_path is not UNSET:
            field_dict["reportPath"] = report_path

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        day = datetime.date.fromisoformat(d.pop("day"))

        app_key = d.pop("appKey")

        language = d.pop("language")

        subject = d.pop("subject")

        lines = cast(list[str], d.pop("lines"))

        link_label = d.pop("linkLabel")

        def _parse_report_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        report_path = _parse_report_path(d.pop("reportPath", UNSET))

        cost_alert_preview_message_response = cls(
            day=day,
            app_key=app_key,
            language=language,
            subject=subject,
            lines=lines,
            link_label=link_label,
            report_path=report_path,
        )

        return cost_alert_preview_message_response
