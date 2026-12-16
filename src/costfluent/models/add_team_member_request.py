from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddTeamMemberRequest")


@_attrs_define
class AddTeamMemberRequest:
    """
    Attributes:
        user_id (str):
        role (str):
        is_team_manager (bool | Unset):
    """

    user_id: str
    role: str
    is_team_manager: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        role = self.role

        is_team_manager = self.is_team_manager

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "userId": user_id,
                "role": role,
            }
        )
        if is_team_manager is not UNSET:
            field_dict["isTeamManager"] = is_team_manager

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        user_id = d.pop("userId")

        role = d.pop("role")

        is_team_manager = d.pop("isTeamManager", UNSET)

        add_team_member_request = cls(
            user_id=user_id,
            role=role,
            is_team_manager=is_team_manager,
        )

        return add_team_member_request
