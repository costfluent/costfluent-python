from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.preview_virtual_tag_request import PreviewVirtualTagRequest
from ...models.virtual_tag_preview_response import VirtualTagPreviewResponse
from ...types import Response


def _get_kwargs(
    *,
    body: PreviewVirtualTagRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/virtual-tags/preview",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | VirtualTagPreviewResponse | None:
    if response.status_code == 200:
        response_200 = VirtualTagPreviewResponse.from_dict(response.json())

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
) -> Response[ApiError | VirtualTagPreviewResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PreviewVirtualTagRequest,
) -> Response[ApiError | VirtualTagPreviewResponse]:
    """Preview virtual tag

     Groups the workspace's cost by an unsaved virtual tag over a window, by default the 30 days ending
    on the workspace's today, and returns the cost per value the tag would assign, largest first. Cost
    no tag key or rule matched is under the empty value. The definition is validated as a create would
    validate it, and nothing is saved. It reads cost by filters the caller writes, so it needs
    `viewCosts` beside `manageTags`.

    Needs a token with `viewCosts` and `manageTags` on the workspace.

    Args:
        body (PreviewVirtualTagRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | VirtualTagPreviewResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PreviewVirtualTagRequest,
) -> ApiError | VirtualTagPreviewResponse | None:
    """Preview virtual tag

     Groups the workspace's cost by an unsaved virtual tag over a window, by default the 30 days ending
    on the workspace's today, and returns the cost per value the tag would assign, largest first. Cost
    no tag key or rule matched is under the empty value. The definition is validated as a create would
    validate it, and nothing is saved. It reads cost by filters the caller writes, so it needs
    `viewCosts` beside `manageTags`.

    Needs a token with `viewCosts` and `manageTags` on the workspace.

    Args:
        body (PreviewVirtualTagRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | VirtualTagPreviewResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PreviewVirtualTagRequest,
) -> Response[ApiError | VirtualTagPreviewResponse]:
    """Preview virtual tag

     Groups the workspace's cost by an unsaved virtual tag over a window, by default the 30 days ending
    on the workspace's today, and returns the cost per value the tag would assign, largest first. Cost
    no tag key or rule matched is under the empty value. The definition is validated as a create would
    validate it, and nothing is saved. It reads cost by filters the caller writes, so it needs
    `viewCosts` beside `manageTags`.

    Needs a token with `viewCosts` and `manageTags` on the workspace.

    Args:
        body (PreviewVirtualTagRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | VirtualTagPreviewResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PreviewVirtualTagRequest,
) -> ApiError | VirtualTagPreviewResponse | None:
    """Preview virtual tag

     Groups the workspace's cost by an unsaved virtual tag over a window, by default the 30 days ending
    on the workspace's today, and returns the cost per value the tag would assign, largest first. Cost
    no tag key or rule matched is under the empty value. The definition is validated as a create would
    validate it, and nothing is saved. It reads cost by filters the caller writes, so it needs
    `viewCosts` beside `manageTags`.

    Needs a token with `viewCosts` and `manageTags` on the workspace.

    Args:
        body (PreviewVirtualTagRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | VirtualTagPreviewResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
