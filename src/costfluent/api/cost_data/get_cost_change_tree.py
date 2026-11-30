import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.change_layout import ChangeLayout
from ...models.cost_change_tree_response import CostChangeTreeResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    workspace_id: str,
    cost_report_id: None | str | Unset = UNSET,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    compare: None | str | Unset = UNSET,
    comparison_start_date: datetime.date | None | Unset = UNSET,
    comparison_end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    group_by: list[str] | None | Unset = UNSET,
    limit: int | Unset = 10,
    min_amount: str | Unset = "0",
    min_percent: str | Unset = "0",
    direction: str | Unset = "both",
    layout: ChangeLayout | Unset = ChangeLayout.TREE,
    include_credits: bool | None | Unset = UNSET,
    include_refunds: bool | None | Unset = UNSET,
    include_tax: bool | None | Unset = UNSET,
    amortize: bool | None | Unset = UNSET,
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

    json_compare: None | str | Unset
    if isinstance(compare, Unset):
        json_compare = UNSET
    else:
        json_compare = compare
    params["compare"] = json_compare

    json_comparison_start_date: None | str | Unset
    if isinstance(comparison_start_date, Unset):
        json_comparison_start_date = UNSET
    elif isinstance(comparison_start_date, datetime.date):
        json_comparison_start_date = comparison_start_date.isoformat()
    else:
        json_comparison_start_date = comparison_start_date
    params["comparisonStartDate"] = json_comparison_start_date

    json_comparison_end_date: None | str | Unset
    if isinstance(comparison_end_date, Unset):
        json_comparison_end_date = UNSET
    elif isinstance(comparison_end_date, datetime.date):
        json_comparison_end_date = comparison_end_date.isoformat()
    else:
        json_comparison_end_date = comparison_end_date
    params["comparisonEndDate"] = json_comparison_end_date

    json_filter_: None | str | Unset
    if isinstance(filter_, Unset):
        json_filter_ = UNSET
    else:
        json_filter_ = filter_
    params["filter"] = json_filter_

    json_group_by: list[str] | None | Unset
    if isinstance(group_by, Unset):
        json_group_by = UNSET
    elif isinstance(group_by, list):
        json_group_by = group_by

    else:
        json_group_by = group_by
    params["groupBy"] = json_group_by

    params["limit"] = limit

    params["minAmount"] = min_amount

    params["minPercent"] = min_percent

    params["direction"] = direction

    json_layout: str | Unset = UNSET
    if not isinstance(layout, Unset):
        json_layout = layout.value

    params["layout"] = json_layout

    json_include_credits: bool | None | Unset
    if isinstance(include_credits, Unset):
        json_include_credits = UNSET
    else:
        json_include_credits = include_credits
    params["includeCredits"] = json_include_credits

    json_include_refunds: bool | None | Unset
    if isinstance(include_refunds, Unset):
        json_include_refunds = UNSET
    else:
        json_include_refunds = include_refunds
    params["includeRefunds"] = json_include_refunds

    json_include_tax: bool | None | Unset
    if isinstance(include_tax, Unset):
        json_include_tax = UNSET
    else:
        json_include_tax = include_tax
    params["includeTax"] = json_include_tax

    json_amortize: bool | None | Unset
    if isinstance(amortize, Unset):
        json_amortize = UNSET
    else:
        json_amortize = amortize
    params["amortize"] = json_amortize

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/costs/change-tree",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CostChangeTreeResponse | None:
    if response.status_code == 200:
        response_200 = CostChangeTreeResponse.from_dict(response.json())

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
) -> Response[ApiError | CostChangeTreeResponse]:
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
    compare: None | str | Unset = UNSET,
    comparison_start_date: datetime.date | None | Unset = UNSET,
    comparison_end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    group_by: list[str] | None | Unset = UNSET,
    limit: int | Unset = 10,
    min_amount: str | Unset = "0",
    min_percent: str | Unset = "0",
    direction: str | Unset = "both",
    layout: ChangeLayout | Unset = ChangeLayout.TREE,
    include_credits: bool | None | Unset = UNSET,
    include_refunds: bool | None | Unset = UNSET,
    include_tax: bool | None | Unset = UNSET,
    amortize: bool | None | Unset = UNSET,
) -> Response[ApiError | CostChangeTreeResponse]:
    """Get cost change tree

     A report's change as risers and fallers over one to three grouping slots, any a report takes (tags,
    virtual tags and segments included): the window against its comparison window, through the settled
    day as the report's change compares them, so level one sums to the report's change. Per direction,
    the `limit` largest level-one nodes past both thresholds and the three largest children of each that
    moved the same way; or, as a table, the `limit` largest rows of the deepest level. Name a saved
    report with `costReportId`, or give `startDate` and `endDate`. Part of change investigation: a plan
    without it is refused with 422 plan_upgrade_required.

    Needs a token with `viewCosts` on the workspace for every read, and `viewCostReports` too for a
    saved report named by costReportId.

    Args:
        workspace_id (str):
        cost_report_id (None | str | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        compare (None | str | Unset):
        comparison_start_date (datetime.date | None | Unset):
        comparison_end_date (datetime.date | None | Unset):
        filter_ (None | str | Unset):
        group_by (list[str] | None | Unset):
        limit (int | Unset):  Default: 10.
        min_amount (str | Unset):  Default: '0'.
        min_percent (str | Unset):  Default: '0'.
        direction (str | Unset):  Default: 'both'.
        layout (ChangeLayout | Unset):  Default: ChangeLayout.TREE.
        include_credits (bool | None | Unset):
        include_refunds (bool | None | Unset):
        include_tax (bool | None | Unset):
        amortize (bool | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostChangeTreeResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        cost_report_id=cost_report_id,
        start_date=start_date,
        end_date=end_date,
        compare=compare,
        comparison_start_date=comparison_start_date,
        comparison_end_date=comparison_end_date,
        filter_=filter_,
        group_by=group_by,
        limit=limit,
        min_amount=min_amount,
        min_percent=min_percent,
        direction=direction,
        layout=layout,
        include_credits=include_credits,
        include_refunds=include_refunds,
        include_tax=include_tax,
        amortize=amortize,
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
    compare: None | str | Unset = UNSET,
    comparison_start_date: datetime.date | None | Unset = UNSET,
    comparison_end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    group_by: list[str] | None | Unset = UNSET,
    limit: int | Unset = 10,
    min_amount: str | Unset = "0",
    min_percent: str | Unset = "0",
    direction: str | Unset = "both",
    layout: ChangeLayout | Unset = ChangeLayout.TREE,
    include_credits: bool | None | Unset = UNSET,
    include_refunds: bool | None | Unset = UNSET,
    include_tax: bool | None | Unset = UNSET,
    amortize: bool | None | Unset = UNSET,
) -> ApiError | CostChangeTreeResponse | None:
    """Get cost change tree

     A report's change as risers and fallers over one to three grouping slots, any a report takes (tags,
    virtual tags and segments included): the window against its comparison window, through the settled
    day as the report's change compares them, so level one sums to the report's change. Per direction,
    the `limit` largest level-one nodes past both thresholds and the three largest children of each that
    moved the same way; or, as a table, the `limit` largest rows of the deepest level. Name a saved
    report with `costReportId`, or give `startDate` and `endDate`. Part of change investigation: a plan
    without it is refused with 422 plan_upgrade_required.

    Needs a token with `viewCosts` on the workspace for every read, and `viewCostReports` too for a
    saved report named by costReportId.

    Args:
        workspace_id (str):
        cost_report_id (None | str | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        compare (None | str | Unset):
        comparison_start_date (datetime.date | None | Unset):
        comparison_end_date (datetime.date | None | Unset):
        filter_ (None | str | Unset):
        group_by (list[str] | None | Unset):
        limit (int | Unset):  Default: 10.
        min_amount (str | Unset):  Default: '0'.
        min_percent (str | Unset):  Default: '0'.
        direction (str | Unset):  Default: 'both'.
        layout (ChangeLayout | Unset):  Default: ChangeLayout.TREE.
        include_credits (bool | None | Unset):
        include_refunds (bool | None | Unset):
        include_tax (bool | None | Unset):
        amortize (bool | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostChangeTreeResponse
    """

    return sync_detailed(
        client=client,
        workspace_id=workspace_id,
        cost_report_id=cost_report_id,
        start_date=start_date,
        end_date=end_date,
        compare=compare,
        comparison_start_date=comparison_start_date,
        comparison_end_date=comparison_end_date,
        filter_=filter_,
        group_by=group_by,
        limit=limit,
        min_amount=min_amount,
        min_percent=min_percent,
        direction=direction,
        layout=layout,
        include_credits=include_credits,
        include_refunds=include_refunds,
        include_tax=include_tax,
        amortize=amortize,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    workspace_id: str,
    cost_report_id: None | str | Unset = UNSET,
    start_date: datetime.date | None | Unset = UNSET,
    end_date: datetime.date | None | Unset = UNSET,
    compare: None | str | Unset = UNSET,
    comparison_start_date: datetime.date | None | Unset = UNSET,
    comparison_end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    group_by: list[str] | None | Unset = UNSET,
    limit: int | Unset = 10,
    min_amount: str | Unset = "0",
    min_percent: str | Unset = "0",
    direction: str | Unset = "both",
    layout: ChangeLayout | Unset = ChangeLayout.TREE,
    include_credits: bool | None | Unset = UNSET,
    include_refunds: bool | None | Unset = UNSET,
    include_tax: bool | None | Unset = UNSET,
    amortize: bool | None | Unset = UNSET,
) -> Response[ApiError | CostChangeTreeResponse]:
    """Get cost change tree

     A report's change as risers and fallers over one to three grouping slots, any a report takes (tags,
    virtual tags and segments included): the window against its comparison window, through the settled
    day as the report's change compares them, so level one sums to the report's change. Per direction,
    the `limit` largest level-one nodes past both thresholds and the three largest children of each that
    moved the same way; or, as a table, the `limit` largest rows of the deepest level. Name a saved
    report with `costReportId`, or give `startDate` and `endDate`. Part of change investigation: a plan
    without it is refused with 422 plan_upgrade_required.

    Needs a token with `viewCosts` on the workspace for every read, and `viewCostReports` too for a
    saved report named by costReportId.

    Args:
        workspace_id (str):
        cost_report_id (None | str | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        compare (None | str | Unset):
        comparison_start_date (datetime.date | None | Unset):
        comparison_end_date (datetime.date | None | Unset):
        filter_ (None | str | Unset):
        group_by (list[str] | None | Unset):
        limit (int | Unset):  Default: 10.
        min_amount (str | Unset):  Default: '0'.
        min_percent (str | Unset):  Default: '0'.
        direction (str | Unset):  Default: 'both'.
        layout (ChangeLayout | Unset):  Default: ChangeLayout.TREE.
        include_credits (bool | None | Unset):
        include_refunds (bool | None | Unset):
        include_tax (bool | None | Unset):
        amortize (bool | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostChangeTreeResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        cost_report_id=cost_report_id,
        start_date=start_date,
        end_date=end_date,
        compare=compare,
        comparison_start_date=comparison_start_date,
        comparison_end_date=comparison_end_date,
        filter_=filter_,
        group_by=group_by,
        limit=limit,
        min_amount=min_amount,
        min_percent=min_percent,
        direction=direction,
        layout=layout,
        include_credits=include_credits,
        include_refunds=include_refunds,
        include_tax=include_tax,
        amortize=amortize,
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
    compare: None | str | Unset = UNSET,
    comparison_start_date: datetime.date | None | Unset = UNSET,
    comparison_end_date: datetime.date | None | Unset = UNSET,
    filter_: None | str | Unset = UNSET,
    group_by: list[str] | None | Unset = UNSET,
    limit: int | Unset = 10,
    min_amount: str | Unset = "0",
    min_percent: str | Unset = "0",
    direction: str | Unset = "both",
    layout: ChangeLayout | Unset = ChangeLayout.TREE,
    include_credits: bool | None | Unset = UNSET,
    include_refunds: bool | None | Unset = UNSET,
    include_tax: bool | None | Unset = UNSET,
    amortize: bool | None | Unset = UNSET,
) -> ApiError | CostChangeTreeResponse | None:
    """Get cost change tree

     A report's change as risers and fallers over one to three grouping slots, any a report takes (tags,
    virtual tags and segments included): the window against its comparison window, through the settled
    day as the report's change compares them, so level one sums to the report's change. Per direction,
    the `limit` largest level-one nodes past both thresholds and the three largest children of each that
    moved the same way; or, as a table, the `limit` largest rows of the deepest level. Name a saved
    report with `costReportId`, or give `startDate` and `endDate`. Part of change investigation: a plan
    without it is refused with 422 plan_upgrade_required.

    Needs a token with `viewCosts` on the workspace for every read, and `viewCostReports` too for a
    saved report named by costReportId.

    Args:
        workspace_id (str):
        cost_report_id (None | str | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        compare (None | str | Unset):
        comparison_start_date (datetime.date | None | Unset):
        comparison_end_date (datetime.date | None | Unset):
        filter_ (None | str | Unset):
        group_by (list[str] | None | Unset):
        limit (int | Unset):  Default: 10.
        min_amount (str | Unset):  Default: '0'.
        min_percent (str | Unset):  Default: '0'.
        direction (str | Unset):  Default: 'both'.
        layout (ChangeLayout | Unset):  Default: ChangeLayout.TREE.
        include_credits (bool | None | Unset):
        include_refunds (bool | None | Unset):
        include_tax (bool | None | Unset):
        amortize (bool | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostChangeTreeResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            workspace_id=workspace_id,
            cost_report_id=cost_report_id,
            start_date=start_date,
            end_date=end_date,
            compare=compare,
            comparison_start_date=comparison_start_date,
            comparison_end_date=comparison_end_date,
            filter_=filter_,
            group_by=group_by,
            limit=limit,
            min_amount=min_amount,
            min_percent=min_percent,
            direction=direction,
            layout=layout,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            amortize=amortize,
        )
    ).parsed
