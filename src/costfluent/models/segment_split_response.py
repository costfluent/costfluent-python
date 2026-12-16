from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.segment_split_join_key_response import SegmentSplitJoinKeyResponse
    from ..models.segment_split_target_response import SegmentSplitTargetResponse


T = TypeVar("T", bound="SegmentSplitResponse")


@_attrs_define
class SegmentSplitResponse:
    """
    Attributes:
        method (str):
        targets (list[SegmentSplitTargetResponse]):
        join_keys (list[SegmentSplitJoinKeyResponse]):
        metric_id (None | str | Unset):
        label_column (None | str | Unset):
        label_pattern (None | str | Unset):
    """

    method: str
    targets: list[SegmentSplitTargetResponse]
    join_keys: list[SegmentSplitJoinKeyResponse]
    metric_id: None | str | Unset = UNSET
    label_column: None | str | Unset = UNSET
    label_pattern: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        method = self.method

        targets = []
        for targets_item_data in self.targets:
            targets_item = targets_item_data.to_dict()
            targets.append(targets_item)

        join_keys = []
        for join_keys_item_data in self.join_keys:
            join_keys_item = join_keys_item_data.to_dict()
            join_keys.append(join_keys_item)

        metric_id: None | str | Unset
        if isinstance(self.metric_id, Unset):
            metric_id = UNSET
        else:
            metric_id = self.metric_id

        label_column: None | str | Unset
        if isinstance(self.label_column, Unset):
            label_column = UNSET
        else:
            label_column = self.label_column

        label_pattern: None | str | Unset
        if isinstance(self.label_pattern, Unset):
            label_pattern = UNSET
        else:
            label_pattern = self.label_pattern

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "method": method,
                "targets": targets,
                "joinKeys": join_keys,
            }
        )
        if metric_id is not UNSET:
            field_dict["metricId"] = metric_id
        if label_column is not UNSET:
            field_dict["labelColumn"] = label_column
        if label_pattern is not UNSET:
            field_dict["labelPattern"] = label_pattern

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.segment_split_join_key_response import SegmentSplitJoinKeyResponse
        from ..models.segment_split_target_response import SegmentSplitTargetResponse

        d = dict(src_dict)
        method = d.pop("method")

        targets = []
        _targets = d.pop("targets")
        for targets_item_data in _targets:
            targets_item = SegmentSplitTargetResponse.from_dict(targets_item_data)

            targets.append(targets_item)

        join_keys = []
        _join_keys = d.pop("joinKeys")
        for join_keys_item_data in _join_keys:
            join_keys_item = SegmentSplitJoinKeyResponse.from_dict(join_keys_item_data)

            join_keys.append(join_keys_item)

        def _parse_metric_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_id = _parse_metric_id(d.pop("metricId", UNSET))

        def _parse_label_column(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_column = _parse_label_column(d.pop("labelColumn", UNSET))

        def _parse_label_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_pattern = _parse_label_pattern(d.pop("labelPattern", UNSET))

        segment_split_response = cls(
            method=method,
            targets=targets,
            join_keys=join_keys,
            metric_id=metric_id,
            label_column=label_column,
            label_pattern=label_pattern,
        )

        return segment_split_response
