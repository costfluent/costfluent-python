from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SegmentSplitTargetRequest")


@_attrs_define
class SegmentSplitTargetRequest:
    """
    Attributes:
        segment_id (str):
        percent (float | None | Unset):
        match_values (list[str] | None | Unset):
        match_pattern (None | str | Unset):
    """

    segment_id: str
    percent: float | None | Unset = UNSET
    match_values: list[str] | None | Unset = UNSET
    match_pattern: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        segment_id = self.segment_id

        percent: float | None | Unset
        if isinstance(self.percent, Unset):
            percent = UNSET
        else:
            percent = self.percent

        match_values: list[str] | None | Unset
        if isinstance(self.match_values, Unset):
            match_values = UNSET
        elif isinstance(self.match_values, list):
            match_values = self.match_values

        else:
            match_values = self.match_values

        match_pattern: None | str | Unset
        if isinstance(self.match_pattern, Unset):
            match_pattern = UNSET
        else:
            match_pattern = self.match_pattern

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "segmentId": segment_id,
            }
        )
        if percent is not UNSET:
            field_dict["percent"] = percent
        if match_values is not UNSET:
            field_dict["matchValues"] = match_values
        if match_pattern is not UNSET:
            field_dict["matchPattern"] = match_pattern

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        segment_id = d.pop("segmentId")

        def _parse_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        percent = _parse_percent(d.pop("percent", UNSET))

        def _parse_match_values(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                match_values_type_0 = cast(list[str], data)

                return match_values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        match_values = _parse_match_values(d.pop("matchValues", UNSET))

        def _parse_match_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        match_pattern = _parse_match_pattern(d.pop("matchPattern", UNSET))

        segment_split_target_request = cls(
            segment_id=segment_id,
            percent=percent,
            match_values=match_values,
            match_pattern=match_pattern,
        )

        return segment_split_target_request
