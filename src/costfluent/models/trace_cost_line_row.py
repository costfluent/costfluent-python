from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_cost_line_tag import TraceCostLineTag


T = TypeVar("T", bound="TraceCostLineRow")


@_attrs_define
class TraceCostLineRow:
    """
    Attributes:
        provider (None | str | Unset):
        billing_account (None | str | Unset):
        sub_account (None | str | Unset):
        service_name (None | str | Unset):
        service_category (None | str | Unset):
        region (None | str | Unset):
        resource_group (None | str | Unset):
        cluster (None | str | Unset):
        namespace (None | str | Unset):
        charge_category (None | str | Unset):
        charge_date (datetime.date | None | Unset):
        tags (list[TraceCostLineTag] | None | Unset):
        usage_unit (None | str | Unset):
    """

    provider: None | str | Unset = UNSET
    billing_account: None | str | Unset = UNSET
    sub_account: None | str | Unset = UNSET
    service_name: None | str | Unset = UNSET
    service_category: None | str | Unset = UNSET
    region: None | str | Unset = UNSET
    resource_group: None | str | Unset = UNSET
    cluster: None | str | Unset = UNSET
    namespace: None | str | Unset = UNSET
    charge_category: None | str | Unset = UNSET
    charge_date: datetime.date | None | Unset = UNSET
    tags: list[TraceCostLineTag] | None | Unset = UNSET
    usage_unit: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        else:
            provider = self.provider

        billing_account: None | str | Unset
        if isinstance(self.billing_account, Unset):
            billing_account = UNSET
        else:
            billing_account = self.billing_account

        sub_account: None | str | Unset
        if isinstance(self.sub_account, Unset):
            sub_account = UNSET
        else:
            sub_account = self.sub_account

        service_name: None | str | Unset
        if isinstance(self.service_name, Unset):
            service_name = UNSET
        else:
            service_name = self.service_name

        service_category: None | str | Unset
        if isinstance(self.service_category, Unset):
            service_category = UNSET
        else:
            service_category = self.service_category

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        resource_group: None | str | Unset
        if isinstance(self.resource_group, Unset):
            resource_group = UNSET
        else:
            resource_group = self.resource_group

        cluster: None | str | Unset
        if isinstance(self.cluster, Unset):
            cluster = UNSET
        else:
            cluster = self.cluster

        namespace: None | str | Unset
        if isinstance(self.namespace, Unset):
            namespace = UNSET
        else:
            namespace = self.namespace

        charge_category: None | str | Unset
        if isinstance(self.charge_category, Unset):
            charge_category = UNSET
        else:
            charge_category = self.charge_category

        charge_date: None | str | Unset
        if isinstance(self.charge_date, Unset):
            charge_date = UNSET
        elif isinstance(self.charge_date, datetime.date):
            charge_date = self.charge_date.isoformat()
        else:
            charge_date = self.charge_date

        tags: list[dict[str, Any]] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item = tags_type_0_item_data.to_dict()
                tags.append(tags_type_0_item)

        else:
            tags = self.tags

        usage_unit: None | str | Unset
        if isinstance(self.usage_unit, Unset):
            usage_unit = UNSET
        else:
            usage_unit = self.usage_unit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if provider is not UNSET:
            field_dict["provider"] = provider
        if billing_account is not UNSET:
            field_dict["billingAccount"] = billing_account
        if sub_account is not UNSET:
            field_dict["subAccount"] = sub_account
        if service_name is not UNSET:
            field_dict["serviceName"] = service_name
        if service_category is not UNSET:
            field_dict["serviceCategory"] = service_category
        if region is not UNSET:
            field_dict["region"] = region
        if resource_group is not UNSET:
            field_dict["resourceGroup"] = resource_group
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if charge_category is not UNSET:
            field_dict["chargeCategory"] = charge_category
        if charge_date is not UNSET:
            field_dict["chargeDate"] = charge_date
        if tags is not UNSET:
            field_dict["tags"] = tags
        if usage_unit is not UNSET:
            field_dict["usageUnit"] = usage_unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.trace_cost_line_tag import TraceCostLineTag

        d = dict(src_dict)

        def _parse_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_billing_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_account = _parse_billing_account(d.pop("billingAccount", UNSET))

        def _parse_sub_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sub_account = _parse_sub_account(d.pop("subAccount", UNSET))

        def _parse_service_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_name = _parse_service_name(d.pop("serviceName", UNSET))

        def _parse_service_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_category = _parse_service_category(d.pop("serviceCategory", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        def _parse_resource_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_group = _parse_resource_group(d.pop("resourceGroup", UNSET))

        def _parse_cluster(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cluster = _parse_cluster(d.pop("cluster", UNSET))

        def _parse_namespace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        namespace = _parse_namespace(d.pop("namespace", UNSET))

        def _parse_charge_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        charge_category = _parse_charge_category(d.pop("chargeCategory", UNSET))

        def _parse_charge_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charge_date_type_0 = datetime.date.fromisoformat(data)

                return charge_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        charge_date = _parse_charge_date(d.pop("chargeDate", UNSET))

        def _parse_tags(data: object) -> list[TraceCostLineTag] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in _tags_type_0:
                    tags_type_0_item = TraceCostLineTag.from_dict(tags_type_0_item_data)

                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TraceCostLineTag] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_usage_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        usage_unit = _parse_usage_unit(d.pop("usageUnit", UNSET))

        trace_cost_line_row = cls(
            provider=provider,
            billing_account=billing_account,
            sub_account=sub_account,
            service_name=service_name,
            service_category=service_category,
            region=region,
            resource_group=resource_group,
            cluster=cluster,
            namespace=namespace,
            charge_category=charge_category,
            charge_date=charge_date,
            tags=tags,
            usage_unit=usage_unit,
        )

        return trace_cost_line_row
