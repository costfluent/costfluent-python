from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTeamRequest")


@_attrs_define
class UpdateTeamRequest:
    """
    Attributes:
        name (str):
        description (None | str | Unset):
        visibility (None | str | Unset):
        anomaly_app_ids (list[str] | None | Unset):
    """

    name: str
    description: None | str | Unset = UNSET
    visibility: None | str | Unset = UNSET
    anomaly_app_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        visibility: None | str | Unset
        if isinstance(self.visibility, Unset):
            visibility = UNSET
        else:
            visibility = self.visibility

        anomaly_app_ids: list[str] | None | Unset
        if isinstance(self.anomaly_app_ids, Unset):
            anomaly_app_ids = UNSET
        elif isinstance(self.anomaly_app_ids, list):
            anomaly_app_ids = self.anomaly_app_ids

        else:
            anomaly_app_ids = self.anomaly_app_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if anomaly_app_ids is not UNSET:
            field_dict["anomalyAppIds"] = anomaly_app_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_visibility(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        visibility = _parse_visibility(d.pop("visibility", UNSET))

        def _parse_anomaly_app_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                anomaly_app_ids_type_0 = cast(list[str], data)

                return anomaly_app_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        anomaly_app_ids = _parse_anomaly_app_ids(d.pop("anomalyAppIds", UNSET))

        update_team_request = cls(
            name=name,
            description=description,
            visibility=visibility,
            anomaly_app_ids=anomaly_app_ids,
        )

        return update_team_request
