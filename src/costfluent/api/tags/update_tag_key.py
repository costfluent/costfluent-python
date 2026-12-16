from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.tag_key_response import TagKeyResponse
from ...models.update_tag_key_request import UpdateTagKeyRequest
from ...types import Response


def _get_kwargs(
    tag_key_id: str,
    *,
    body: UpdateTagKeyRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/tag-keys/{tag_key_id}".format(
            tag_key_id=quote(str(tag_key_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | TagKeyResponse | None:
    if response.status_code == 200:
        response_200 = TagKeyResponse.from_dict(response.json())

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
) -> Response[ApiError | TagKeyResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tag_key_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateTagKeyRequest,
) -> Response[ApiError | TagKeyResponse]:
    """Update tag key

     Changes where a tag key appears in the console's menus and whether it is restricted, and returns it
    as stored. A field left out keeps its value. A key cannot be both hidden and preferred (400). A
    restricted key is grouped by, filtered on and listed only for readers holding manageTagKeys; every
    other reader's cost read through it is refused with 403 tag_key_restricted.

    Needs an organization token with `manageTagKeys`.

    Args:
        tag_key_id (str):
        body (UpdateTagKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | TagKeyResponse]
    """

    kwargs = _get_kwargs(
        tag_key_id=tag_key_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tag_key_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateTagKeyRequest,
) -> ApiError | TagKeyResponse | None:
    """Update tag key

     Changes where a tag key appears in the console's menus and whether it is restricted, and returns it
    as stored. A field left out keeps its value. A key cannot be both hidden and preferred (400). A
    restricted key is grouped by, filtered on and listed only for readers holding manageTagKeys; every
    other reader's cost read through it is refused with 403 tag_key_restricted.

    Needs an organization token with `manageTagKeys`.

    Args:
        tag_key_id (str):
        body (UpdateTagKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | TagKeyResponse
    """

    return sync_detailed(
        tag_key_id=tag_key_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    tag_key_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateTagKeyRequest,
) -> Response[ApiError | TagKeyResponse]:
    """Update tag key

     Changes where a tag key appears in the console's menus and whether it is restricted, and returns it
    as stored. A field left out keeps its value. A key cannot be both hidden and preferred (400). A
    restricted key is grouped by, filtered on and listed only for readers holding manageTagKeys; every
    other reader's cost read through it is refused with 403 tag_key_restricted.

    Needs an organization token with `manageTagKeys`.

    Args:
        tag_key_id (str):
        body (UpdateTagKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | TagKeyResponse]
    """

    kwargs = _get_kwargs(
        tag_key_id=tag_key_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tag_key_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateTagKeyRequest,
) -> ApiError | TagKeyResponse | None:
    """Update tag key

     Changes where a tag key appears in the console's menus and whether it is restricted, and returns it
    as stored. A field left out keeps its value. A key cannot be both hidden and preferred (400). A
    restricted key is grouped by, filtered on and listed only for readers holding manageTagKeys; every
    other reader's cost read through it is refused with 403 tag_key_restricted.

    Needs an organization token with `manageTagKeys`.

    Args:
        tag_key_id (str):
        body (UpdateTagKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | TagKeyResponse
    """

    return (
        await asyncio_detailed(
            tag_key_id=tag_key_id,
            client=client,
            body=body,
        )
    ).parsed
