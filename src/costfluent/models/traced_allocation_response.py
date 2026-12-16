from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.traced_metric_pool_response import TracedMetricPoolResponse


T = TypeVar("T", bound="TracedAllocationResponse")


@_attrs_define
class TracedAllocationResponse:
    """
    Attributes:
        rule_id (None | str | Unset):
        rule_name (None | str | Unset):
        segment_id (None | str | Unset):
        segment_name (None | str | Unset):
        segment_shared (bool | None | Unset):
        metric_pool (None | TracedMetricPoolResponse | Unset):
    """

    rule_id: None | str | Unset = UNSET
    rule_name: None | str | Unset = UNSET
    segment_id: None | str | Unset = UNSET
    segment_name: None | str | Unset = UNSET
    segment_shared: bool | None | Unset = UNSET
    metric_pool: None | TracedMetricPoolResponse | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.traced_metric_pool_response import TracedMetricPoolResponse

        rule_id: None | str | Unset
        if isinstance(self.rule_id, Unset):
            rule_id = UNSET
        else:
            rule_id = self.rule_id

        rule_name: None | str | Unset
        if isinstance(self.rule_name, Unset):
            rule_name = UNSET
        else:
            rule_name = self.rule_name

        segment_id: None | str | Unset
        if isinstance(self.segment_id, Unset):
            segment_id = UNSET
        else:
            segment_id = self.segment_id

        segment_name: None | str | Unset
        if isinstance(self.segment_name, Unset):
            segment_name = UNSET
        else:
            segment_name = self.segment_name

        segment_shared: bool | None | Unset
        if isinstance(self.segment_shared, Unset):
            segment_shared = UNSET
        else:
            segment_shared = self.segment_shared

        metric_pool: dict[str, Any] | None | Unset
        if isinstance(self.metric_pool, Unset):
            metric_pool = UNSET
        elif isinstance(self.metric_pool, TracedMetricPoolResponse):
            metric_pool = self.metric_pool.to_dict()
        else:
            metric_pool = self.metric_pool

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if rule_id is not UNSET:
            field_dict["ruleId"] = rule_id
        if rule_name is not UNSET:
            field_dict["ruleName"] = rule_name
        if segment_id is not UNSET:
            field_dict["segmentId"] = segment_id
        if segment_name is not UNSET:
            field_dict["segmentName"] = segment_name
        if segment_shared is not UNSET:
            field_dict["segmentShared"] = segment_shared
        if metric_pool is not UNSET:
            field_dict["metricPool"] = metric_pool

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.traced_metric_pool_response import TracedMetricPoolResponse

        d = dict(src_dict)

        def _parse_rule_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rule_id = _parse_rule_id(d.pop("ruleId", UNSET))

        def _parse_rule_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rule_name = _parse_rule_name(d.pop("ruleName", UNSET))

        def _parse_segment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        segment_id = _parse_segment_id(d.pop("segmentId", UNSET))

        def _parse_segment_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        segment_name = _parse_segment_name(d.pop("segmentName", UNSET))

        def _parse_segment_shared(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        segment_shared = _parse_segment_shared(d.pop("segmentShared", UNSET))

        def _parse_metric_pool(data: object) -> None | TracedMetricPoolResponse | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metric_pool_type_0 = TracedMetricPoolResponse.from_dict(data)

                return metric_pool_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TracedMetricPoolResponse | Unset, data)

        metric_pool = _parse_metric_pool(d.pop("metricPool", UNSET))

        traced_allocation_response = cls(
            rule_id=rule_id,
            rule_name=rule_name,
            segment_id=segment_id,
            segment_name=segment_name,
            segment_shared=segment_shared,
            metric_pool=metric_pool,
        )

        return traced_allocation_response
