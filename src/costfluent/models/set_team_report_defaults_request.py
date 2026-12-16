from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetTeamReportDefaultsRequest")


@_attrs_define
class SetTeamReportDefaultsRequest:
    """
    Attributes:
        saved_filter_id (None | str | Unset):
        cost_amount (None | str | Unset):
    """

    saved_filter_id: None | str | Unset = UNSET
    cost_amount: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        cost_amount: None | str | Unset
        if isinstance(self.cost_amount, Unset):
            cost_amount = UNSET
        else:
            cost_amount = self.cost_amount

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id
        if cost_amount is not UNSET:
            field_dict["costAmount"] = cost_amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        def _parse_cost_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_amount = _parse_cost_amount(d.pop("costAmount", UNSET))

        set_team_report_defaults_request = cls(
            saved_filter_id=saved_filter_id,
            cost_amount=cost_amount,
        )

        return set_team_report_defaults_request
