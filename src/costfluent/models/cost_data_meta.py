from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billed_through_connection import BilledThroughConnection
    from ..models.currency_presentation import CurrencyPresentation
    from ..models.provider_unstated_cost import ProviderUnstatedCost
    from ..models.report_grouping_response import ReportGroupingResponse


T = TypeVar("T", bound="CostDataMeta")


@_attrs_define
class CostDataMeta:
    """
    Attributes:
        amount (str):
        amount_unstated (list[ProviderUnstatedCost]):
        start_date (datetime.date):
        end_date (datetime.date):
        time_zone (str):
        granularity (str):
        measure (str):
        total_records (int):
        presentation (CurrencyPresentation):
        commitment_discounts (str):
        idle_capacity_spread (str):
        connections_without_hours (list[str]):
        billed_through (list[BilledThroughConnection]):
        includes_sample_data (bool):
        data_version (str):
        date_interval (None | str | Unset):
        count_of (None | ReportGroupingResponse | Unset):
        total_cost (None | str | Unset):
        total_estimated_cost (None | str | Unset):
        currency (None | str | Unset):
        history_floor (datetime.date | None | Unset):
        data_through (datetime.date | None | Unset):
        settled_through (datetime.date | None | Unset):
    """

    amount: str
    amount_unstated: list[ProviderUnstatedCost]
    start_date: datetime.date
    end_date: datetime.date
    time_zone: str
    granularity: str
    measure: str
    total_records: int
    presentation: CurrencyPresentation
    commitment_discounts: str
    idle_capacity_spread: str
    connections_without_hours: list[str]
    billed_through: list[BilledThroughConnection]
    includes_sample_data: bool
    data_version: str
    date_interval: None | str | Unset = UNSET
    count_of: None | ReportGroupingResponse | Unset = UNSET
    total_cost: None | str | Unset = UNSET
    total_estimated_cost: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET
    history_floor: datetime.date | None | Unset = UNSET
    data_through: datetime.date | None | Unset = UNSET
    settled_through: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_grouping_response import ReportGroupingResponse

        amount = self.amount

        amount_unstated = []
        for amount_unstated_item_data in self.amount_unstated:
            amount_unstated_item = amount_unstated_item_data.to_dict()
            amount_unstated.append(amount_unstated_item)

        start_date = self.start_date.isoformat()

        end_date = self.end_date.isoformat()

        time_zone = self.time_zone

        granularity = self.granularity

        measure = self.measure

        total_records = self.total_records

        presentation = self.presentation.to_dict()

        commitment_discounts = self.commitment_discounts

        idle_capacity_spread = self.idle_capacity_spread

        connections_without_hours = self.connections_without_hours

        billed_through = []
        for billed_through_item_data in self.billed_through:
            billed_through_item = billed_through_item_data.to_dict()
            billed_through.append(billed_through_item)

        includes_sample_data = self.includes_sample_data

        data_version = self.data_version

        date_interval: None | str | Unset
        if isinstance(self.date_interval, Unset):
            date_interval = UNSET
        else:
            date_interval = self.date_interval

        count_of: dict[str, Any] | None | Unset
        if isinstance(self.count_of, Unset):
            count_of = UNSET
        elif isinstance(self.count_of, ReportGroupingResponse):
            count_of = self.count_of.to_dict()
        else:
            count_of = self.count_of

        total_cost: None | str | Unset
        if isinstance(self.total_cost, Unset):
            total_cost = UNSET
        else:
            total_cost = self.total_cost

        total_estimated_cost: None | str | Unset
        if isinstance(self.total_estimated_cost, Unset):
            total_estimated_cost = UNSET
        else:
            total_estimated_cost = self.total_estimated_cost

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

        data_through: None | str | Unset
        if isinstance(self.data_through, Unset):
            data_through = UNSET
        elif isinstance(self.data_through, datetime.date):
            data_through = self.data_through.isoformat()
        else:
            data_through = self.data_through

        settled_through: None | str | Unset
        if isinstance(self.settled_through, Unset):
            settled_through = UNSET
        elif isinstance(self.settled_through, datetime.date):
            settled_through = self.settled_through.isoformat()
        else:
            settled_through = self.settled_through

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "amount": amount,
                "amountUnstated": amount_unstated,
                "startDate": start_date,
                "endDate": end_date,
                "timeZone": time_zone,
                "granularity": granularity,
                "measure": measure,
                "totalRecords": total_records,
                "presentation": presentation,
                "commitmentDiscounts": commitment_discounts,
                "idleCapacitySpread": idle_capacity_spread,
                "connectionsWithoutHours": connections_without_hours,
                "billedThrough": billed_through,
                "includesSampleData": includes_sample_data,
                "dataVersion": data_version,
            }
        )
        if date_interval is not UNSET:
            field_dict["dateInterval"] = date_interval
        if count_of is not UNSET:
            field_dict["countOf"] = count_of
        if total_cost is not UNSET:
            field_dict["totalCost"] = total_cost
        if total_estimated_cost is not UNSET:
            field_dict["totalEstimatedCost"] = total_estimated_cost
        if currency is not UNSET:
            field_dict["currency"] = currency
        if history_floor is not UNSET:
            field_dict["historyFloor"] = history_floor
        if data_through is not UNSET:
            field_dict["dataThrough"] = data_through
        if settled_through is not UNSET:
            field_dict["settledThrough"] = settled_through

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billed_through_connection import BilledThroughConnection
        from ..models.currency_presentation import CurrencyPresentation
        from ..models.provider_unstated_cost import ProviderUnstatedCost
        from ..models.report_grouping_response import ReportGroupingResponse

        d = dict(src_dict)
        amount = d.pop("amount")

        amount_unstated = []
        _amount_unstated = d.pop("amountUnstated")
        for amount_unstated_item_data in _amount_unstated:
            amount_unstated_item = ProviderUnstatedCost.from_dict(
                amount_unstated_item_data
            )

            amount_unstated.append(amount_unstated_item)

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        time_zone = d.pop("timeZone")

        granularity = d.pop("granularity")

        measure = d.pop("measure")

        total_records = d.pop("totalRecords")

        presentation = CurrencyPresentation.from_dict(d.pop("presentation"))

        commitment_discounts = d.pop("commitmentDiscounts")

        idle_capacity_spread = d.pop("idleCapacitySpread")

        connections_without_hours = cast(list[str], d.pop("connectionsWithoutHours"))

        billed_through = []
        _billed_through = d.pop("billedThrough")
        for billed_through_item_data in _billed_through:
            billed_through_item = BilledThroughConnection.from_dict(
                billed_through_item_data
            )

            billed_through.append(billed_through_item)

        includes_sample_data = d.pop("includesSampleData")

        data_version = d.pop("dataVersion")

        def _parse_date_interval(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date_interval = _parse_date_interval(d.pop("dateInterval", UNSET))

        def _parse_count_of(data: object) -> None | ReportGroupingResponse | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                count_of_type_0 = ReportGroupingResponse.from_dict(data)

                return count_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGroupingResponse | Unset, data)

        count_of = _parse_count_of(d.pop("countOf", UNSET))

        def _parse_total_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_cost = _parse_total_cost(d.pop("totalCost", UNSET))

        def _parse_total_estimated_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_estimated_cost = _parse_total_estimated_cost(
            d.pop("totalEstimatedCost", UNSET)
        )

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

        def _parse_data_through(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                data_through_type_0 = datetime.date.fromisoformat(data)

                return data_through_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        data_through = _parse_data_through(d.pop("dataThrough", UNSET))

        def _parse_settled_through(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                settled_through_type_0 = datetime.date.fromisoformat(data)

                return settled_through_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        settled_through = _parse_settled_through(d.pop("settledThrough", UNSET))

        cost_data_meta = cls(
            amount=amount,
            amount_unstated=amount_unstated,
            start_date=start_date,
            end_date=end_date,
            time_zone=time_zone,
            granularity=granularity,
            measure=measure,
            total_records=total_records,
            presentation=presentation,
            commitment_discounts=commitment_discounts,
            idle_capacity_spread=idle_capacity_spread,
            connections_without_hours=connections_without_hours,
            billed_through=billed_through,
            includes_sample_data=includes_sample_data,
            data_version=data_version,
            date_interval=date_interval,
            count_of=count_of,
            total_cost=total_cost,
            total_estimated_cost=total_estimated_cost,
            currency=currency,
            history_floor=history_floor,
            data_through=data_through,
            settled_through=settled_through,
        )

        return cost_data_meta
