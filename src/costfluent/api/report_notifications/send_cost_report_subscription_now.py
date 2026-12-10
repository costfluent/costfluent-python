from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cost_report_subscription_response import CostReportSubscriptionResponse
from ...types import UNSET, Response


def _get_kwargs(
    subscription_id: str,
    *,
    workspace_id: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/cost-report-subscriptions/{subscription_id}/send".format(
            subscription_id=quote(str(subscription_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CostReportSubscriptionResponse | None:
    if response.status_code == 202:
        response_202 = CostReportSubscriptionResponse.from_dict(response.json())

        return response_202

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

    if response.status_code == 409:
        response_409 = ApiError.from_dict(response.json())

        return response_409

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
) -> Response[ApiError | CostReportSubscriptionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    subscription_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
) -> Response[ApiError | CostReportSubscriptionResponse]:
    """Send report notification now

     Asks for one delivery outside the schedule, sent within five minutes as a run of its own to every
    channel the notification names. The schedule and the last scheduled send stay as they are, and a
    paused or on-request notification can be sent too. 409 while an earlier send now is still waiting,
    or when the notification names no channel. Sends now and resends share a budget of 10 an hour per
    organization; the next is 429.

    Needs a token with `manageCostReportSubscriptions` on the workspace.

    Args:
        subscription_id (str):
        workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSubscriptionResponse]
    """

    kwargs = _get_kwargs(
        subscription_id=subscription_id,
        workspace_id=workspace_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    subscription_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
) -> ApiError | CostReportSubscriptionResponse | None:
    """Send report notification now

     Asks for one delivery outside the schedule, sent within five minutes as a run of its own to every
    channel the notification names. The schedule and the last scheduled send stay as they are, and a
    paused or on-request notification can be sent too. 409 while an earlier send now is still waiting,
    or when the notification names no channel. Sends now and resends share a budget of 10 an hour per
    organization; the next is 429.

    Needs a token with `manageCostReportSubscriptions` on the workspace.

    Args:
        subscription_id (str):
        workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSubscriptionResponse
    """

    return sync_detailed(
        subscription_id=subscription_id,
        client=client,
        workspace_id=workspace_id,
    ).parsed


async def asyncio_detailed(
    subscription_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
) -> Response[ApiError | CostReportSubscriptionResponse]:
    """Send report notification now

     Asks for one delivery outside the schedule, sent within five minutes as a run of its own to every
    channel the notification names. The schedule and the last scheduled send stay as they are, and a
    paused or on-request notification can be sent too. 409 while an earlier send now is still waiting,
    or when the notification names no channel. Sends now and resends share a budget of 10 an hour per
    organization; the next is 429.

    Needs a token with `manageCostReportSubscriptions` on the workspace.

    Args:
        subscription_id (str):
        workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSubscriptionResponse]
    """

    kwargs = _get_kwargs(
        subscription_id=subscription_id,
        workspace_id=workspace_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    subscription_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
) -> ApiError | CostReportSubscriptionResponse | None:
    """Send report notification now

     Asks for one delivery outside the schedule, sent within five minutes as a run of its own to every
    channel the notification names. The schedule and the last scheduled send stay as they are, and a
    paused or on-request notification can be sent too. 409 while an earlier send now is still waiting,
    or when the notification names no channel. Sends now and resends share a budget of 10 an hour per
    organization; the next is 429.

    Needs a token with `manageCostReportSubscriptions` on the workspace.

    Args:
        subscription_id (str):
        workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSubscriptionResponse
    """

    return (
        await asyncio_detailed(
            subscription_id=subscription_id,
            client=client,
            workspace_id=workspace_id,
        )
    ).parsed
