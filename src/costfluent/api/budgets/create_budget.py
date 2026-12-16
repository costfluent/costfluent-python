from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.budget_response import BudgetResponse
from ...models.create_budget_request import CreateBudgetRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateBudgetRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/budgets",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | BudgetResponse | None:
    if response.status_code == 201:
        response_201 = BudgetResponse.from_dict(response.json())

        return response_201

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

    if response.status_code == 409:
        response_409 = ApiError.from_dict(response.json())

        return response_409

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
) -> Response[ApiError | BudgetResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateBudgetRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | BudgetResponse]:
    """Create budget

     Creates a budget over a workspace, a segment or a saved cost report: a start date, a cadence of N
    days, weeks, months or years, and one amount for every period or an amount per period, with optional
    alert thresholds on the spend so far or on the forecast for the period's end, and notification
    channels. A usage budget (measure usage) counts one usage unit on a saved cost report's rows instead
    of money, and takes no forecast threshold; a report holds at most one cost and one usage budget. A
    cost budget can split by one cost dimension into up to 50 lines, each one value of it with its own
    amounts, owning team and channels; everything else is each period's amount minus its lines. With
    carryOn false the budget ends after its last stored period. A workspace or segment cost budget
    counts the costAmount chosen, effective when left out.

    Needs a token with `createBudget` on the workspace.

    Args:
        idempotency_key (str | Unset):
        body (CreateBudgetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BudgetResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateBudgetRequest,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | BudgetResponse | None:
    """Create budget

     Creates a budget over a workspace, a segment or a saved cost report: a start date, a cadence of N
    days, weeks, months or years, and one amount for every period or an amount per period, with optional
    alert thresholds on the spend so far or on the forecast for the period's end, and notification
    channels. A usage budget (measure usage) counts one usage unit on a saved cost report's rows instead
    of money, and takes no forecast threshold; a report holds at most one cost and one usage budget. A
    cost budget can split by one cost dimension into up to 50 lines, each one value of it with its own
    amounts, owning team and channels; everything else is each period's amount minus its lines. With
    carryOn false the budget ends after its last stored period. A workspace or segment cost budget
    counts the costAmount chosen, effective when left out.

    Needs a token with `createBudget` on the workspace.

    Args:
        idempotency_key (str | Unset):
        body (CreateBudgetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BudgetResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateBudgetRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | BudgetResponse]:
    """Create budget

     Creates a budget over a workspace, a segment or a saved cost report: a start date, a cadence of N
    days, weeks, months or years, and one amount for every period or an amount per period, with optional
    alert thresholds on the spend so far or on the forecast for the period's end, and notification
    channels. A usage budget (measure usage) counts one usage unit on a saved cost report's rows instead
    of money, and takes no forecast threshold; a report holds at most one cost and one usage budget. A
    cost budget can split by one cost dimension into up to 50 lines, each one value of it with its own
    amounts, owning team and channels; everything else is each period's amount minus its lines. With
    carryOn false the budget ends after its last stored period. A workspace or segment cost budget
    counts the costAmount chosen, effective when left out.

    Needs a token with `createBudget` on the workspace.

    Args:
        idempotency_key (str | Unset):
        body (CreateBudgetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BudgetResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateBudgetRequest,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | BudgetResponse | None:
    """Create budget

     Creates a budget over a workspace, a segment or a saved cost report: a start date, a cadence of N
    days, weeks, months or years, and one amount for every period or an amount per period, with optional
    alert thresholds on the spend so far or on the forecast for the period's end, and notification
    channels. A usage budget (measure usage) counts one usage unit on a saved cost report's rows instead
    of money, and takes no forecast threshold; a report holds at most one cost and one usage budget. A
    cost budget can split by one cost dimension into up to 50 lines, each one value of it with its own
    amounts, owning team and channels; everything else is each period's amount minus its lines. With
    carryOn false the budget ends after its last stored period. A workspace or segment cost budget
    counts the costAmount chosen, effective when left out.

    Needs a token with `createBudget` on the workspace.

    Args:
        idempotency_key (str | Unset):
        body (CreateBudgetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BudgetResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
