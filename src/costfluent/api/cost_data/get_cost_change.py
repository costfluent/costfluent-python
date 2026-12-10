from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cost_change_response import CostChangeResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    workspace_id: str,
    month: str,
    dimension: str | Unset = "service",
    top_n: int | Unset = 10,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    params["month"] = month

    params["dimension"] = dimension

    params["topN"] = top_n

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/costs/change",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CostChangeResponse | None:
    if response.status_code == 200:
        response_200 = CostChangeResponse.from_dict(response.json())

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
) -> Response[ApiError | CostChangeResponse]:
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
    month: str,
    dimension: str | Unset = "service",
    top_n: int | Unset = 10,
) -> Response[ApiError | CostChangeResponse]:
    """Get cost change

     Explains one calendar month's cost against the same-length period before it, decomposed by service,
    resource, account or owner: each billing currency's totals, the ranked components with their kind
    (added, removed, increased, decreased) and the residual of the rest, which add up to the total
    change. Amounts are in their billing currency, on actual cost. A month whose last days are still
    arriving, the running month always, is compared only through its last settled day, normally two days
    ago, against as many days before it; currentEndExclusive says where. Part of change investigation: a
    plan without it is refused with 422 plan_upgrade_required.

    Needs a token with `viewCosts` on the workspace.

    Args:
        workspace_id (str):
        month (str):
        dimension (str | Unset):  Default: 'service'.
        top_n (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostChangeResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        month=month,
        dimension=dimension,
        top_n=top_n,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    month: str,
    dimension: str | Unset = "service",
    top_n: int | Unset = 10,
) -> ApiError | CostChangeResponse | None:
    """Get cost change

     Explains one calendar month's cost against the same-length period before it, decomposed by service,
    resource, account or owner: each billing currency's totals, the ranked components with their kind
    (added, removed, increased, decreased) and the residual of the rest, which add up to the total
    change. Amounts are in their billing currency, on actual cost. A month whose last days are still
    arriving, the running month always, is compared only through its last settled day, normally two days
    ago, against as many days before it; currentEndExclusive says where. Part of change investigation: a
    plan without it is refused with 422 plan_upgrade_required.

    Needs a token with `viewCosts` on the workspace.

    Args:
        workspace_id (str):
        month (str):
        dimension (str | Unset):  Default: 'service'.
        top_n (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostChangeResponse
    """

    return sync_detailed(
        client=client,
        workspace_id=workspace_id,
        month=month,
        dimension=dimension,
        top_n=top_n,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    month: str,
    dimension: str | Unset = "service",
    top_n: int | Unset = 10,
) -> Response[ApiError | CostChangeResponse]:
    """Get cost change

     Explains one calendar month's cost against the same-length period before it, decomposed by service,
    resource, account or owner: each billing currency's totals, the ranked components with their kind
    (added, removed, increased, decreased) and the residual of the rest, which add up to the total
    change. Amounts are in their billing currency, on actual cost. A month whose last days are still
    arriving, the running month always, is compared only through its last settled day, normally two days
    ago, against as many days before it; currentEndExclusive says where. Part of change investigation: a
    plan without it is refused with 422 plan_upgrade_required.

    Needs a token with `viewCosts` on the workspace.

    Args:
        workspace_id (str):
        month (str):
        dimension (str | Unset):  Default: 'service'.
        top_n (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostChangeResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        month=month,
        dimension=dimension,
        top_n=top_n,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    month: str,
    dimension: str | Unset = "service",
    top_n: int | Unset = 10,
) -> ApiError | CostChangeResponse | None:
    """Get cost change

     Explains one calendar month's cost against the same-length period before it, decomposed by service,
    resource, account or owner: each billing currency's totals, the ranked components with their kind
    (added, removed, increased, decreased) and the residual of the rest, which add up to the total
    change. Amounts are in their billing currency, on actual cost. A month whose last days are still
    arriving, the running month always, is compared only through its last settled day, normally two days
    ago, against as many days before it; currentEndExclusive says where. Part of change investigation: a
    plan without it is refused with 422 plan_upgrade_required.

    Needs a token with `viewCosts` on the workspace.

    Args:
        workspace_id (str):
        month (str):
        dimension (str | Unset):  Default: 'service'.
        top_n (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostChangeResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            workspace_id=workspace_id,
            month=month,
            dimension=dimension,
            top_n=top_n,
        )
    ).parsed
