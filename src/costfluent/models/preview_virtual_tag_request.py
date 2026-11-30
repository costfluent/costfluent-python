from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.virtual_tag_rule_request import VirtualTagRuleRequest
    from ..models.virtual_tag_value_mapping_request import VirtualTagValueMappingRequest


T = TypeVar("T", bound="PreviewVirtualTagRequest")


@_attrs_define
class PreviewVirtualTagRequest:
    """
    Attributes:
        workspace_id (str):
        key (str):
        collapsed_tag_keys (list[str] | Unset):
        rules (list[VirtualTagRuleRequest] | Unset):
        value_map (list[VirtualTagValueMappingRequest] | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
    """

    workspace_id: str
    key: str
    collapsed_tag_keys: list[str] | Unset = UNSET
    rules: list[VirtualTagRuleRequest] | Unset = UNSET
    value_map: list[VirtualTagValueMappingRequest] | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        key = self.key

        collapsed_tag_keys: list[str] | Unset = UNSET
        if not isinstance(self.collapsed_tag_keys, Unset):
            collapsed_tag_keys = self.collapsed_tag_keys

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)

        value_map: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.value_map, Unset):
            value_map = []
            for value_map_item_data in self.value_map:
                value_map_item = value_map_item_data.to_dict()
                value_map.append(value_map_item)

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "key": key,
            }
        )
        if collapsed_tag_keys is not UNSET:
            field_dict["collapsedTagKeys"] = collapsed_tag_keys
        if rules is not UNSET:
            field_dict["rules"] = rules
        if value_map is not UNSET:
            field_dict["valueMap"] = value_map
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.virtual_tag_rule_request import VirtualTagRuleRequest
        from ..models.virtual_tag_value_mapping_request import (
            VirtualTagValueMappingRequest,
        )

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        key = d.pop("key")

        collapsed_tag_keys = cast(list[str], d.pop("collapsedTagKeys", UNSET))

        _rules = d.pop("rules", UNSET)
        rules: list[VirtualTagRuleRequest] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = VirtualTagRuleRequest.from_dict(rules_item_data)

                rules.append(rules_item)

        _value_map = d.pop("valueMap", UNSET)
        value_map: list[VirtualTagValueMappingRequest] | Unset = UNSET
        if _value_map is not UNSET:
            value_map = []
            for value_map_item_data in _value_map:
                value_map_item = VirtualTagValueMappingRequest.from_dict(
                    value_map_item_data
                )

                value_map.append(value_map_item)

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))

        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))

        preview_virtual_tag_request = cls(
            workspace_id=workspace_id,
            key=key,
            collapsed_tag_keys=collapsed_tag_keys,
            rules=rules,
            value_map=value_map,
            start_date=start_date,
            end_date=end_date,
        )

        return preview_virtual_tag_request
