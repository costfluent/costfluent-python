from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.widget_range_model import WidgetRangeModel
    from ..models.widget_table_options_model import WidgetTableOptionsModel


T = TypeVar("T", bound="WidgetOptionsModel")


@_attrs_define
class WidgetOptionsModel:
    """
    Attributes:
        palette (None | str | Unset):
        table (None | Unset | WidgetTableOptionsModel):
        range_ (None | Unset | WidgetRangeModel):
        use_dashboard_grouping (bool | None | Unset):
    """

    palette: None | str | Unset = UNSET
    table: None | Unset | WidgetTableOptionsModel = UNSET
    range_: None | Unset | WidgetRangeModel = UNSET
    use_dashboard_grouping: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.widget_range_model import WidgetRangeModel
        from ..models.widget_table_options_model import WidgetTableOptionsModel

        palette: None | str | Unset
        if isinstance(self.palette, Unset):
            palette = UNSET
        else:
            palette = self.palette

        table: dict[str, Any] | None | Unset
        if isinstance(self.table, Unset):
            table = UNSET
        elif isinstance(self.table, WidgetTableOptionsModel):
            table = self.table.to_dict()
        else:
            table = self.table

        range_: dict[str, Any] | None | Unset
        if isinstance(self.range_, Unset):
            range_ = UNSET
        elif isinstance(self.range_, WidgetRangeModel):
            range_ = self.range_.to_dict()
        else:
            range_ = self.range_

        use_dashboard_grouping: bool | None | Unset
        if isinstance(self.use_dashboard_grouping, Unset):
            use_dashboard_grouping = UNSET
        else:
            use_dashboard_grouping = self.use_dashboard_grouping

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if palette is not UNSET:
            field_dict["palette"] = palette
        if table is not UNSET:
            field_dict["table"] = table
        if range_ is not UNSET:
            field_dict["range"] = range_
        if use_dashboard_grouping is not UNSET:
            field_dict["useDashboardGrouping"] = use_dashboard_grouping

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.widget_range_model import WidgetRangeModel
        from ..models.widget_table_options_model import WidgetTableOptionsModel

        d = dict(src_dict)

        def _parse_palette(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        palette = _parse_palette(d.pop("palette", UNSET))

        def _parse_table(data: object) -> None | Unset | WidgetTableOptionsModel:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                table_type_0 = WidgetTableOptionsModel.from_dict(data)

                return table_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WidgetTableOptionsModel, data)

        table = _parse_table(d.pop("table", UNSET))

        def _parse_range_(data: object) -> None | Unset | WidgetRangeModel:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                range_type_0 = WidgetRangeModel.from_dict(data)

                return range_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WidgetRangeModel, data)

        range_ = _parse_range_(d.pop("range", UNSET))

        def _parse_use_dashboard_grouping(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_dashboard_grouping = _parse_use_dashboard_grouping(
            d.pop("useDashboardGrouping", UNSET)
        )

        widget_options_model = cls(
            palette=palette,
            table=table,
            range_=range_,
            use_dashboard_grouping=use_dashboard_grouping,
        )

        return widget_options_model
