from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cost_report_subscription_preview_response import (
    CostReportSubscriptionPreviewResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    subscription_id: str,
    run_id: str,
    *,
    workspace_id: str,
    app_key: None | str | Unset = UNSET,
    language: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    json_app_key: None | str | Unset
    if isinstance(app_key, Unset):
        json_app_key = UNSET
    else:
        json_app_key = app_key
    params["appKey"] = json_app_key

    json_language: None | str | Unset
    if isinstance(language, Unset):
        json_language = UNSET
    else:
        json_language = language
    params["language"] = json_language

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/cost-report-subscriptions/{subscription_id}/runs/{run_id}".format(
            subscription_id=quote(str(subscription_id), safe=""),
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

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
    subscription_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    app_key: None | str | Unset = UNSET,
    language: None | str | Unset = UNSET,
) -> Response[ApiError | CostReportSubscriptionPreviewResponse]:
    """Get report notification run

     What one run of the last 30 days sent, as the rows the channel kind `appKey` shows, with the figures
    the run carried, never today's. `figures` holds what a summary row states. When the run sent the
    report's link alone, `linkOnly` is true and `rows` is empty. A run no longer kept is not found.

    Needs a token with `viewCostReportSubscriptions` and `viewCosts` on the workspace.

    Args:
        subscription_id (str):
        run_id (str):
        workspace_id (str):
        app_key (None | str | Unset):
        language (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSubscriptionPreviewResponse]
    """

    kwargs = _get_kwargs(
        subscription_id=subscription_id,
        run_id=run_id,
        workspace_id=workspace_id,
        app_key=app_key,
        language=language,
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
    workspace_id: str,
    app_key: None | str | Unset = UNSET,
    language: None | str | Unset = UNSET,
) -> ApiError | CostReportSubscriptionPreviewResponse | None:
    """Get report notification run

     What one run of the last 30 days sent, as the rows the channel kind `appKey` shows, with the figures
    the run carried, never today's. `figures` holds what a summary row states. When the run sent the
    report's link alone, `linkOnly` is true and `rows` is empty. A run no longer kept is not found.

    Needs a token with `viewCostReportSubscriptions` and `viewCosts` on the workspace.

    Args:
        subscription_id (str):
        run_id (str):
        workspace_id (str):
        app_key (None | str | Unset):
        language (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSubscriptionPreviewResponse
    """

    return sync_detailed(
        subscription_id=subscription_id,
        run_id=run_id,
        client=client,
        workspace_id=workspace_id,
        app_key=app_key,
        language=language,
    ).parsed


async def asyncio_detailed(
    subscription_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    app_key: None | str | Unset = UNSET,
    language: None | str | Unset = UNSET,
) -> Response[ApiError | CostReportSubscriptionPreviewResponse]:
    """Get report notification run

     What one run of the last 30 days sent, as the rows the channel kind `appKey` shows, with the figures
    the run carried, never today's. `figures` holds what a summary row states. When the run sent the
    report's link alone, `linkOnly` is true and `rows` is empty. A run no longer kept is not found.

    Needs a token with `viewCostReportSubscriptions` and `viewCosts` on the workspace.

    Args:
        subscription_id (str):
        run_id (str):
        workspace_id (str):
        app_key (None | str | Unset):
        language (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostReportSubscriptionPreviewResponse]
    """

    kwargs = _get_kwargs(
        subscription_id=subscription_id,
        run_id=run_id,
        workspace_id=workspace_id,
        app_key=app_key,
        language=language,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    subscription_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    app_key: None | str | Unset = UNSET,
    language: None | str | Unset = UNSET,
) -> ApiError | CostReportSubscriptionPreviewResponse | None:
    """Get report notification run

     What one run of the last 30 days sent, as the rows the channel kind `appKey` shows, with the figures
    the run carried, never today's. `figures` holds what a summary row states. When the run sent the
    report's link alone, `linkOnly` is true and `rows` is empty. A run no longer kept is not found.

    Needs a token with `viewCostReportSubscriptions` and `viewCosts` on the workspace.

    Args:
        subscription_id (str):
        run_id (str):
        workspace_id (str):
        app_key (None | str | Unset):
        language (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostReportSubscriptionPreviewResponse
    """

    return (
        await asyncio_detailed(
            subscription_id=subscription_id,
            run_id=run_id,
            client=client,
            workspace_id=workspace_id,
            app_key=app_key,
            language=language,
        )
    ).parsed
