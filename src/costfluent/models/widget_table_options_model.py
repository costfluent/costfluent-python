from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WidgetTableOptionsModel")


@_attrs_define
class WidgetTableOptionsModel:
    """
    Attributes:
        view (None | str | Unset):
        sort (None | str | Unset):
        direction (None | str | Unset):
        hide_empty_rows (bool | None | Unset):
        top (int | None | Unset):
        decimals (int | None | Unset):
        show_previous_cost (bool | None | Unset):
        show_change (bool | None | Unset):
        show_change_percent (bool | None | Unset):
    """

    view: None | str | Unset = UNSET
    sort: None | str | Unset = UNSET
    direction: None | str | Unset = UNSET
    hide_empty_rows: bool | None | Unset = UNSET
    top: int | None | Unset = UNSET
    decimals: int | None | Unset = UNSET
    show_previous_cost: bool | None | Unset = UNSET
    show_change: bool | None | Unset = UNSET
    show_change_percent: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        view: None | str | Unset
        if isinstance(self.view, Unset):
            view = UNSET
        else:
            view = self.view

        sort: None | str | Unset
        if isinstance(self.sort, Unset):
            sort = UNSET
        else:
            sort = self.sort

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        else:
            direction = self.direction

        hide_empty_rows: bool | None | Unset
        if isinstance(self.hide_empty_rows, Unset):
            hide_empty_rows = UNSET
        else:
            hide_empty_rows = self.hide_empty_rows

        top: int | None | Unset
        if isinstance(self.top, Unset):
            top = UNSET
        else:
            top = self.top

        decimals: int | None | Unset
        if isinstance(self.decimals, Unset):
            decimals = UNSET
        else:
            decimals = self.decimals

        show_previous_cost: bool | None | Unset
        if isinstance(self.show_previous_cost, Unset):
            show_previous_cost = UNSET
        else:
            show_previous_cost = self.show_previous_cost

        show_change: bool | None | Unset
        if isinstance(self.show_change, Unset):
            show_change = UNSET
        else:
            show_change = self.show_change

        show_change_percent: bool | None | Unset
        if isinstance(self.show_change_percent, Unset):
            show_change_percent = UNSET
        else:
            show_change_percent = self.show_change_percent

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if view is not UNSET:
            field_dict["view"] = view
        if sort is not UNSET:
            field_dict["sort"] = sort
        if direction is not UNSET:
            field_dict["direction"] = direction
        if hide_empty_rows is not UNSET:
            field_dict["hideEmptyRows"] = hide_empty_rows
        if top is not UNSET:
            field_dict["top"] = top
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if show_previous_cost is not UNSET:
            field_dict["showPreviousCost"] = show_previous_cost
        if show_change is not UNSET:
            field_dict["showChange"] = show_change
        if show_change_percent is not UNSET:
            field_dict["showChangePercent"] = show_change_percent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_view(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        view = _parse_view(d.pop("view", UNSET))

        def _parse_sort(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sort = _parse_sort(d.pop("sort", UNSET))

        def _parse_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))

        def _parse_hide_empty_rows(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        hide_empty_rows = _parse_hide_empty_rows(d.pop("hideEmptyRows", UNSET))

        def _parse_top(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        top = _parse_top(d.pop("top", UNSET))

        def _parse_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decimals = _parse_decimals(d.pop("decimals", UNSET))

        def _parse_show_previous_cost(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_previous_cost = _parse_show_previous_cost(d.pop("showPreviousCost", UNSET))

        def _parse_show_change(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_change = _parse_show_change(d.pop("showChange", UNSET))

        def _parse_show_change_percent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_change_percent = _parse_show_change_percent(
            d.pop("showChangePercent", UNSET)
        )

        widget_table_options_model = cls(
            view=view,
            sort=sort,
            direction=direction,
            hide_empty_rows=hide_empty_rows,
            top=top,
            decimals=decimals,
            show_previous_cost=show_previous_cost,
            show_change=show_change,
            show_change_percent=show_change_percent,
        )

        return widget_table_options_model
