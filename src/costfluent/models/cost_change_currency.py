from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.cost_change_component import CostChangeComponent


T = TypeVar("T", bound="CostChangeCurrency")


@_attrs_define
class CostChangeCurrency:
    """
    Attributes:
        billing_currency (str):
        current_total (str):
        previous_total (str):
        total_change (str):
        residual (str):
        residual_component_count (int):
        components (list[CostChangeComponent]):
    """

    billing_currency: str
    current_total: str
    previous_total: str
    total_change: str
    residual: str
    residual_component_count: int
    components: list[CostChangeComponent]

    def to_dict(self) -> dict[str, Any]:
        billing_currency = self.billing_currency

        current_total = self.current_total

        previous_total = self.previous_total

        total_change = self.total_change

        residual = self.residual

        residual_component_count = self.residual_component_count

        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "billingCurrency": billing_currency,
                "currentTotal": current_total,
                "previousTotal": previous_total,
                "totalChange": total_change,
                "residual": residual,
                "residualComponentCount": residual_component_count,
                "components": components,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_change_component import CostChangeComponent

        d = dict(src_dict)
        billing_currency = d.pop("billingCurrency")

        current_total = d.pop("currentTotal")

        previous_total = d.pop("previousTotal")

        total_change = d.pop("totalChange")

        residual = d.pop("residual")

        residual_component_count = d.pop("residualComponentCount")

        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = CostChangeComponent.from_dict(components_item_data)

            components.append(components_item)

        cost_change_currency = cls(
            billing_currency=billing_currency,
            current_total=current_total,
            previous_total=previous_total,
            total_change=total_change,
            residual=residual,
            residual_component_count=residual_component_count,
            components=components,
        )

        return cost_change_currency
