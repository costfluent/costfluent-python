from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.paginated_response_of_cost_report_month_snapshot_summary_response import (
    PaginatedResponseOfCostReportMonthSnapshotSummaryResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    cost_report_id: str,
    *,
    workspace_id: str,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    params["page"] = page

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/cost-reports/{cost_report_id}/month-snapshots".format(
            cost_report_id=quote(str(cost_report_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse | None:
    if response.status_code == 200:
        response_200 = (
            PaginatedResponseOfCostReportMonthSnapshotSummaryResponse.from_dict(
                response.json()
            )
        )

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
) -> Response[ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    cost_report_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> Response[ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse]:
    """List a cost report's recorded months

     Returns the months the saved report recorded, newest first, within the plan's history: on its
    workspace's record day (recordDay, the 16th unless an Owner sets another) each saved report keeps a
    copy of the previous month, its total and breakdown as the report read it then. The live figures
    keep following the providers' corrections; the record never changes. It is a copy to read the report
    against, not a period lock.

    Needs a token with `viewCosts` and `viewCostReports` on the workspace.

    Args:
        cost_report_id (str):
        workspace_id (str):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse]
    """

    kwargs = _get_kwargs(
        cost_report_id=cost_report_id,
        workspace_id=workspace_id,
        page=page,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    cost_report_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse | None:
    """List a cost report's recorded months

     Returns the months the saved report recorded, newest first, within the plan's history: on its
    workspace's record day (recordDay, the 16th unless an Owner sets another) each saved report keeps a
    copy of the previous month, its total and breakdown as the report read it then. The live figures
    keep following the providers' corrections; the record never changes. It is a copy to read the report
    against, not a period lock.

    Needs a token with `viewCosts` and `viewCostReports` on the workspace.

    Args:
        cost_report_id (str):
        workspace_id (str):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse
    """

    return sync_detailed(
        cost_report_id=cost_report_id,
        client=client,
        workspace_id=workspace_id,
        page=page,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    cost_report_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> Response[ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse]:
    """List a cost report's recorded months

     Returns the months the saved report recorded, newest first, within the plan's history: on its
    workspace's record day (recordDay, the 16th unless an Owner sets another) each saved report keeps a
    copy of the previous month, its total and breakdown as the report read it then. The live figures
    keep following the providers' corrections; the record never changes. It is a copy to read the report
    against, not a period lock.

    Needs a token with `viewCosts` and `viewCostReports` on the workspace.

    Args:
        cost_report_id (str):
        workspace_id (str):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse]
    """

    kwargs = _get_kwargs(
        cost_report_id=cost_report_id,
        workspace_id=workspace_id,
        page=page,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    cost_report_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse | None:
    """List a cost report's recorded months

     Returns the months the saved report recorded, newest first, within the plan's history: on its
    workspace's record day (recordDay, the 16th unless an Owner sets another) each saved report keeps a
    copy of the previous month, its total and breakdown as the report read it then. The live figures
    keep following the providers' corrections; the record never changes. It is a copy to read the report
    against, not a period lock.

    Needs a token with `viewCosts` and `viewCostReports` on the workspace.

    Args:
        cost_report_id (str):
        workspace_id (str):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PaginatedResponseOfCostReportMonthSnapshotSummaryResponse
    """

    return (
        await asyncio_detailed(
            cost_report_id=cost_report_id,
            client=client,
            workspace_id=workspace_id,
            page=page,
            limit=limit,
        )
    ).parsed
