import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.paginated_response_of_change_event_response import (
    PaginatedResponseOfChangeEventResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    workspace_id: str,
    start_date: datetime.date,
    end_date: datetime.date,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    json_start_date = start_date.isoformat()
    params["startDate"] = json_start_date

    json_end_date = end_date.isoformat()
    params["endDate"] = json_end_date

    params["page"] = page

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/change-events",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | PaginatedResponseOfChangeEventResponse | None:
    if response.status_code == 200:
        response_200 = PaginatedResponseOfChangeEventResponse.from_dict(response.json())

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
) -> Response[ApiError | PaginatedResponseOfChangeEventResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    start_date: datetime.date,
    end_date: datetime.date,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> Response[ApiError | PaginatedResponseOfChangeEventResponse]:
    """List change events

     Returns the changes the workspace's connections reported whose UTC day falls in the range, newest
    first: production deployments and merged pull requests from GitHub, and commitments starting or
    ending on the bill. A commitment's events list only where the workspace reads its whole connection,
    because a commitment discounts accounts beyond the one holding it. The pages hold at most the
    range's 2,000 newest events; a shorter range reaches older ones.

    Needs a token with `viewCostReports` on the workspace.

    Args:
        workspace_id (str):
        start_date (datetime.date):
        end_date (datetime.date):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PaginatedResponseOfChangeEventResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        start_date=start_date,
        end_date=end_date,
        page=page,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    start_date: datetime.date,
    end_date: datetime.date,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> ApiError | PaginatedResponseOfChangeEventResponse | None:
    """List change events

     Returns the changes the workspace's connections reported whose UTC day falls in the range, newest
    first: production deployments and merged pull requests from GitHub, and commitments starting or
    ending on the bill. A commitment's events list only where the workspace reads its whole connection,
    because a commitment discounts accounts beyond the one holding it. The pages hold at most the
    range's 2,000 newest events; a shorter range reaches older ones.

    Needs a token with `viewCostReports` on the workspace.

    Args:
        workspace_id (str):
        start_date (datetime.date):
        end_date (datetime.date):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PaginatedResponseOfChangeEventResponse
    """

    return sync_detailed(
        client=client,
        workspace_id=workspace_id,
        start_date=start_date,
        end_date=end_date,
        page=page,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    start_date: datetime.date,
    end_date: datetime.date,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> Response[ApiError | PaginatedResponseOfChangeEventResponse]:
    """List change events

     Returns the changes the workspace's connections reported whose UTC day falls in the range, newest
    first: production deployments and merged pull requests from GitHub, and commitments starting or
    ending on the bill. A commitment's events list only where the workspace reads its whole connection,
    because a commitment discounts accounts beyond the one holding it. The pages hold at most the
    range's 2,000 newest events; a shorter range reaches older ones.

    Needs a token with `viewCostReports` on the workspace.

    Args:
        workspace_id (str):
        start_date (datetime.date):
        end_date (datetime.date):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PaginatedResponseOfChangeEventResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        start_date=start_date,
        end_date=end_date,
        page=page,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    start_date: datetime.date,
    end_date: datetime.date,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> ApiError | PaginatedResponseOfChangeEventResponse | None:
    """List change events

     Returns the changes the workspace's connections reported whose UTC day falls in the range, newest
    first: production deployments and merged pull requests from GitHub, and commitments starting or
    ending on the bill. A commitment's events list only where the workspace reads its whole connection,
    because a commitment discounts accounts beyond the one holding it. The pages hold at most the
    range's 2,000 newest events; a shorter range reaches older ones.

    Needs a token with `viewCostReports` on the workspace.

    Args:
        workspace_id (str):
        start_date (datetime.date):
        end_date (datetime.date):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PaginatedResponseOfChangeEventResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            workspace_id=workspace_id,
            start_date=start_date,
            end_date=end_date,
            page=page,
            limit=limit,
        )
    ).parsed
