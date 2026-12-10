from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cost_report_subscription_run_resent_response import (
    CostReportSubscriptionRunResentResponse,
)
from ...models.resend_cost_report_subscription_run_request import (
    ResendCostReportSubscriptionRunRequest,
)
from ...types import UNSET, Response


def _get_kwargs(
    subscription_id: str,
    run_id: str,
    *,
    body: ResendCostReportSubscriptionRunRequest,
    workspace_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/cost-report-subscriptions/{subscription_id}/runs/{run_id}/resend".format(
            subscription_id=quote(str(subscription_id), safe=""),
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CostReportSubscriptionRunResentResponse | None:
    if response.status_code == 200:
        response_200 = CostReportSubscriptionRunResentResponse.from_dict(
            response.json()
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

    if response.status_code == 408:
        response_408 = ApiError.from_dict(response.json())

        return response_408

    if response.status_code == 409:
        response_409 = ApiError.from_dict(response.json())

        return response_409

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
) -> Response[ApiError | CostReportSubscriptionRunResentResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    subscription_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient,
    body: ResendCostReportSubscriptionRunRequest,
    workspace_id: str,
) -> Response[ApiError | CostReportSubscriptionRunResentResponse]:
    """Resend report notification run

     Sends a run again. Without appIds, every failed delivery of the run is sent again under the key its
    receiver deduplicates by. With appIds, only those channels: each one's failed delivery, and the
    run's own figures to a channel the run never reached. 409 when nothing in the run failed or is
    missing from the channels named. Resends and sends now share a budget of 10 an hour per
    organization; the next is 429.

    Needs a token with `manageCostReportSubscriptions` on the workspace.

    Args:
        subscription_id (str):
        run_id (str):
        workspace_id (str):
        body (ResendCostReportSubscriptionRunRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSubscriptionRunResentResponse]
    """

    kwargs = _get_kwargs(
        subscription_id=subscription_id,
        run_id=run_id,
        body=body,
        workspace_id=workspace_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    subscription_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient,
    body: ResendCostReportSubscriptionRunRequest,
    workspace_id: str,
) -> ApiError | CostReportSubscriptionRunResentResponse | None:
    """Resend report notification run

     Sends a run again. Without appIds, every failed delivery of the run is sent again under the key its
    receiver deduplicates by. With appIds, only those channels: each one's failed delivery, and the
    run's own figures to a channel the run never reached. 409 when nothing in the run failed or is
    missing from the channels named. Resends and sends now share a budget of 10 an hour per
    organization; the next is 429.

    Needs a token with `manageCostReportSubscriptions` on the workspace.

    Args:
        subscription_id (str):
        run_id (str):
        workspace_id (str):
        body (ResendCostReportSubscriptionRunRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSubscriptionRunResentResponse
    """

    return sync_detailed(
        subscription_id=subscription_id,
        run_id=run_id,
        client=client,
        body=body,
        workspace_id=workspace_id,
    ).parsed


async def asyncio_detailed(
    subscription_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient,
    body: ResendCostReportSubscriptionRunRequest,
    workspace_id: str,
) -> Response[ApiError | CostReportSubscriptionRunResentResponse]:
    """Resend report notification run

     Sends a run again. Without appIds, every failed delivery of the run is sent again under the key its
    receiver deduplicates by. With appIds, only those channels: each one's failed delivery, and the
    run's own figures to a channel the run never reached. 409 when nothing in the run failed or is
    missing from the channels named. Resends and sends now share a budget of 10 an hour per
    organization; the next is 429.

    Needs a token with `manageCostReportSubscriptions` on the workspace.

    Args:
        subscription_id (str):
        run_id (str):
        workspace_id (str):
        body (ResendCostReportSubscriptionRunRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSubscriptionRunResentResponse]
    """

    kwargs = _get_kwargs(
        subscription_id=subscription_id,
        run_id=run_id,
        body=body,
        workspace_id=workspace_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    subscription_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient,
    body: ResendCostReportSubscriptionRunRequest,
    workspace_id: str,
) -> ApiError | CostReportSubscriptionRunResentResponse | None:
    """Resend report notification run

     Sends a run again. Without appIds, every failed delivery of the run is sent again under the key its
    receiver deduplicates by. With appIds, only those channels: each one's failed delivery, and the
    run's own figures to a channel the run never reached. 409 when nothing in the run failed or is
    missing from the channels named. Resends and sends now share a budget of 10 an hour per
    organization; the next is 429.

    Needs a token with `manageCostReportSubscriptions` on the workspace.

    Args:
        subscription_id (str):
        run_id (str):
        workspace_id (str):
        body (ResendCostReportSubscriptionRunRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSubscriptionRunResentResponse
    """

    return (
        await asyncio_detailed(
            subscription_id=subscription_id,
            run_id=run_id,
            client=client,
            body=body,
            workspace_id=workspace_id,
        )
    ).parsed
