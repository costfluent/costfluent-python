from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.business_metric_import_response import BusinessMetricImportResponse
from ...models.import_business_metric_values_request import (
    ImportBusinessMetricValuesRequest,
)
from ...types import UNSET, Response


def _get_kwargs(
    metric_id: str,
    *,
    body: ImportBusinessMetricValuesRequest,
    workspace_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/business-metrics/{metric_id}/values".format(
            metric_id=quote(str(metric_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | BusinessMetricImportResponse | None:
    if response.status_code == 200:
        response_200 = BusinessMetricImportResponse.from_dict(response.json())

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
) -> Response[ApiError | BusinessMetricImportResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    metric_id: str,
    *,
    client: AuthenticatedClient,
    body: ImportBusinessMetricValuesRequest,
    workspace_id: str,
) -> Response[ApiError | BusinessMetricImportResponse]:
    """Import business metric values

     Stores dated values, each replacing the amount the metric holds for its day and labels, so a
    repeated request changes nothing. An organization stores a bounded number of values across all its
    metrics: a request that would add past it is refused whole with 422 limit_exceeded, and one that
    only replaces stored values always passes. A metric filled from a connection in the console takes no
    import while its source stands: 409.

    Needs a token with `manageBusinessMetrics` on the workspace.

    Args:
        metric_id (str):
        workspace_id (str):
        body (ImportBusinessMetricValuesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BusinessMetricImportResponse]
    """

    kwargs = _get_kwargs(
        metric_id=metric_id,
        body=body,
        workspace_id=workspace_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    metric_id: str,
    *,
    client: AuthenticatedClient,
    body: ImportBusinessMetricValuesRequest,
    workspace_id: str,
) -> ApiError | BusinessMetricImportResponse | None:
    """Import business metric values

     Stores dated values, each replacing the amount the metric holds for its day and labels, so a
    repeated request changes nothing. An organization stores a bounded number of values across all its
    metrics: a request that would add past it is refused whole with 422 limit_exceeded, and one that
    only replaces stored values always passes. A metric filled from a connection in the console takes no
    import while its source stands: 409.

    Needs a token with `manageBusinessMetrics` on the workspace.

    Args:
        metric_id (str):
        workspace_id (str):
        body (ImportBusinessMetricValuesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BusinessMetricImportResponse
    """

    return sync_detailed(
        metric_id=metric_id,
        client=client,
        body=body,
        workspace_id=workspace_id,
    ).parsed


async def asyncio_detailed(
    metric_id: str,
    *,
    client: AuthenticatedClient,
    body: ImportBusinessMetricValuesRequest,
    workspace_id: str,
) -> Response[ApiError | BusinessMetricImportResponse]:
    """Import business metric values

     Stores dated values, each replacing the amount the metric holds for its day and labels, so a
    repeated request changes nothing. An organization stores a bounded number of values across all its
    metrics: a request that would add past it is refused whole with 422 limit_exceeded, and one that
    only replaces stored values always passes. A metric filled from a connection in the console takes no
    import while its source stands: 409.

    Needs a token with `manageBusinessMetrics` on the workspace.

    Args:
        metric_id (str):
        workspace_id (str):
        body (ImportBusinessMetricValuesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BusinessMetricImportResponse]
    """

    kwargs = _get_kwargs(
        metric_id=metric_id,
        body=body,
        workspace_id=workspace_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    metric_id: str,
    *,
    client: AuthenticatedClient,
    body: ImportBusinessMetricValuesRequest,
    workspace_id: str,
) -> ApiError | BusinessMetricImportResponse | None:
    """Import business metric values

     Stores dated values, each replacing the amount the metric holds for its day and labels, so a
    repeated request changes nothing. An organization stores a bounded number of values across all its
    metrics: a request that would add past it is refused whole with 422 limit_exceeded, and one that
    only replaces stored values always passes. A metric filled from a connection in the console takes no
    import while its source stands: 409.

    Needs a token with `manageBusinessMetrics` on the workspace.

    Args:
        metric_id (str):
        workspace_id (str):
        body (ImportBusinessMetricValuesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BusinessMetricImportResponse
    """

    return (
        await asyncio_detailed(
            metric_id=metric_id,
            client=client,
            body=body,
            workspace_id=workspace_id,
        )
    ).parsed
