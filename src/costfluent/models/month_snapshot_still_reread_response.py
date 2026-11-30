from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="MonthSnapshotStillRereadResponse")


@_attrs_define
class MonthSnapshotStillRereadResponse:
    """
    Attributes:
        provider_id (str):
        name (str):
        re_read_through (datetime.date):
    """

    provider_id: str
    name: str
    re_read_through: datetime.date

    def to_dict(self) -> dict[str, Any]:
        provider_id = self.provider_id

        name = self.name

        re_read_through = self.re_read_through.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "providerId": provider_id,
                "name": name,
                "reReadThrough": re_read_through,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider_id = d.pop("providerId")

        name = d.pop("name")

        re_read_through = datetime.date.fromisoformat(d.pop("reReadThrough"))

        month_snapshot_still_reread_response = cls(
            provider_id=provider_id,
            name=name,
            re_read_through=re_read_through,
        )

        return month_snapshot_still_reread_response
