from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.budget_alert_basis_value import BudgetAlertBasisValue
from ..types import UNSET, Unset

T = TypeVar("T", bound="BudgetAlertRequest")


@_attrs_define
class BudgetAlertRequest:
    """
    Attributes:
        threshold_percent (int | Unset):
        basis (BudgetAlertBasisValue | Unset):
        app_ids (list[str] | None | Unset):
    """

    threshold_percent: int | Unset = UNSET
    basis: BudgetAlertBasisValue | Unset = UNSET
    app_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        threshold_percent = self.threshold_percent

        basis: str | Unset = UNSET
        if not isinstance(self.basis, Unset):
            basis = self.basis.value

        app_ids: list[str] | None | Unset
        if isinstance(self.app_ids, Unset):
            app_ids = UNSET
        elif isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if threshold_percent is not UNSET:
            field_dict["thresholdPercent"] = threshold_percent
        if basis is not UNSET:
            field_dict["basis"] = basis
        if app_ids is not UNSET:
            field_dict["appIds"] = app_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        threshold_percent = d.pop("thresholdPercent", UNSET)

        _basis = d.pop("basis", UNSET)
        basis: BudgetAlertBasisValue | Unset
        if isinstance(_basis, Unset):
            basis = UNSET
        else:
            basis = BudgetAlertBasisValue(_basis)

        def _parse_app_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                app_ids_type_0 = cast(list[str], data)

                return app_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        app_ids = _parse_app_ids(d.pop("appIds", UNSET))

        budget_alert_request = cls(
            threshold_percent=threshold_percent,
            basis=basis,
            app_ids=app_ids,
        )

        return budget_alert_request
