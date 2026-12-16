from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_member_response import TeamMemberResponse
    from ..models.team_workspace_access_response import TeamWorkspaceAccessResponse


T = TypeVar("T", bound="TeamDetailResponse")


@_attrs_define
class TeamDetailResponse:
    """
    Attributes:
        id (str):
        name (str):
        visibility (str):
        is_system_team (bool):
        members (list[TeamMemberResponse]):
        workspace_access (list[TeamWorkspaceAccessResponse]):
        anomaly_app_ids (list[str]):
        created_at (datetime.datetime):
        description (None | str | Unset):
    """

    id: str
    name: str
    visibility: str
    is_system_team: bool
    members: list[TeamMemberResponse]
    workspace_access: list[TeamWorkspaceAccessResponse]
    anomaly_app_ids: list[str]
    created_at: datetime.datetime
    description: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        visibility = self.visibility

        is_system_team = self.is_system_team

        members = []
        for members_item_data in self.members:
            members_item = members_item_data.to_dict()
            members.append(members_item)

        workspace_access = []
        for workspace_access_item_data in self.workspace_access:
            workspace_access_item = workspace_access_item_data.to_dict()
            workspace_access.append(workspace_access_item)

        anomaly_app_ids = self.anomaly_app_ids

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
                "members": members,
                "workspaceAccess": workspace_access,
                "anomalyAppIds": anomaly_app_ids,
                "createdAt": created_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.team_member_response import TeamMemberResponse
        from ..models.team_workspace_access_response import TeamWorkspaceAccessResponse

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        visibility = d.pop("visibility")

        is_system_team = d.pop("isSystemTeam")

        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = TeamMemberResponse.from_dict(members_item_data)

            members.append(members_item)

        workspace_access = []
        _workspace_access = d.pop("workspaceAccess")
        for workspace_access_item_data in _workspace_access:
            workspace_access_item = TeamWorkspaceAccessResponse.from_dict(
                workspace_access_item_data
            )

            workspace_access.append(workspace_access_item)

        anomaly_app_ids = cast(list[str], d.pop("anomalyAppIds"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        team_detail_response = cls(
            id=id,
            name=name,
            visibility=visibility,
            is_system_team=is_system_team,
            members=members,
            workspace_access=workspace_access,
            anomaly_app_ids=anomaly_app_ids,
            created_at=created_at,
            description=description,
        )

        return team_detail_response
