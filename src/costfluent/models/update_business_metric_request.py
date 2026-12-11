from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateBusinessMetricRequest")


@_attrs_define
class UpdateBusinessMetricRequest:
    """
    Attributes:
        name (None | str | Unset):
        unit (None | str | Unset):
        roll_up (None | str | Unset):
        gap_fill (None | str | Unset):
    """

    name: None | str | Unset = UNSET
    unit: None | str | Unset = UNSET
    roll_up: None | str | Unset = UNSET
    gap_fill: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        roll_up: None | str | Unset
        if isinstance(self.roll_up, Unset):
            roll_up = UNSET
        else:
            roll_up = self.roll_up

        gap_fill: None | str | Unset
        if isinstance(self.gap_fill, Unset):
            gap_fill = UNSET
        else:
            gap_fill = self.gap_fill

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if unit is not UNSET:
            field_dict["unit"] = unit
        if roll_up is not UNSET:
            field_dict["rollUp"] = roll_up
        if gap_fill is not UNSET:
            field_dict["gapFill"] = gap_fill

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        def _parse_roll_up(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        roll_up = _parse_roll_up(d.pop("rollUp", UNSET))

        def _parse_gap_fill(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gap_fill = _parse_gap_fill(d.pop("gapFill", UNSET))

        update_business_metric_request = cls(
            name=name,
            unit=unit,
            roll_up=roll_up,
            gap_fill=gap_fill,
        )

        return update_business_metric_request
