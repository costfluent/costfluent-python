from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_dimension_value import CostDimensionValue


T = TypeVar("T", bound="CostDimensionValuesResponse")


@_attrs_define
class CostDimensionValuesResponse:
    """
    Attributes:
        workspace_id (str):
        dimension (str):
        values (list[CostDimensionValue]):
        has_more (bool):
        currency (None | str | Unset):
    """

    workspace_id: str
    dimension: str
    values: list[CostDimensionValue]
    has_more: bool
    currency: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        dimension = self.dimension

        values = []
        for values_item_data in self.values:
            values_item = values_item_data.to_dict()
            values.append(values_item)

        has_more = self.has_more

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "dimension": dimension,
                "values": values,
                "hasMore": has_more,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_dimension_value import CostDimensionValue

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        dimension = d.pop("dimension")

        values = []
        _values = d.pop("values")
        for values_item_data in _values:
            values_item = CostDimensionValue.from_dict(values_item_data)

            values.append(values_item)

        has_more = d.pop("hasMore")

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        cost_dimension_values_response = cls(
            workspace_id=workspace_id,
            dimension=dimension,
            values=values,
            has_more=has_more,
            currency=currency,
        )

        return cost_dimension_values_response
