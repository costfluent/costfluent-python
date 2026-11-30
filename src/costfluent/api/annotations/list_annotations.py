import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.paginated_response_of_annotation_response import (
    PaginatedResponseOfAnnotationResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    workspace_id: str,
    cost_report_id: None | str | Unset = UNSET,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    include_resolved: bool | Unset = False,
    text: None | str | Unset = UNSET,
    sources: list[str] | None | Unset = UNSET,
    categories: list[str] | None | Unset = UNSET,
    tags: list[str] | None | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["workspaceId"] = workspace_id

    json_cost_report_id: None | str | Unset
    if isinstance(cost_report_id, Unset):
        json_cost_report_id = UNSET
    else:
        json_cost_report_id = cost_report_id
    params["costReportId"] = json_cost_report_id

    json_start_date: None | str | Unset
    if isinstance(start_date, Unset):
        json_start_date = UNSET
    elif isinstance(start_date, datetime.date):
        json_start_date = start_date.isoformat()
    else:
        json_start_date = start_date
    params["startDate"] = json_start_date

    json_end_date: None | str | Unset
    if isinstance(end_date, Unset):
        json_end_date = UNSET
    elif isinstance(end_date, datetime.date):
        json_end_date = end_date.isoformat()
    else:
        json_end_date = end_date
    params["endDate"] = json_end_date

    params["includeResolved"] = include_resolved

    json_text: None | str | Unset
    if isinstance(text, Unset):
        json_text = UNSET
    else:
        json_text = text
    params["text"] = json_text

    json_sources: list[str] | None | Unset
    if isinstance(sources, Unset):
        json_sources = UNSET
    elif isinstance(sources, list):
        json_sources = sources

    else:
        json_sources = sources
    params["sources"] = json_sources

    json_categories: list[str] | None | Unset
    if isinstance(categories, Unset):
        json_categories = UNSET
    elif isinstance(categories, list):
        json_categories = categories

    else:
        json_categories = categories
    params["categories"] = json_categories

    json_tags: list[str] | None | Unset
    if isinstance(tags, Unset):
        json_tags = UNSET
    elif isinstance(tags, list):
        json_tags = tags

    else:
        json_tags = tags
    params["tags"] = json_tags

    params["page"] = page

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/annotations",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | PaginatedResponseOfAnnotationResponse | None:
    if response.status_code == 200:
        response_200 = PaginatedResponseOfAnnotationResponse.from_dict(response.json())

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
) -> Response[ApiError | PaginatedResponseOfAnnotationResponse]:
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
    cost_report_id: None | str | Unset = UNSET,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    include_resolved: bool | Unset = False,
    text: None | str | Unset = UNSET,
    sources: list[str] | None | Unset = UNSET,
    categories: list[str] | None | Unset = UNSET,
    tags: list[str] | None | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> Response[ApiError | PaginatedResponseOfAnnotationResponse]:
    """List annotations

     Returns the workspace's annotations by date, open ones unless includeResolved is set. With
    costReportId, those on that report and the whole workspace's. text, sources, categories and tags
    narrow the list; each list keeps an annotation holding any of its values. An unknown costReportId
    answers 404.

    Needs a token with `viewCostReports` on the workspace.

    Args:
        workspace_id (str):
        cost_report_id (None | str | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        include_resolved (bool | Unset):  Default: False.
        text (None | str | Unset):
        sources (list[str] | None | Unset):
        categories (list[str] | None | Unset):
        tags (list[str] | None | Unset):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PaginatedResponseOfAnnotationResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        cost_report_id=cost_report_id,
        start_date=start_date,
        end_date=end_date,
        include_resolved=include_resolved,
        text=text,
        sources=sources,
        categories=categories,
        tags=tags,
        page=page,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    cost_report_id: None | str | Unset = UNSET,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    include_resolved: bool | Unset = False,
    text: None | str | Unset = UNSET,
    sources: list[str] | None | Unset = UNSET,
    categories: list[str] | None | Unset = UNSET,
    tags: list[str] | None | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> ApiError | PaginatedResponseOfAnnotationResponse | None:
    """List annotations

     Returns the workspace's annotations by date, open ones unless includeResolved is set. With
    costReportId, those on that report and the whole workspace's. text, sources, categories and tags
    narrow the list; each list keeps an annotation holding any of its values. An unknown costReportId
    answers 404.

    Needs a token with `viewCostReports` on the workspace.

    Args:
        workspace_id (str):
        cost_report_id (None | str | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        include_resolved (bool | Unset):  Default: False.
        text (None | str | Unset):
        sources (list[str] | None | Unset):
        categories (list[str] | None | Unset):
        tags (list[str] | None | Unset):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PaginatedResponseOfAnnotationResponse
    """

    return sync_detailed(
        client=client,
        workspace_id=workspace_id,
        cost_report_id=cost_report_id,
        start_date=start_date,
        end_date=end_date,
        include_resolved=include_resolved,
        text=text,
        sources=sources,
        categories=categories,
        tags=tags,
        page=page,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    cost_report_id: None | str | Unset = UNSET,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    include_resolved: bool | Unset = False,
    text: None | str | Unset = UNSET,
    sources: list[str] | None | Unset = UNSET,
    categories: list[str] | None | Unset = UNSET,
    tags: list[str] | None | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> Response[ApiError | PaginatedResponseOfAnnotationResponse]:
    """List annotations

     Returns the workspace's annotations by date, open ones unless includeResolved is set. With
    costReportId, those on that report and the whole workspace's. text, sources, categories and tags
    narrow the list; each list keeps an annotation holding any of its values. An unknown costReportId
    answers 404.

    Needs a token with `viewCostReports` on the workspace.

    Args:
        workspace_id (str):
        cost_report_id (None | str | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        include_resolved (bool | Unset):  Default: False.
        text (None | str | Unset):
        sources (list[str] | None | Unset):
        categories (list[str] | None | Unset):
        tags (list[str] | None | Unset):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PaginatedResponseOfAnnotationResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        cost_report_id=cost_report_id,
        start_date=start_date,
        end_date=end_date,
        include_resolved=include_resolved,
        text=text,
        sources=sources,
        categories=categories,
        tags=tags,
        page=page,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    cost_report_id: None | str | Unset = UNSET,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    include_resolved: bool | Unset = False,
    text: None | str | Unset = UNSET,
    sources: list[str] | None | Unset = UNSET,
    categories: list[str] | None | Unset = UNSET,
    tags: list[str] | None | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 20,
) -> ApiError | PaginatedResponseOfAnnotationResponse | None:
    """List annotations

     Returns the workspace's annotations by date, open ones unless includeResolved is set. With
    costReportId, those on that report and the whole workspace's. text, sources, categories and tags
    narrow the list; each list keeps an annotation holding any of its values. An unknown costReportId
    answers 404.

    Needs a token with `viewCostReports` on the workspace.

    Args:
        workspace_id (str):
        cost_report_id (None | str | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        include_resolved (bool | Unset):  Default: False.
        text (None | str | Unset):
        sources (list[str] | None | Unset):
        categories (list[str] | None | Unset):
        tags (list[str] | None | Unset):
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PaginatedResponseOfAnnotationResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            workspace_id=workspace_id,
            cost_report_id=cost_report_id,
            start_date=start_date,
            end_date=end_date,
            include_resolved=include_resolved,
            text=text,
            sources=sources,
            categories=categories,
            tags=tags,
            page=page,
            limit=limit,
        )
    ).parsed
