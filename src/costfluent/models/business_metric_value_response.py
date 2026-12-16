from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.business_metric_value_response_labels import (
        BusinessMetricValueResponseLabels,
    )


T = TypeVar("T", bound="BusinessMetricValueResponse")


@_attrs_define
class BusinessMetricValueResponse:
    """
    Attributes:
        date (datetime.date):
        amount (str):
        labels (BusinessMetricValueResponseLabels):
        hour (datetime.datetime | None | Unset):
    """

    date: datetime.date
    amount: str
    labels: BusinessMetricValueResponseLabels
    hour: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        amount = self.amount

        labels = self.labels.to_dict()

        hour: None | str | Unset
        if isinstance(self.hour, Unset):
            hour = UNSET
        elif isinstance(self.hour, datetime.datetime):
            hour = self.hour.isoformat()
        else:
            hour = self.hour

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "amount": amount,
                "labels": labels,
            }
        )
        if hour is not UNSET:
            field_dict["hour"] = hour

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.business_metric_value_response_labels import (
            BusinessMetricValueResponseLabels,
        )

        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        amount = d.pop("amount")

        labels = BusinessMetricValueResponseLabels.from_dict(d.pop("labels"))

        def _parse_hour(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                hour_type_0 = datetime.datetime.fromisoformat(data)

                return hour_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        hour = _parse_hour(d.pop("hour", UNSET))

        business_metric_value_response = cls(
            date=date,
            amount=amount,
            labels=labels,
            hour=hour,
        )

        return business_metric_value_response
