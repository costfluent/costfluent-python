import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cost_dimension_values_response import CostDimensionValuesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    workspace_id: str,
    dimension: str,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    include_credits: bool | Unset = False,
    include_refunds: bool | Unset = False,
    include_tax: bool | Unset = True,
    amortize: bool | Unset = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    params["dimension"] = dimension

    json_start_date: None | str | Unset
    if isinstance(start_date, Unset):
        json_start_date = UNSET
    elif isinstance(start_date, datetime.date):
        json_start_date = start_date.isoformat()
    else:
        json_start_date = start_date
    params["startDate"] = json_start_date

    json_end_date: None | str | Unset
    if isinstance(end_date, Unset):
        json_end_date = UNSET
    elif isinstance(end_date, datetime.date):
        json_end_date = end_date.isoformat()
    else:
        json_end_date = end_date
    params["endDate"] = json_end_date

    json_filter_: None | str | Unset
    if isinstance(filter_, Unset):
        json_filter_ = UNSET
    else:
        json_filter_ = filter_
    params["filter"] = json_filter_

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    params["includeCredits"] = include_credits

    params["includeRefunds"] = include_refunds

    params["includeTax"] = include_tax

    params["amortize"] = amortize

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/costs/dimensions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CostDimensionValuesResponse | None:
    if response.status_code == 200:
        response_200 = CostDimensionValuesResponse.from_dict(response.json())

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
) -> Response[ApiError | CostDimensionValuesResponse]:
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
    dimension: str,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    include_credits: bool | Unset = False,
    include_refunds: bool | Unset = False,
    include_tax: bool | Unset = True,
    amortize: bool | Unset = True,
) -> Response[ApiError | CostDimensionValuesResponse]:
    """List cost dimension values

     Lists the values of one dimension, such as the services or a tag key's values, ranked by what each
    cost over the window and filter, largest first, each with its cost in the workspace's currency and,
    for an account, its name. At most 50 values are listed; `hasMore` says more match, which a search
    reaches. Without dates the window is the workspace's last 30 days. With conversion off over several
    currencies, no cost is added, so the values come by name with no cost and no currency.

    Needs a token with `viewCosts` on the workspace.

    Args:
        workspace_id (str):
        dimension (str):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        filter_ (None | str | Unset):
        search (None | str | Unset):
        include_credits (bool | Unset):  Default: False.
        include_refunds (bool | Unset):  Default: False.
        include_tax (bool | Unset):  Default: True.
        amortize (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostDimensionValuesResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        dimension=dimension,
        start_date=start_date,
        end_date=end_date,
        filter_=filter_,
        search=search,
        include_credits=include_credits,
        include_refunds=include_refunds,
        include_tax=include_tax,
        amortize=amortize,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    dimension: str,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    include_credits: bool | Unset = False,
    include_refunds: bool | Unset = False,
    include_tax: bool | Unset = True,
    amortize: bool | Unset = True,
) -> ApiError | CostDimensionValuesResponse | None:
    """List cost dimension values

     Lists the values of one dimension, such as the services or a tag key's values, ranked by what each
    cost over the window and filter, largest first, each with its cost in the workspace's currency and,
    for an account, its name. At most 50 values are listed; `hasMore` says more match, which a search
    reaches. Without dates the window is the workspace's last 30 days. With conversion off over several
    currencies, no cost is added, so the values come by name with no cost and no currency.

    Needs a token with `viewCosts` on the workspace.

    Args:
        workspace_id (str):
        dimension (str):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        filter_ (None | str | Unset):
        search (None | str | Unset):
        include_credits (bool | Unset):  Default: False.
        include_refunds (bool | Unset):  Default: False.
        include_tax (bool | Unset):  Default: True.
        amortize (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostDimensionValuesResponse
    """

    return sync_detailed(
        client=client,
        workspace_id=workspace_id,
        dimension=dimension,
        start_date=start_date,
        end_date=end_date,
        filter_=filter_,
        search=search,
        include_credits=include_credits,
        include_refunds=include_refunds,
        include_tax=include_tax,
        amortize=amortize,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    dimension: str,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    include_credits: bool | Unset = False,
    include_refunds: bool | Unset = False,
    include_tax: bool | Unset = True,
    amortize: bool | Unset = True,
) -> Response[ApiError | CostDimensionValuesResponse]:
    """List cost dimension values

     Lists the values of one dimension, such as the services or a tag key's values, ranked by what each
    cost over the window and filter, largest first, each with its cost in the workspace's currency and,
    for an account, its name. At most 50 values are listed; `hasMore` says more match, which a search
    reaches. Without dates the window is the workspace's last 30 days. With conversion off over several
    currencies, no cost is added, so the values come by name with no cost and no currency.

    Needs a token with `viewCosts` on the workspace.

    Args:
        workspace_id (str):
        dimension (str):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        filter_ (None | str | Unset):
        search (None | str | Unset):
        include_credits (bool | Unset):  Default: False.
        include_refunds (bool | Unset):  Default: False.
        include_tax (bool | Unset):  Default: True.
        amortize (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostDimensionValuesResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        dimension=dimension,
        start_date=start_date,
        end_date=end_date,
        filter_=filter_,
        search=search,
        include_credits=include_credits,
        include_refunds=include_refunds,
        include_tax=include_tax,
        amortize=amortize,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    dimension: str,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    include_credits: bool | Unset = False,
    include_refunds: bool | Unset = False,
    include_tax: bool | Unset = True,
    amortize: bool | Unset = True,
) -> ApiError | CostDimensionValuesResponse | None:
    """List cost dimension values

     Lists the values of one dimension, such as the services or a tag key's values, ranked by what each
    cost over the window and filter, largest first, each with its cost in the workspace's currency and,
    for an account, its name. At most 50 values are listed; `hasMore` says more match, which a search
    reaches. Without dates the window is the workspace's last 30 days. With conversion off over several
    currencies, no cost is added, so the values come by name with no cost and no currency.

    Needs a token with `viewCosts` on the workspace.

    Args:
        workspace_id (str):
        dimension (str):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        filter_ (None | str | Unset):
        search (None | str | Unset):
        include_credits (bool | Unset):  Default: False.
        include_refunds (bool | Unset):  Default: False.
        include_tax (bool | Unset):  Default: True.
        amortize (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostDimensionValuesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            workspace_id=workspace_id,
            dimension=dimension,
            start_date=start_date,
            end_date=end_date,
            filter_=filter_,
            search=search,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            amortize=amortize,
        )
    ).parsed
