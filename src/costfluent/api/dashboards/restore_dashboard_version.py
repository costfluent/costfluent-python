from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.dashboard_restored_response import DashboardRestoredResponse
from ...models.restore_dashboard_version_request import RestoreDashboardVersionRequest
from ...types import Response


def _get_kwargs(
    dashboard_id: str,
    version_id: str,
    *,
    body: RestoreDashboardVersionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/dashboards/{dashboard_id}/versions/{version_id}/restore".format(
            dashboard_id=quote(str(dashboard_id), safe=""),
            version_id=quote(str(version_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | DashboardRestoredResponse | None:
    if response.status_code == 200:
        response_200 = DashboardRestoredResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

        return response_404

    if response.status_code == 408:
        response_408 = ApiError.from_dict(response.json())

        return response_408

    if response.status_code == 413:
        response_413 = ApiError.from_dict(response.json())

        return response_413

    if response.status_code == 429:
        response_429 = ApiError.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ApiError.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ApiError.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | DashboardRestoredResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dashboard_id: str,
    version_id: str,
    *,
    client: AuthenticatedClient,
    body: RestoreDashboardVersionRequest,
) -> Response[ApiError | DashboardRestoredResponse]:
    """Restore dashboard version

     Puts the dashboard back as the version holds it: its title, range, saved filter and widgets. A
    widget still on the dashboard keeps its id; one removed since is added again with a new id; one
    added since is removed. A widget whose report was deleted is left out and named in skippedWidgets.
    The restore is recorded as the newest version.

    Needs a token with `updateDashboard` on the workspace.

    Args:
        dashboard_id (str):
        version_id (str):
        body (RestoreDashboardVersionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | DashboardRestoredResponse]
    """

    kwargs = _get_kwargs(
        dashboard_id=dashboard_id,
        version_id=version_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dashboard_id: str,
    version_id: str,
    *,
    client: AuthenticatedClient,
    body: RestoreDashboardVersionRequest,
) -> ApiError | DashboardRestoredResponse | None:
    """Restore dashboard version

     Puts the dashboard back as the version holds it: its title, range, saved filter and widgets. A
    widget still on the dashboard keeps its id; one removed since is added again with a new id; one
    added since is removed. A widget whose report was deleted is left out and named in skippedWidgets.
    The restore is recorded as the newest version.

    Needs a token with `updateDashboard` on the workspace.

    Args:
        dashboard_id (str):
        version_id (str):
        body (RestoreDashboardVersionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | DashboardRestoredResponse
    """

    return sync_detailed(
        dashboard_id=dashboard_id,
        version_id=version_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    dashboard_id: str,
    version_id: str,
    *,
    client: AuthenticatedClient,
    body: RestoreDashboardVersionRequest,
) -> Response[ApiError | DashboardRestoredResponse]:
    """Restore dashboard version

     Puts the dashboard back as the version holds it: its title, range, saved filter and widgets. A
    widget still on the dashboard keeps its id; one removed since is added again with a new id; one
    added since is removed. A widget whose report was deleted is left out and named in skippedWidgets.
    The restore is recorded as the newest version.

    Needs a token with `updateDashboard` on the workspace.

    Args:
        dashboard_id (str):
        version_id (str):
        body (RestoreDashboardVersionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | DashboardRestoredResponse]
    """

    kwargs = _get_kwargs(
        dashboard_id=dashboard_id,
        version_id=version_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dashboard_id: str,
    version_id: str,
    *,
    client: AuthenticatedClient,
    body: RestoreDashboardVersionRequest,
) -> ApiError | DashboardRestoredResponse | None:
    """Restore dashboard version

     Puts the dashboard back as the version holds it: its title, range, saved filter and widgets. A
    widget still on the dashboard keeps its id; one removed since is added again with a new id; one
    added since is removed. A widget whose report was deleted is left out and named in skippedWidgets.
    The restore is recorded as the newest version.

    Needs a token with `updateDashboard` on the workspace.

    Args:
        dashboard_id (str):
        version_id (str):
        body (RestoreDashboardVersionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | DashboardRestoredResponse
    """

    return (
        await asyncio_detailed(
            dashboard_id=dashboard_id,
            version_id=version_id,
            client=client,
            body=body,
        )
    ).parsed
