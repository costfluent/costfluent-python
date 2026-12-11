from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TracedVirtualTagResponse")


@_attrs_define
class TracedVirtualTagResponse:
    """
    Attributes:
        virtual_tag_id (str):
        key (str):
        value (str):
        source (str):
        value_mapped (bool):
        tag_key (None | str | Unset):
        rule_index (int | None | Unset):
    """

    virtual_tag_id: str
    key: str
    value: str
    source: str
    value_mapped: bool
    tag_key: None | str | Unset = UNSET
    rule_index: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        virtual_tag_id = self.virtual_tag_id

        key = self.key

        value = self.value

        source = self.source

        value_mapped = self.value_mapped

        tag_key: None | str | Unset
        if isinstance(self.tag_key, Unset):
            tag_key = UNSET
        else:
            tag_key = self.tag_key

        rule_index: int | None | Unset
        if isinstance(self.rule_index, Unset):
            rule_index = UNSET
        else:
            rule_index = self.rule_index

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "virtualTagId": virtual_tag_id,
                "key": key,
                "value": value,
                "source": source,
                "valueMapped": value_mapped,
            }
        )
        if tag_key is not UNSET:
            field_dict["tagKey"] = tag_key
        if rule_index is not UNSET:
            field_dict["ruleIndex"] = rule_index

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        virtual_tag_id = d.pop("virtualTagId")

        key = d.pop("key")

        value = d.pop("value")

        source = d.pop("source")

        value_mapped = d.pop("valueMapped")

        def _parse_tag_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag_key = _parse_tag_key(d.pop("tagKey", UNSET))

        def _parse_rule_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rule_index = _parse_rule_index(d.pop("ruleIndex", UNSET))

        traced_virtual_tag_response = cls(
            virtual_tag_id=virtual_tag_id,
            key=key,
            value=value,
            source=source,
            value_mapped=value_mapped,
            tag_key=tag_key,
            rule_index=rule_index,
        )

        return traced_virtual_tag_response
