from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_alert_bulk_action import CostAlertBulkAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="BulkUpdateCostAlertsRequest")


@_attrs_define
class BulkUpdateCostAlertsRequest:
    """
    Attributes:
        workspace_id (str):
        alert_ids (list[str]):
        action (CostAlertBulkAction):
        severity (None | str | Unset):
        app_ids (list[str] | None | Unset):
    """

    workspace_id: str
    alert_ids: list[str]
    action: CostAlertBulkAction
    severity: None | str | Unset = UNSET
    app_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        alert_ids = self.alert_ids

        action = self.action.value

        severity: None | str | Unset
        if isinstance(self.severity, Unset):
            severity = UNSET
        else:
            severity = self.severity

        app_ids: list[str] | None | Unset
        if isinstance(self.app_ids, Unset):
            app_ids = UNSET
        elif isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "alertIds": alert_ids,
                "action": action,
            }
        )
        if severity is not UNSET:
            field_dict["severity"] = severity
        if app_ids is not UNSET:
            field_dict["appIds"] = app_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        alert_ids = cast(list[str], d.pop("alertIds"))

        action = CostAlertBulkAction(d.pop("action"))

        def _parse_severity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        severity = _parse_severity(d.pop("severity", UNSET))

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

        bulk_update_cost_alerts_request = cls(
            workspace_id=workspace_id,
            alert_ids=alert_ids,
            action=action,
            severity=severity,
            app_ids=app_ids,
        )

        return bulk_update_cost_alerts_request
