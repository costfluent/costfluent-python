from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostAlertPreviewGroupDayResponse")


@_attrs_define
class CostAlertPreviewGroupDayResponse:
    """
    Attributes:
        key (str):
        notifies (bool):
        actual (None | str | Unset):
        comparison (None | str | Unset):
        breached (bool | None | Unset):
    """

    key: str
    notifies: bool
    actual: None | str | Unset = UNSET
    comparison: None | str | Unset = UNSET
    breached: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        notifies = self.notifies

        actual: None | str | Unset
        if isinstance(self.actual, Unset):
            actual = UNSET
        else:
            actual = self.actual

        comparison: None | str | Unset
        if isinstance(self.comparison, Unset):
            comparison = UNSET
        else:
            comparison = self.comparison

        breached: bool | None | Unset
        if isinstance(self.breached, Unset):
            breached = UNSET
        else:
            breached = self.breached

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "notifies": notifies,
            }
        )
        if actual is not UNSET:
            field_dict["actual"] = actual
        if comparison is not UNSET:
            field_dict["comparison"] = comparison
        if breached is not UNSET:
            field_dict["breached"] = breached

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        notifies = d.pop("notifies")

        def _parse_actual(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        actual = _parse_actual(d.pop("actual", UNSET))

        def _parse_comparison(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comparison = _parse_comparison(d.pop("comparison", UNSET))

        def _parse_breached(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        breached = _parse_breached(d.pop("breached", UNSET))

        cost_alert_preview_group_day_response = cls(
            key=key,
            notifies=notifies,
            actual=actual,
            comparison=comparison,
            breached=breached,
        )

        return cost_alert_preview_group_day_response
