from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="MonthSnapshotRuleChangeResponse")


@_attrs_define
class MonthSnapshotRuleChangeResponse:
    """
    Attributes:
        kind (str):
        id (str):
        name (str):
        changed_at (datetime.datetime):
        deleted (bool):
    """

    kind: str
    id: str
    name: str
    changed_at: datetime.datetime
    deleted: bool

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        id = self.id

        name = self.name

        changed_at = self.changed_at.isoformat()

        deleted = self.deleted

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "id": id,
                "name": name,
                "changedAt": changed_at,
                "deleted": deleted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = d.pop("kind")

        id = d.pop("id")

        name = d.pop("name")

        changed_at = datetime.datetime.fromisoformat(d.pop("changedAt"))

        deleted = d.pop("deleted")

        month_snapshot_rule_change_response = cls(
            kind=kind,
            id=id,
            name=name,
            changed_at=changed_at,
            deleted=deleted,
        )

        return month_snapshot_rule_change_response
