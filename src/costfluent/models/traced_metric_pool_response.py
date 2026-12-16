from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.traced_metric_share_response import TracedMetricShareResponse


T = TypeVar("T", bound="TracedMetricPoolResponse")


@_attrs_define
class TracedMetricPoolResponse:
    """
    Attributes:
        group (list[str]):
        shares (list[TracedMetricShareResponse]):
        unmapped (float):
        weighed_by (datetime.date | None | Unset):
        reason (None | str | Unset):
    """

    group: list[str]
    shares: list[TracedMetricShareResponse]
    unmapped: float
    weighed_by: datetime.date | None | Unset = UNSET
    reason: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        group = self.group

        shares = []
        for shares_item_data in self.shares:
            shares_item = shares_item_data.to_dict()
            shares.append(shares_item)

        unmapped = self.unmapped

        weighed_by: None | str | Unset
        if isinstance(self.weighed_by, Unset):
            weighed_by = UNSET
        elif isinstance(self.weighed_by, datetime.date):
            weighed_by = self.weighed_by.isoformat()
        else:
            weighed_by = self.weighed_by

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "group": group,
                "shares": shares,
                "unmapped": unmapped,
            }
        )
        if weighed_by is not UNSET:
            field_dict["weighedBy"] = weighed_by
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.traced_metric_share_response import TracedMetricShareResponse

        d = dict(src_dict)
        group = cast(list[str], d.pop("group"))

        shares = []
        _shares = d.pop("shares")
        for shares_item_data in _shares:
            shares_item = TracedMetricShareResponse.from_dict(shares_item_data)

            shares.append(shares_item)

        unmapped = d.pop("unmapped")

        def _parse_weighed_by(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                weighed_by_type_0 = datetime.date.fromisoformat(data)

                return weighed_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        weighed_by = _parse_weighed_by(d.pop("weighedBy", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        traced_metric_pool_response = cls(
            group=group,
            shares=shares,
            unmapped=unmapped,
            weighed_by=weighed_by,
            reason=reason,
        )

        return traced_metric_pool_response
