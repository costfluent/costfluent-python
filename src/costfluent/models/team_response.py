from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TeamResponse")


@_attrs_define
class TeamResponse:
    """
    Attributes:
        id (str):
        name (str):
        visibility (str):
        is_system_team (bool):
        member_count (int):
        created_at (datetime.datetime):
        description (None | str | Unset):
    """

    id: str
    name: str
    visibility: str
    is_system_team: bool
    member_count: int
    created_at: datetime.datetime
    description: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        visibility = self.visibility

        is_system_team = self.is_system_team

        member_count = self.member_count

        created_at = self.created_at.isoformat()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "visibility": visibility,
                "isSystemTeam": is_system_team,
                "memberCount": member_count,
                "createdAt": created_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        visibility = d.pop("visibility")

        is_system_team = d.pop("isSystemTeam")

        member_count = d.pop("memberCount")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        team_response = cls(
            id=id,
            name=name,
            visibility=visibility,
            is_system_team=is_system_team,
            member_count=member_count,
            created_at=created_at,
            description=description,
        )

        return team_response
