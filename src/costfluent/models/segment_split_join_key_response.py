from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SegmentSplitJoinKeyResponse")


@_attrs_define
class SegmentSplitJoinKeyResponse:
    """
    Attributes:
        field (str):
        label_column (str):
        tag_key (None | str | Unset):
    """

    field: str
    label_column: str
    tag_key: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        label_column = self.label_column

        tag_key: None | str | Unset
        if isinstance(self.tag_key, Unset):
            tag_key = UNSET
        else:
            tag_key = self.tag_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "field": field,
                "labelColumn": label_column,
            }
        )
        if tag_key is not UNSET:
            field_dict["tagKey"] = tag_key

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        field = d.pop("field")

        label_column = d.pop("labelColumn")

        def _parse_tag_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag_key = _parse_tag_key(d.pop("tagKey", UNSET))

        segment_split_join_key_response = cls(
            field=field,
            label_column=label_column,
            tag_key=tag_key,
        )

        return segment_split_join_key_response
