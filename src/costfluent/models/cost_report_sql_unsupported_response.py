from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostReportSqlUnsupportedResponse")


@_attrs_define
class CostReportSqlUnsupportedResponse:
    """
    Attributes:
        setting (str):
        reason (str):
    """

    setting: str
    reason: str

    def to_dict(self) -> dict[str, Any]:
        setting = self.setting

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "setting": setting,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        setting = d.pop("setting")

        reason = d.pop("reason")

        cost_report_sql_unsupported_response = cls(
            setting=setting,
            reason=reason,
        )

        return cost_report_sql_unsupported_response
