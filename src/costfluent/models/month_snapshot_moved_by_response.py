from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.month_snapshot_restated_response import MonthSnapshotRestatedResponse
    from ..models.month_snapshot_rule_change_response import (
        MonthSnapshotRuleChangeResponse,
    )


T = TypeVar("T", bound="MonthSnapshotMovedByResponse")


@_attrs_define
class MonthSnapshotMovedByResponse:
    """
    Attributes:
        restated (list[MonthSnapshotRestatedResponse]):
        rules (list[MonthSnapshotRuleChangeResponse]):
        definition_changed (bool):
    """

    restated: list[MonthSnapshotRestatedResponse]
    rules: list[MonthSnapshotRuleChangeResponse]
    definition_changed: bool

    def to_dict(self) -> dict[str, Any]:
        restated = []
        for restated_item_data in self.restated:
            restated_item = restated_item_data.to_dict()
            restated.append(restated_item)

        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        definition_changed = self.definition_changed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "restated": restated,
                "rules": rules,
                "definitionChanged": definition_changed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.month_snapshot_restated_response import (
            MonthSnapshotRestatedResponse,
        )
        from ..models.month_snapshot_rule_change_response import (
            MonthSnapshotRuleChangeResponse,
        )

        d = dict(src_dict)
        restated = []
        _restated = d.pop("restated")
        for restated_item_data in _restated:
            restated_item = MonthSnapshotRestatedResponse.from_dict(restated_item_data)

            restated.append(restated_item)

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = MonthSnapshotRuleChangeResponse.from_dict(rules_item_data)

            rules.append(rules_item)

        definition_changed = d.pop("definitionChanged")

        month_snapshot_moved_by_response = cls(
            restated=restated,
            rules=rules,
            definition_changed=definition_changed,
        )

        return month_snapshot_moved_by_response
