from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.dashboard_response import DashboardResponse


T = TypeVar("T", bound="DashboardRestoredResponse")


@_attrs_define
class DashboardRestoredResponse:
    """
    Attributes:
        dashboard (DashboardResponse):
        skipped_widgets (list[str]):
    """

    dashboard: DashboardResponse
    skipped_widgets: list[str]

    def to_dict(self) -> dict[str, Any]:
        dashboard = self.dashboard.to_dict()

        skipped_widgets = self.skipped_widgets

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dashboard": dashboard,
                "skippedWidgets": skipped_widgets,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dashboard_response import DashboardResponse

        d = dict(src_dict)
        dashboard = DashboardResponse.from_dict(d.pop("dashboard"))

        skipped_widgets = cast(list[str], d.pop("skippedWidgets"))

        dashboard_restored_response = cls(
            dashboard=dashboard,
            skipped_widgets=skipped_widgets,
        )

        return dashboard_restored_response
