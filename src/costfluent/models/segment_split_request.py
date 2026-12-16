from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.segment_split_method_value import SegmentSplitMethodValue
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.segment_split_join_key_request import SegmentSplitJoinKeyRequest
    from ..models.segment_split_target_request import SegmentSplitTargetRequest


T = TypeVar("T", bound="SegmentSplitRequest")


@_attrs_define
class SegmentSplitRequest:
    """
    Attributes:
        method (SegmentSplitMethodValue | Unset):
        targets (list[SegmentSplitTargetRequest] | Unset):
        metric_id (None | str | Unset):
        label_column (None | str | Unset):
        label_pattern (None | str | Unset):
        join_keys (list[SegmentSplitJoinKeyRequest] | None | Unset):
    """

    method: SegmentSplitMethodValue | Unset = UNSET
    targets: list[SegmentSplitTargetRequest] | Unset = UNSET
    metric_id: None | str | Unset = UNSET
    label_column: None | str | Unset = UNSET
    label_pattern: None | str | Unset = UNSET
    join_keys: list[SegmentSplitJoinKeyRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method.value

        targets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.targets, Unset):
            targets = []
            for targets_item_data in self.targets:
                targets_item = targets_item_data.to_dict()
                targets.append(targets_item)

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

        join_keys: list[dict[str, Any]] | None | Unset
        if isinstance(self.join_keys, Unset):
            join_keys = UNSET
        elif isinstance(self.join_keys, list):
            join_keys = []
            for join_keys_type_0_item_data in self.join_keys:
                join_keys_type_0_item = join_keys_type_0_item_data.to_dict()
                join_keys.append(join_keys_type_0_item)

        else:
            join_keys = self.join_keys

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if method is not UNSET:
            field_dict["method"] = method
        if targets is not UNSET:
            field_dict["targets"] = targets
        if metric_id is not UNSET:
            field_dict["metricId"] = metric_id
        if label_column is not UNSET:
            field_dict["labelColumn"] = label_column
        if label_pattern is not UNSET:
            field_dict["labelPattern"] = label_pattern
        if join_keys is not UNSET:
            field_dict["joinKeys"] = join_keys

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.segment_split_join_key_request import SegmentSplitJoinKeyRequest
        from ..models.segment_split_target_request import SegmentSplitTargetRequest

        d = dict(src_dict)
        _method = d.pop("method", UNSET)
        method: SegmentSplitMethodValue | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = SegmentSplitMethodValue(_method)

        _targets = d.pop("targets", UNSET)
        targets: list[SegmentSplitTargetRequest] | Unset = UNSET
        if _targets is not UNSET:
            targets = []
            for targets_item_data in _targets:
                targets_item = SegmentSplitTargetRequest.from_dict(targets_item_data)

                targets.append(targets_item)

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

        def _parse_join_keys(
            data: object,
        ) -> list[SegmentSplitJoinKeyRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                join_keys_type_0 = []
                _join_keys_type_0 = data
                for join_keys_type_0_item_data in _join_keys_type_0:
                    join_keys_type_0_item = SegmentSplitJoinKeyRequest.from_dict(
                        join_keys_type_0_item_data
                    )

                    join_keys_type_0.append(join_keys_type_0_item)

                return join_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SegmentSplitJoinKeyRequest] | None | Unset, data)

        join_keys = _parse_join_keys(d.pop("joinKeys", UNSET))

        segment_split_request = cls(
            method=method,
            targets=targets,
            metric_id=metric_id,
            label_column=label_column,
            label_pattern=label_pattern,
            join_keys=join_keys,
        )

        return segment_split_request
