from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTeamMemberRequest")


@_attrs_define
class UpdateTeamMemberRequest:
    """
    Attributes:
        role (str):
        is_team_manager (bool | None | Unset):
    """

    role: str
    is_team_manager: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        role = self.role

        is_team_manager: bool | None | Unset
        if isinstance(self.is_team_manager, Unset):
            is_team_manager = UNSET
        else:
            is_team_manager = self.is_team_manager

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "role": role,
            }
        )
        if is_team_manager is not UNSET:
            field_dict["isTeamManager"] = is_team_manager

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        role = d.pop("role")

        def _parse_is_team_manager(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_team_manager = _parse_is_team_manager(d.pop("isTeamManager", UNSET))

        update_team_member_request = cls(
            role=role,
            is_team_manager=is_team_manager,
        )

        return update_team_member_request
