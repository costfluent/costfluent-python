from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="MonthSnapshotRestatedResponse")


@_attrs_define
class MonthSnapshotRestatedResponse:
    """
    Attributes:
        provider_id (str):
        name (str):
        restated_at (datetime.datetime):
    """

    provider_id: str
    name: str
    restated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        provider_id = self.provider_id

        name = self.name

        restated_at = self.restated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "providerId": provider_id,
                "name": name,
                "restatedAt": restated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider_id = d.pop("providerId")

        name = d.pop("name")

        restated_at = datetime.datetime.fromisoformat(d.pop("restatedAt"))

        month_snapshot_restated_response = cls(
            provider_id=provider_id,
            name=name,
            restated_at=restated_at,
        )

        return month_snapshot_restated_response
