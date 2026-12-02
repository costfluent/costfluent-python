from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cost_report_sql_response import CostReportSqlResponse
from ...types import UNSET, Response


def _get_kwargs(
    cost_report_id: str,
    *,
    workspace_id: str,
    dialect: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    params["dialect"] = dialect

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/cost-reports/{cost_report_id}/sql".format(
            cost_report_id=quote(str(cost_report_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CostReportSqlResponse | None:
    if response.status_code == 200:
        response_200 = CostReportSqlResponse.from_dict(response.json())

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
) -> Response[ApiError | CostReportSqlResponse]:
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
    dialect: str,
) -> Response[ApiError | CostReportSqlResponse]:
    """Get cost report SQL

     Returns the SQL behind a report over the bucket export's FOCUS columns in one warehouse's syntax,
    reading `FROM focus_costs`, the table to replace with your own, for the window the report's data
    read resolves today. Amounts are summed per billing currency, and a virtual tag is read from the
    export's `x_VirtualTags` column. A report using a setting the export cannot express, such as a
    segment, gets no SQL and names each such setting in `unsupported`.

    Needs a token with `viewCosts` on the workspace for every report, and `viewCostReports` too for a
    report that charts a business metric.

    Args:
        cost_report_id (str):
        workspace_id (str):
        dialect (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSqlResponse]
    """

    kwargs = _get_kwargs(
        cost_report_id=cost_report_id,
        workspace_id=workspace_id,
        dialect=dialect,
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
    dialect: str,
) -> ApiError | CostReportSqlResponse | None:
    """Get cost report SQL

     Returns the SQL behind a report over the bucket export's FOCUS columns in one warehouse's syntax,
    reading `FROM focus_costs`, the table to replace with your own, for the window the report's data
    read resolves today. Amounts are summed per billing currency, and a virtual tag is read from the
    export's `x_VirtualTags` column. A report using a setting the export cannot express, such as a
    segment, gets no SQL and names each such setting in `unsupported`.

    Needs a token with `viewCosts` on the workspace for every report, and `viewCostReports` too for a
    report that charts a business metric.

    Args:
        cost_report_id (str):
        workspace_id (str):
        dialect (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSqlResponse
    """

    return sync_detailed(
        cost_report_id=cost_report_id,
        client=client,
        workspace_id=workspace_id,
        dialect=dialect,
    ).parsed


async def asyncio_detailed(
    cost_report_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    dialect: str,
) -> Response[ApiError | CostReportSqlResponse]:
    """Get cost report SQL

     Returns the SQL behind a report over the bucket export's FOCUS columns in one warehouse's syntax,
    reading `FROM focus_costs`, the table to replace with your own, for the window the report's data
    read resolves today. Amounts are summed per billing currency, and a virtual tag is read from the
    export's `x_VirtualTags` column. A report using a setting the export cannot express, such as a
    segment, gets no SQL and names each such setting in `unsupported`.

    Needs a token with `viewCosts` on the workspace for every report, and `viewCostReports` too for a
    report that charts a business metric.

    Args:
        cost_report_id (str):
        workspace_id (str):
        dialect (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSqlResponse]
    """

    kwargs = _get_kwargs(
        cost_report_id=cost_report_id,
        workspace_id=workspace_id,
        dialect=dialect,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    cost_report_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    dialect: str,
) -> ApiError | CostReportSqlResponse | None:
    """Get cost report SQL

     Returns the SQL behind a report over the bucket export's FOCUS columns in one warehouse's syntax,
    reading `FROM focus_costs`, the table to replace with your own, for the window the report's data
    read resolves today. Amounts are summed per billing currency, and a virtual tag is read from the
    export's `x_VirtualTags` column. A report using a setting the export cannot express, such as a
    segment, gets no SQL and names each such setting in `unsupported`.

    Needs a token with `viewCosts` on the workspace for every report, and `viewCostReports` too for a
    report that charts a business metric.

    Args:
        cost_report_id (str):
        workspace_id (str):
        dialect (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSqlResponse
    """

    return (
        await asyncio_detailed(
            cost_report_id=cost_report_id,
            client=client,
            workspace_id=workspace_id,
            dialect=dialect,
        )
    ).parsed
