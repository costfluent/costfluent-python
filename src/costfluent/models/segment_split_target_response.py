from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SegmentSplitTargetResponse")


@_attrs_define
class SegmentSplitTargetResponse:
    """
    Attributes:
        segment_id (str):
        match_values (list[str]):
        percent (float | None | Unset):
        match_pattern (None | str | Unset):
    """

    segment_id: str
    match_values: list[str]
    percent: float | None | Unset = UNSET
    match_pattern: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        segment_id = self.segment_id

        match_values = self.match_values

        percent: float | None | Unset
        if isinstance(self.percent, Unset):
            percent = UNSET
        else:
            percent = self.percent

        match_pattern: None | str | Unset
        if isinstance(self.match_pattern, Unset):
            match_pattern = UNSET
        else:
            match_pattern = self.match_pattern

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "segmentId": segment_id,
                "matchValues": match_values,
            }
        )
        if percent is not UNSET:
            field_dict["percent"] = percent
        if match_pattern is not UNSET:
            field_dict["matchPattern"] = match_pattern

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        segment_id = d.pop("segmentId")

        match_values = cast(list[str], d.pop("matchValues"))

        def _parse_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        percent = _parse_percent(d.pop("percent", UNSET))

        def _parse_match_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        match_pattern = _parse_match_pattern(d.pop("matchPattern", UNSET))

        segment_split_target_response = cls(
            segment_id=segment_id,
            match_values=match_values,
            percent=percent,
            match_pattern=match_pattern,
        )

        return segment_split_target_response
