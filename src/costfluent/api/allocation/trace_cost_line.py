from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.trace_cost_line_request import TraceCostLineRequest
from ...models.trace_cost_line_response import TraceCostLineResponse
from ...types import Response


def _get_kwargs(
    *,
    body: TraceCostLineRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/allocation/trace",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | TraceCostLineResponse | None:
    if response.status_code == 200:
        response_200 = TraceCostLineResponse.from_dict(response.json())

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
) -> Response[ApiError | TraceCostLineResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: TraceCostLineRequest,
) -> Response[ApiError | TraceCostLineResponse]:
    """Trace a cost line

     What the workspace's virtual tags and allocation rules make of one cost line you type: each enabled
    virtual tag's value and the branch that gave it, the enabled rule and segment that claim the line,
    and each lookup table column's value with the tag, entry, pattern or default that gave it, and, for
    a pool split by a usage metric, the line's group and each segment's share of it or why it stays
    undistributed. With `draftVirtualTagId` it also traces that tag's saved draft, which needs
    `manageTags`; with `candidateRule` it says whether an unsaved rule would claim the line at its
    priority, which needs what the rule preview needs of its filter. It reads no cost and writes
    nothing. 409 when `draftVirtualTagId` names a tag with no saved draft.

    Needs a token with `viewCostAllocation` on the workspace for every line, `manageTags` too to trace a
    tag's draft (draftVirtualTagId), and `viewCosts` too to try an unsaved rule (candidateRule).

    Args:
        body (TraceCostLineRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | TraceCostLineResponse]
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
    body: TraceCostLineRequest,
) -> ApiError | TraceCostLineResponse | None:
    """Trace a cost line

     What the workspace's virtual tags and allocation rules make of one cost line you type: each enabled
    virtual tag's value and the branch that gave it, the enabled rule and segment that claim the line,
    and each lookup table column's value with the tag, entry, pattern or default that gave it, and, for
    a pool split by a usage metric, the line's group and each segment's share of it or why it stays
    undistributed. With `draftVirtualTagId` it also traces that tag's saved draft, which needs
    `manageTags`; with `candidateRule` it says whether an unsaved rule would claim the line at its
    priority, which needs what the rule preview needs of its filter. It reads no cost and writes
    nothing. 409 when `draftVirtualTagId` names a tag with no saved draft.

    Needs a token with `viewCostAllocation` on the workspace for every line, `manageTags` too to trace a
    tag's draft (draftVirtualTagId), and `viewCosts` too to try an unsaved rule (candidateRule).

    Args:
        body (TraceCostLineRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | TraceCostLineResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: TraceCostLineRequest,
) -> Response[ApiError | TraceCostLineResponse]:
    """Trace a cost line

     What the workspace's virtual tags and allocation rules make of one cost line you type: each enabled
    virtual tag's value and the branch that gave it, the enabled rule and segment that claim the line,
    and each lookup table column's value with the tag, entry, pattern or default that gave it, and, for
    a pool split by a usage metric, the line's group and each segment's share of it or why it stays
    undistributed. With `draftVirtualTagId` it also traces that tag's saved draft, which needs
    `manageTags`; with `candidateRule` it says whether an unsaved rule would claim the line at its
    priority, which needs what the rule preview needs of its filter. It reads no cost and writes
    nothing. 409 when `draftVirtualTagId` names a tag with no saved draft.

    Needs a token with `viewCostAllocation` on the workspace for every line, `manageTags` too to trace a
    tag's draft (draftVirtualTagId), and `viewCosts` too to try an unsaved rule (candidateRule).

    Args:
        body (TraceCostLineRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | TraceCostLineResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: TraceCostLineRequest,
) -> ApiError | TraceCostLineResponse | None:
    """Trace a cost line

     What the workspace's virtual tags and allocation rules make of one cost line you type: each enabled
    virtual tag's value and the branch that gave it, the enabled rule and segment that claim the line,
    and each lookup table column's value with the tag, entry, pattern or default that gave it, and, for
    a pool split by a usage metric, the line's group and each segment's share of it or why it stays
    undistributed. With `draftVirtualTagId` it also traces that tag's saved draft, which needs
    `manageTags`; with `candidateRule` it says whether an unsaved rule would claim the line at its
    priority, which needs what the rule preview needs of its filter. It reads no cost and writes
    nothing. 409 when `draftVirtualTagId` names a tag with no saved draft.

    Needs a token with `viewCostAllocation` on the workspace for every line, `manageTags` too to trace a
    tag's draft (draftVirtualTagId), and `viewCosts` too to try an unsaved rule (candidateRule).

    Args:
        body (TraceCostLineRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | TraceCostLineResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
