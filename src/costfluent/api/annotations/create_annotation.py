from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.annotation_response import AnnotationResponse
from ...models.api_error import ApiError
from ...models.create_annotation_request import CreateAnnotationRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateAnnotationRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/annotations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AnnotationResponse | ApiError | None:
    if response.status_code == 201:
        response_201 = AnnotationResponse.from_dict(response.json())

        return response_201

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
) -> Response[AnnotationResponse | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateAnnotationRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[AnnotationResponse | ApiError]:
    """Create annotation

     Pins a dated note to one to ten of the workspace's cost reports, or with wholeWorkspace to every
    report of the workspace, as a deploy pipeline or an incident tool does. occurredAt dates the note in
    the workspace's time zone and may stand in for date. A cost report that is not one of the
    workspace's answers 404 naming it.

    Needs a token with `updateCostReport` on the workspace.

    Args:
        idempotency_key (str | Unset):
        body (CreateAnnotationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnnotationResponse | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateAnnotationRequest,
    idempotency_key: str | Unset = UNSET,
) -> AnnotationResponse | ApiError | None:
    """Create annotation

     Pins a dated note to one to ten of the workspace's cost reports, or with wholeWorkspace to every
    report of the workspace, as a deploy pipeline or an incident tool does. occurredAt dates the note in
    the workspace's time zone and may stand in for date. A cost report that is not one of the
    workspace's answers 404 naming it.

    Needs a token with `updateCostReport` on the workspace.

    Args:
        idempotency_key (str | Unset):
        body (CreateAnnotationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnnotationResponse | ApiError
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateAnnotationRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[AnnotationResponse | ApiError]:
    """Create annotation

     Pins a dated note to one to ten of the workspace's cost reports, or with wholeWorkspace to every
    report of the workspace, as a deploy pipeline or an incident tool does. occurredAt dates the note in
    the workspace's time zone and may stand in for date. A cost report that is not one of the
    workspace's answers 404 naming it.

    Needs a token with `updateCostReport` on the workspace.

    Args:
        idempotency_key (str | Unset):
        body (CreateAnnotationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnnotationResponse | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateAnnotationRequest,
    idempotency_key: str | Unset = UNSET,
) -> AnnotationResponse | ApiError | None:
    """Create annotation

     Pins a dated note to one to ten of the workspace's cost reports, or with wholeWorkspace to every
    report of the workspace, as a deploy pipeline or an incident tool does. occurredAt dates the note in
    the workspace's time zone and may stand in for date. A cost report that is not one of the
    workspace's answers 404 naming it.

    Needs a token with `updateCostReport` on the workspace.

    Args:
        idempotency_key (str | Unset):
        body (CreateAnnotationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnnotationResponse | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
