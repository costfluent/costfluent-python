import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.budget_grid_response import BudgetGridResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    budget_id: str,
    *,
    start_date: datetime.date | None | Unset = UNSET,
    periods: int | Unset = 12,
    version_id: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_start_date: None | str | Unset
    if isinstance(start_date, Unset):
        json_start_date = UNSET
    elif isinstance(start_date, datetime.date):
        json_start_date = start_date.isoformat()
    else:
        json_start_date = start_date
    params["startDate"] = json_start_date

    params["periods"] = periods

    json_version_id: None | str | Unset
    if isinstance(version_id, Unset):
        json_version_id = UNSET
    else:
        json_version_id = version_id
    params["versionId"] = json_version_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/budgets/{budget_id}/grid".format(
            budget_id=quote(str(budget_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | BudgetGridResponse | None:
    if response.status_code == 200:
        response_200 = BudgetGridResponse.from_dict(response.json())

        return response_200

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
) -> Response[ApiError | BudgetGridResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    budget_id: str,
    *,
    client: AuthenticatedClient,
    start_date: datetime.date | None | Unset = UNSET,
    periods: int | Unset = 12,
    version_id: None | str | Unset = UNSET,
) -> Response[ApiError | BudgetGridResponse]:
    """Get budget grid

     Returns a cost budget's budget, actual spend through today, forecast and delta for its total, each
    line and everything else, for up to 12 periods, in the live amounts or a saved version's. The
    forecast is the total's alone, for the current period and later ones ending within six months. A
    usage budget has no grid.

    Needs a token with `viewBudgets` on the workspace.

    Args:
        budget_id (str):
        start_date (datetime.date | None | Unset):
        periods (int | Unset):  Default: 12.
        version_id (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BudgetGridResponse]
    """

    kwargs = _get_kwargs(
        budget_id=budget_id,
        start_date=start_date,
        periods=periods,
        version_id=version_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    budget_id: str,
    *,
    client: AuthenticatedClient,
    start_date: datetime.date | None | Unset = UNSET,
    periods: int | Unset = 12,
    version_id: None | str | Unset = UNSET,
) -> ApiError | BudgetGridResponse | None:
    """Get budget grid

     Returns a cost budget's budget, actual spend through today, forecast and delta for its total, each
    line and everything else, for up to 12 periods, in the live amounts or a saved version's. The
    forecast is the total's alone, for the current period and later ones ending within six months. A
    usage budget has no grid.

    Needs a token with `viewBudgets` on the workspace.

    Args:
        budget_id (str):
        start_date (datetime.date | None | Unset):
        periods (int | Unset):  Default: 12.
        version_id (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BudgetGridResponse
    """

    return sync_detailed(
        budget_id=budget_id,
        client=client,
        start_date=start_date,
        periods=periods,
        version_id=version_id,
    ).parsed


async def asyncio_detailed(
    budget_id: str,
    *,
    client: AuthenticatedClient,
    start_date: datetime.date | None | Unset = UNSET,
    periods: int | Unset = 12,
    version_id: None | str | Unset = UNSET,
) -> Response[ApiError | BudgetGridResponse]:
    """Get budget grid

     Returns a cost budget's budget, actual spend through today, forecast and delta for its total, each
    line and everything else, for up to 12 periods, in the live amounts or a saved version's. The
    forecast is the total's alone, for the current period and later ones ending within six months. A
    usage budget has no grid.

    Needs a token with `viewBudgets` on the workspace.

    Args:
        budget_id (str):
        start_date (datetime.date | None | Unset):
        periods (int | Unset):  Default: 12.
        version_id (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BudgetGridResponse]
    """

    kwargs = _get_kwargs(
        budget_id=budget_id,
        start_date=start_date,
        periods=periods,
        version_id=version_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    budget_id: str,
    *,
    client: AuthenticatedClient,
    start_date: datetime.date | None | Unset = UNSET,
    periods: int | Unset = 12,
    version_id: None | str | Unset = UNSET,
) -> ApiError | BudgetGridResponse | None:
    """Get budget grid

     Returns a cost budget's budget, actual spend through today, forecast and delta for its total, each
    line and everything else, for up to 12 periods, in the live amounts or a saved version's. The
    forecast is the total's alone, for the current period and later ones ending within six months. A
    usage budget has no grid.

    Needs a token with `viewBudgets` on the workspace.

    Args:
        budget_id (str):
        start_date (datetime.date | None | Unset):
        periods (int | Unset):  Default: 12.
        version_id (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BudgetGridResponse
    """

    return (
        await asyncio_detailed(
            budget_id=budget_id,
            client=client,
            start_date=start_date,
            periods=periods,
            version_id=version_id,
        )
    ).parsed
