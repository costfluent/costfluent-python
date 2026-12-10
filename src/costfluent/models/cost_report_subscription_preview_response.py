from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_report_subscription_preview_figures import (
        CostReportSubscriptionPreviewFigures,
    )
    from ..models.cost_report_subscription_preview_row import (
        CostReportSubscriptionPreviewRow,
    )


T = TypeVar("T", bound="CostReportSubscriptionPreviewResponse")


@_attrs_define
class CostReportSubscriptionPreviewResponse:
    """
    Attributes:
        app_key (str):
        language (str):
        subject (str):
        rows (list[CostReportSubscriptionPreviewRow]):
        link_only (bool):
        figures (CostReportSubscriptionPreviewFigures | None | Unset):
    """

    app_key: str
    language: str
    subject: str
    rows: list[CostReportSubscriptionPreviewRow]
    link_only: bool
    figures: CostReportSubscriptionPreviewFigures | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_report_subscription_preview_figures import (
            CostReportSubscriptionPreviewFigures,
        )

        app_key = self.app_key

        language = self.language

        subject = self.subject

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        link_only = self.link_only

        figures: dict[str, Any] | None | Unset
        if isinstance(self.figures, Unset):
            figures = UNSET
        elif isinstance(self.figures, CostReportSubscriptionPreviewFigures):
            figures = self.figures.to_dict()
        else:
            figures = self.figures

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appKey": app_key,
                "language": language,
                "subject": subject,
                "rows": rows,
                "linkOnly": link_only,
            }
        )
        if figures is not UNSET:
            field_dict["figures"] = figures

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_subscription_preview_figures import (
            CostReportSubscriptionPreviewFigures,
        )
        from ..models.cost_report_subscription_preview_row import (
            CostReportSubscriptionPreviewRow,
        )

        d = dict(src_dict)
        app_key = d.pop("appKey")

        language = d.pop("language")

        subject = d.pop("subject")

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = CostReportSubscriptionPreviewRow.from_dict(rows_item_data)

            rows.append(rows_item)

        link_only = d.pop("linkOnly")

        def _parse_figures(
            data: object,
        ) -> CostReportSubscriptionPreviewFigures | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                figures_type_0 = CostReportSubscriptionPreviewFigures.from_dict(data)

                return figures_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostReportSubscriptionPreviewFigures | None | Unset, data)

        figures = _parse_figures(d.pop("figures", UNSET))

        cost_report_subscription_preview_response = cls(
            app_key=app_key,
            language=language,
            subject=subject,
            rows=rows,
            link_only=link_only,
            figures=figures,
        )

        return cost_report_subscription_preview_response
