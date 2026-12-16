from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cost_report_data_response import CostReportDataResponse
from ...models.preview_cost_report_request import PreviewCostReportRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PreviewCostReportRequest,
    include_estimates: bool | Unset = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["includeEstimates"] = include_estimates

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/cost-reports/preview",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CostReportDataResponse | None:
    if response.status_code == 200:
        response_200 = CostReportDataResponse.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = ApiError.from_dict(response.json())

        return response_422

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
) -> Response[ApiError | CostReportDataResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PreviewCostReportRequest,
    include_estimates: bool | Unset = False,
) -> Response[ApiError | CostReportDataResponse]:
    """Preview cost report data

     Returns the data a cost report with this definition would read, without saving it: the same answer
    as Get cost report data on the report Create cost report saves from the same fields. A definition
    create refuses is refused the same way. With `includeEstimates=true`, each series group and
    breakdown row also carries `estimatedCost`, its unbilled-day estimates: each source billed by the
    month carries its last billed month's cost per day onto each later day up to yesterday until the
    next bill replaces them, and the summary carries their sum as `totalEstimatedCost`. They are read
    apart: `cost`, `percent`, `totalCost` and every comparison figure stay billed, a slice of estimates
    alone reads `cost` 0, and a slice with nothing estimated reads `estimatedCost` 0. With it, the
    combinations rank by billed and estimated cost together and the forecast counts the estimates as
    cost so far, so both can differ from the read without it. Omitted or false, the read is billed alone
    whatever `settings.includeEstimates` says, and the response carries neither field. With it,
    `estimatedCost` is absent too when no source in the window has a day to estimate, as under `measure`
    `usage` or `count`, and `totalEstimatedCost` when `totalCost` is null or when, with the workspace's
    conversion off, an estimate is in a currency other than `totalCost`'s.

    Needs a token with `viewCosts` on the workspace for every definition, `viewCostReports` too for a
    definition that charts a business metric, and `viewBudgets` too for a definition that charts a
    budget.

    Args:
        include_estimates (bool | Unset):  Default: False.
        body (PreviewCostReportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportDataResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        include_estimates=include_estimates,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PreviewCostReportRequest,
    include_estimates: bool | Unset = False,
) -> ApiError | CostReportDataResponse | None:
    """Preview cost report data

     Returns the data a cost report with this definition would read, without saving it: the same answer
    as Get cost report data on the report Create cost report saves from the same fields. A definition
    create refuses is refused the same way. With `includeEstimates=true`, each series group and
    breakdown row also carries `estimatedCost`, its unbilled-day estimates: each source billed by the
    month carries its last billed month's cost per day onto each later day up to yesterday until the
    next bill replaces them, and the summary carries their sum as `totalEstimatedCost`. They are read
    apart: `cost`, `percent`, `totalCost` and every comparison figure stay billed, a slice of estimates
    alone reads `cost` 0, and a slice with nothing estimated reads `estimatedCost` 0. With it, the
    combinations rank by billed and estimated cost together and the forecast counts the estimates as
    cost so far, so both can differ from the read without it. Omitted or false, the read is billed alone
    whatever `settings.includeEstimates` says, and the response carries neither field. With it,
    `estimatedCost` is absent too when no source in the window has a day to estimate, as under `measure`
    `usage` or `count`, and `totalEstimatedCost` when `totalCost` is null or when, with the workspace's
    conversion off, an estimate is in a currency other than `totalCost`'s.

    Needs a token with `viewCosts` on the workspace for every definition, `viewCostReports` too for a
    definition that charts a business metric, and `viewBudgets` too for a definition that charts a
    budget.

    Args:
        include_estimates (bool | Unset):  Default: False.
        body (PreviewCostReportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportDataResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        include_estimates=include_estimates,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PreviewCostReportRequest,
    include_estimates: bool | Unset = False,
) -> Response[ApiError | CostReportDataResponse]:
    """Preview cost report data

     Returns the data a cost report with this definition would read, without saving it: the same answer
    as Get cost report data on the report Create cost report saves from the same fields. A definition
    create refuses is refused the same way. With `includeEstimates=true`, each series group and
    breakdown row also carries `estimatedCost`, its unbilled-day estimates: each source billed by the
    month carries its last billed month's cost per day onto each later day up to yesterday until the
    next bill replaces them, and the summary carries their sum as `totalEstimatedCost`. They are read
    apart: `cost`, `percent`, `totalCost` and every comparison figure stay billed, a slice of estimates
    alone reads `cost` 0, and a slice with nothing estimated reads `estimatedCost` 0. With it, the
    combinations rank by billed and estimated cost together and the forecast counts the estimates as
    cost so far, so both can differ from the read without it. Omitted or false, the read is billed alone
    whatever `settings.includeEstimates` says, and the response carries neither field. With it,
    `estimatedCost` is absent too when no source in the window has a day to estimate, as under `measure`
    `usage` or `count`, and `totalEstimatedCost` when `totalCost` is null or when, with the workspace's
    conversion off, an estimate is in a currency other than `totalCost`'s.

    Needs a token with `viewCosts` on the workspace for every definition, `viewCostReports` too for a
    definition that charts a business metric, and `viewBudgets` too for a definition that charts a
    budget.

    Args:
        include_estimates (bool | Unset):  Default: False.
        body (PreviewCostReportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportDataResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        include_estimates=include_estimates,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PreviewCostReportRequest,
    include_estimates: bool | Unset = False,
) -> ApiError | CostReportDataResponse | None:
    """Preview cost report data

     Returns the data a cost report with this definition would read, without saving it: the same answer
    as Get cost report data on the report Create cost report saves from the same fields. A definition
    create refuses is refused the same way. With `includeEstimates=true`, each series group and
    breakdown row also carries `estimatedCost`, its unbilled-day estimates: each source billed by the
    month carries its last billed month's cost per day onto each later day up to yesterday until the
    next bill replaces them, and the summary carries their sum as `totalEstimatedCost`. They are read
    apart: `cost`, `percent`, `totalCost` and every comparison figure stay billed, a slice of estimates
    alone reads `cost` 0, and a slice with nothing estimated reads `estimatedCost` 0. With it, the
    combinations rank by billed and estimated cost together and the forecast counts the estimates as
    cost so far, so both can differ from the read without it. Omitted or false, the read is billed alone
    whatever `settings.includeEstimates` says, and the response carries neither field. With it,
    `estimatedCost` is absent too when no source in the window has a day to estimate, as under `measure`
    `usage` or `count`, and `totalEstimatedCost` when `totalCost` is null or when, with the workspace's
    conversion off, an estimate is in a currency other than `totalCost`'s.

    Needs a token with `viewCosts` on the workspace for every definition, `viewCostReports` too for a
    definition that charts a business metric, and `viewBudgets` too for a definition that charts a
    budget.

    Args:
        include_estimates (bool | Unset):  Default: False.
        body (PreviewCostReportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportDataResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            include_estimates=include_estimates,
        )
    ).parsed
