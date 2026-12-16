from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cost_report_subscription_preview_response import (
    CostReportSubscriptionPreviewResponse,
)
from ...models.preview_cost_report_subscription_request import (
    PreviewCostReportSubscriptionRequest,
)
from ...types import UNSET, Response


def _get_kwargs(
    *,
    body: PreviewCostReportSubscriptionRequest,
    workspace_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/cost-report-subscriptions/preview",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CostReportSubscriptionPreviewResponse | None:
    if response.status_code == 200:
        response_200 = CostReportSubscriptionPreviewResponse.from_dict(response.json())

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
) -> Response[ApiError | CostReportSubscriptionPreviewResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PreviewCostReportSubscriptionRequest,
    workspace_id: str,
) -> Response[ApiError | CostReportSubscriptionPreviewResponse]:
    """Preview report notification

     Reads the digest a report notification with these options would send now, its first send, and
    returns it as the rows the channel kind `appKey` shows, in order: each block's title and text, or
    for a notification without blocks the summary, the report's largest groups and the alerts that
    fired. `figures` holds what a summary row states. Slack rows are cut to the 3,000 characters a
    section takes. An email is written in `language`, Slack and Teams in English. When the report does
    not read, `linkOnly` is true, as the delivery would carry the report's link alone. Nothing is saved
    or sent.

    Needs a token with `viewCostReportSubscriptions` on the workspace for every preview, `viewCosts` for
    every preview, `viewCostReports` for every preview, and `viewSavingsItems` too for a savings block,
    over the view its savingsViewId names.

    Args:
        workspace_id (str):
        body (PreviewCostReportSubscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSubscriptionPreviewResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        workspace_id=workspace_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PreviewCostReportSubscriptionRequest,
    workspace_id: str,
) -> ApiError | CostReportSubscriptionPreviewResponse | None:
    """Preview report notification

     Reads the digest a report notification with these options would send now, its first send, and
    returns it as the rows the channel kind `appKey` shows, in order: each block's title and text, or
    for a notification without blocks the summary, the report's largest groups and the alerts that
    fired. `figures` holds what a summary row states. Slack rows are cut to the 3,000 characters a
    section takes. An email is written in `language`, Slack and Teams in English. When the report does
    not read, `linkOnly` is true, as the delivery would carry the report's link alone. Nothing is saved
    or sent.

    Needs a token with `viewCostReportSubscriptions` on the workspace for every preview, `viewCosts` for
    every preview, `viewCostReports` for every preview, and `viewSavingsItems` too for a savings block,
    over the view its savingsViewId names.

    Args:
        workspace_id (str):
        body (PreviewCostReportSubscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSubscriptionPreviewResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        workspace_id=workspace_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PreviewCostReportSubscriptionRequest,
    workspace_id: str,
) -> Response[ApiError | CostReportSubscriptionPreviewResponse]:
    """Preview report notification

     Reads the digest a report notification with these options would send now, its first send, and
    returns it as the rows the channel kind `appKey` shows, in order: each block's title and text, or
    for a notification without blocks the summary, the report's largest groups and the alerts that
    fired. `figures` holds what a summary row states. Slack rows are cut to the 3,000 characters a
    section takes. An email is written in `language`, Slack and Teams in English. When the report does
    not read, `linkOnly` is true, as the delivery would carry the report's link alone. Nothing is saved
    or sent.

    Needs a token with `viewCostReportSubscriptions` on the workspace for every preview, `viewCosts` for
    every preview, `viewCostReports` for every preview, and `viewSavingsItems` too for a savings block,
    over the view its savingsViewId names.

    Args:
        workspace_id (str):
        body (PreviewCostReportSubscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSubscriptionPreviewResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        workspace_id=workspace_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PreviewCostReportSubscriptionRequest,
    workspace_id: str,
) -> ApiError | CostReportSubscriptionPreviewResponse | None:
    """Preview report notification

     Reads the digest a report notification with these options would send now, its first send, and
    returns it as the rows the channel kind `appKey` shows, in order: each block's title and text, or
    for a notification without blocks the summary, the report's largest groups and the alerts that
    fired. `figures` holds what a summary row states. Slack rows are cut to the 3,000 characters a
    section takes. An email is written in `language`, Slack and Teams in English. When the report does
    not read, `linkOnly` is true, as the delivery would carry the report's link alone. Nothing is saved
    or sent.

    Needs a token with `viewCostReportSubscriptions` on the workspace for every preview, `viewCosts` for
    every preview, `viewCostReports` for every preview, and `viewSavingsItems` too for a savings block,
    over the view its savingsViewId names.

    Args:
        workspace_id (str):
        body (PreviewCostReportSubscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSubscriptionPreviewResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            workspace_id=workspace_id,
        )
    ).parsed
