from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_report_sql_unsupported_response import (
        CostReportSqlUnsupportedResponse,
    )


T = TypeVar("T", bound="CostReportSqlResponse")


@_attrs_define
class CostReportSqlResponse:
    """
    Attributes:
        dialect (str):
        unsupported (list[CostReportSqlUnsupportedResponse]):
        sql (None | str | Unset):
    """

    dialect: str
    unsupported: list[CostReportSqlUnsupportedResponse]
    sql: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        dialect = self.dialect

        unsupported = []
        for unsupported_item_data in self.unsupported:
            unsupported_item = unsupported_item_data.to_dict()
            unsupported.append(unsupported_item)

        sql: None | str | Unset
        if isinstance(self.sql, Unset):
            sql = UNSET
        else:
            sql = self.sql

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dialect": dialect,
                "unsupported": unsupported,
            }
        )
        if sql is not UNSET:
            field_dict["sql"] = sql

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_sql_unsupported_response import (
            CostReportSqlUnsupportedResponse,
        )

        d = dict(src_dict)
        dialect = d.pop("dialect")

        unsupported = []
        _unsupported = d.pop("unsupported")
        for unsupported_item_data in _unsupported:
            unsupported_item = CostReportSqlUnsupportedResponse.from_dict(
                unsupported_item_data
            )

            unsupported.append(unsupported_item)

        def _parse_sql(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sql = _parse_sql(d.pop("sql", UNSET))

        cost_report_sql_response = cls(
            dialect=dialect,
            unsupported=unsupported,
            sql=sql,
        )

        return cost_report_sql_response
