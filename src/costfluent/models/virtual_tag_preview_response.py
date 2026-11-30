from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.currency_presentation import CurrencyPresentation
    from ..models.virtual_tag_preview_value import VirtualTagPreviewValue
    from ..models.virtual_tag_rule_overlap_response import VirtualTagRuleOverlapResponse


T = TypeVar("T", bound="VirtualTagPreviewResponse")


@_attrs_define
class VirtualTagPreviewResponse:
    """
    Attributes:
        start_date (datetime.date):
        end_date (datetime.date):
        values (list[VirtualTagPreviewValue]):
        presentation (CurrencyPresentation):
        rules (list[VirtualTagRuleOverlapResponse]):
        total_cost (None | str | Unset):
        currency (None | str | Unset):
        history_floor (datetime.date | None | Unset):
        rules_currency (None | str | Unset):
    """

    start_date: datetime.date
    end_date: datetime.date
    values: list[VirtualTagPreviewValue]
    presentation: CurrencyPresentation
    rules: list[VirtualTagRuleOverlapResponse]
    total_cost: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET
    history_floor: datetime.date | None | Unset = UNSET
    rules_currency: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        start_date = self.start_date.isoformat()

        end_date = self.end_date.isoformat()

        values = []
        for values_item_data in self.values:
            values_item = values_item_data.to_dict()
            values.append(values_item)

        presentation = self.presentation.to_dict()

        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        total_cost: None | str | Unset
        if isinstance(self.total_cost, Unset):
            total_cost = UNSET
        else:
            total_cost = self.total_cost

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        history_floor: None | str | Unset
        if isinstance(self.history_floor, Unset):
            history_floor = UNSET
        elif isinstance(self.history_floor, datetime.date):
            history_floor = self.history_floor.isoformat()
        else:
            history_floor = self.history_floor

        rules_currency: None | str | Unset
        if isinstance(self.rules_currency, Unset):
            rules_currency = UNSET
        else:
            rules_currency = self.rules_currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "startDate": start_date,
                "endDate": end_date,
                "values": values,
                "presentation": presentation,
                "rules": rules,
            }
        )
        if total_cost is not UNSET:
            field_dict["totalCost"] = total_cost
        if currency is not UNSET:
            field_dict["currency"] = currency
        if history_floor is not UNSET:
            field_dict["historyFloor"] = history_floor
        if rules_currency is not UNSET:
            field_dict["rulesCurrency"] = rules_currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_presentation import CurrencyPresentation
        from ..models.virtual_tag_preview_value import VirtualTagPreviewValue
        from ..models.virtual_tag_rule_overlap_response import (
            VirtualTagRuleOverlapResponse,
        )

        d = dict(src_dict)
        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        values = []
        _values = d.pop("values")
        for values_item_data in _values:
            values_item = VirtualTagPreviewValue.from_dict(values_item_data)

            values.append(values_item)

        presentation = CurrencyPresentation.from_dict(d.pop("presentation"))

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = VirtualTagRuleOverlapResponse.from_dict(rules_item_data)

            rules.append(rules_item)

        def _parse_total_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_cost = _parse_total_cost(d.pop("totalCost", UNSET))

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_history_floor(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                history_floor_type_0 = datetime.date.fromisoformat(data)

                return history_floor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        history_floor = _parse_history_floor(d.pop("historyFloor", UNSET))

        def _parse_rules_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rules_currency = _parse_rules_currency(d.pop("rulesCurrency", UNSET))

        virtual_tag_preview_response = cls(
            start_date=start_date,
            end_date=end_date,
            values=values,
            presentation=presentation,
            rules=rules,
            total_cost=total_cost,
            currency=currency,
            history_floor=history_floor,
            rules_currency=rules_currency,
        )

        return virtual_tag_preview_response
