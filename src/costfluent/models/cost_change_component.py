from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_run_rate import CostRunRate


T = TypeVar("T", bound="CostChangeComponent")


@_attrs_define
class CostChangeComponent:
    """
    Attributes:
        value (str):
        current_cost (str):
        previous_cost (str):
        change (str):
        kind (str):
        start_day (datetime.date | None | Unset):
        run_rate (CostRunRate | None | Unset):
    """

    value: str
    current_cost: str
    previous_cost: str
    change: str
    kind: str
    start_day: datetime.date | None | Unset = UNSET
    run_rate: CostRunRate | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_run_rate import CostRunRate

        value = self.value

        current_cost = self.current_cost

        previous_cost = self.previous_cost

        change = self.change

        kind = self.kind

        start_day: None | str | Unset
        if isinstance(self.start_day, Unset):
            start_day = UNSET
        elif isinstance(self.start_day, datetime.date):
            start_day = self.start_day.isoformat()
        else:
            start_day = self.start_day

        run_rate: dict[str, Any] | None | Unset
        if isinstance(self.run_rate, Unset):
            run_rate = UNSET
        elif isinstance(self.run_rate, CostRunRate):
            run_rate = self.run_rate.to_dict()
        else:
            run_rate = self.run_rate

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "currentCost": current_cost,
                "previousCost": previous_cost,
                "change": change,
                "kind": kind,
            }
        )
        if start_day is not UNSET:
            field_dict["startDay"] = start_day
        if run_rate is not UNSET:
            field_dict["runRate"] = run_rate

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_run_rate import CostRunRate

        d = dict(src_dict)
        value = d.pop("value")

        current_cost = d.pop("currentCost")

        previous_cost = d.pop("previousCost")

        change = d.pop("change")

        kind = d.pop("kind")

        def _parse_start_day(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_day_type_0 = datetime.date.fromisoformat(data)

                return start_day_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_day = _parse_start_day(d.pop("startDay", UNSET))

        def _parse_run_rate(data: object) -> CostRunRate | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                run_rate_type_0 = CostRunRate.from_dict(data)

                return run_rate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostRunRate | None | Unset, data)

        run_rate = _parse_run_rate(d.pop("runRate", UNSET))

        cost_change_component = cls(
            value=value,
            current_cost=current_cost,
            previous_cost=previous_cost,
            change=change,
            kind=kind,
            start_day=start_day,
            run_rate=run_rate,
        )

        return cost_change_component
