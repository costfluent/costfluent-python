from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cost_alert_preview_response import CostAlertPreviewResponse
from ...models.preview_cost_alert_request import PreviewCostAlertRequest
from ...types import Response


def _get_kwargs(
    *,
    body: PreviewCostAlertRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/cost-alerts/preview",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CostAlertPreviewResponse | None:
    if response.status_code == 200:
        response_200 = CostAlertPreviewResponse.from_dict(response.json())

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
) -> Response[ApiError | CostAlertPreviewResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PreviewCostAlertRequest,
) -> Response[ApiError | CostAlertPreviewResponse]:
    """Preview cost alert

     Replays an unsaved alert over the last settled days, 45 unless `days` says otherwise and at most 90,
    and returns the days it would have fired, the days it stayed silent while already triggered, and the
    notifications it would have sent, one per crossing. It reads today's cost, so cost that arrives late
    can change a past day, and a day it cannot state in the workspace's currency is unmeasured, never
    zero. Nothing is saved. A tagCoverageBelow alert is refused, and so is a condition on anything but
    cost. A unitCostAbove alert replays each day's seven-day cost per unit of `unitCostMetricId`, which
    it needs. A grouped condition is replayed per group over its eight largest groups, listed in
    `groups`; `groupsLeftOut` says whether more groups exist, which a created alert evaluates too.
    `message` is the message the latest notifying day, or `messageDay`, would have sent through the
    channel kind `appKey` names (email unless set), in English, from that day's figures; null when no
    day notifies. `thresholdType` sets what `thresholdValue` measures: `absolute`, the increase in cost
    against `comparisonPeriod`, in the alert's currency; `percentageIncrease`, that increase as a
    percentage; `budgetPercentage`, the month-to-date spend, from the 1st of the month through the last
    settled day, reaching `thresholdValue` in the alert's currency; `tagCoverageBelow`, the workspace's
    tag coverage falling below `thresholdValue` percent; `unitCostAbove`, the cost per unit of
    `unitCostMetricId` over the trailing seven settled days, as a report's unit cost line states it,
    rising above `thresholdValue`; `anomaly`, each value of `groupBy`, which it requires, scored on the
    last settled day against its own daily pattern as anomaly detection scores spend, firing once its
    cost is above its usual daily cost by at least `thresholdValue` in the alert's currency, where 0
    tells every value that stands out. `budgetPercentage` references no budget; its name is kept for
    compatibility.

    Needs a token with `viewCosts` on the workspace.

    Args:
        body (PreviewCostAlertRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostAlertPreviewResponse]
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
    body: PreviewCostAlertRequest,
) -> ApiError | CostAlertPreviewResponse | None:
    """Preview cost alert

     Replays an unsaved alert over the last settled days, 45 unless `days` says otherwise and at most 90,
    and returns the days it would have fired, the days it stayed silent while already triggered, and the
    notifications it would have sent, one per crossing. It reads today's cost, so cost that arrives late
    can change a past day, and a day it cannot state in the workspace's currency is unmeasured, never
    zero. Nothing is saved. A tagCoverageBelow alert is refused, and so is a condition on anything but
    cost. A unitCostAbove alert replays each day's seven-day cost per unit of `unitCostMetricId`, which
    it needs. A grouped condition is replayed per group over its eight largest groups, listed in
    `groups`; `groupsLeftOut` says whether more groups exist, which a created alert evaluates too.
    `message` is the message the latest notifying day, or `messageDay`, would have sent through the
    channel kind `appKey` names (email unless set), in English, from that day's figures; null when no
    day notifies. `thresholdType` sets what `thresholdValue` measures: `absolute`, the increase in cost
    against `comparisonPeriod`, in the alert's currency; `percentageIncrease`, that increase as a
    percentage; `budgetPercentage`, the month-to-date spend, from the 1st of the month through the last
    settled day, reaching `thresholdValue` in the alert's currency; `tagCoverageBelow`, the workspace's
    tag coverage falling below `thresholdValue` percent; `unitCostAbove`, the cost per unit of
    `unitCostMetricId` over the trailing seven settled days, as a report's unit cost line states it,
    rising above `thresholdValue`; `anomaly`, each value of `groupBy`, which it requires, scored on the
    last settled day against its own daily pattern as anomaly detection scores spend, firing once its
    cost is above its usual daily cost by at least `thresholdValue` in the alert's currency, where 0
    tells every value that stands out. `budgetPercentage` references no budget; its name is kept for
    compatibility.

    Needs a token with `viewCosts` on the workspace.

    Args:
        body (PreviewCostAlertRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostAlertPreviewResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PreviewCostAlertRequest,
) -> Response[ApiError | CostAlertPreviewResponse]:
    """Preview cost alert

     Replays an unsaved alert over the last settled days, 45 unless `days` says otherwise and at most 90,
    and returns the days it would have fired, the days it stayed silent while already triggered, and the
    notifications it would have sent, one per crossing. It reads today's cost, so cost that arrives late
    can change a past day, and a day it cannot state in the workspace's currency is unmeasured, never
    zero. Nothing is saved. A tagCoverageBelow alert is refused, and so is a condition on anything but
    cost. A unitCostAbove alert replays each day's seven-day cost per unit of `unitCostMetricId`, which
    it needs. A grouped condition is replayed per group over its eight largest groups, listed in
    `groups`; `groupsLeftOut` says whether more groups exist, which a created alert evaluates too.
    `message` is the message the latest notifying day, or `messageDay`, would have sent through the
    channel kind `appKey` names (email unless set), in English, from that day's figures; null when no
    day notifies. `thresholdType` sets what `thresholdValue` measures: `absolute`, the increase in cost
    against `comparisonPeriod`, in the alert's currency; `percentageIncrease`, that increase as a
    percentage; `budgetPercentage`, the month-to-date spend, from the 1st of the month through the last
    settled day, reaching `thresholdValue` in the alert's currency; `tagCoverageBelow`, the workspace's
    tag coverage falling below `thresholdValue` percent; `unitCostAbove`, the cost per unit of
    `unitCostMetricId` over the trailing seven settled days, as a report's unit cost line states it,
    rising above `thresholdValue`; `anomaly`, each value of `groupBy`, which it requires, scored on the
    last settled day against its own daily pattern as anomaly detection scores spend, firing once its
    cost is above its usual daily cost by at least `thresholdValue` in the alert's currency, where 0
    tells every value that stands out. `budgetPercentage` references no budget; its name is kept for
    compatibility.

    Needs a token with `viewCosts` on the workspace.

    Args:
        body (PreviewCostAlertRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CostAlertPreviewResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PreviewCostAlertRequest,
) -> ApiError | CostAlertPreviewResponse | None:
    """Preview cost alert

     Replays an unsaved alert over the last settled days, 45 unless `days` says otherwise and at most 90,
    and returns the days it would have fired, the days it stayed silent while already triggered, and the
    notifications it would have sent, one per crossing. It reads today's cost, so cost that arrives late
    can change a past day, and a day it cannot state in the workspace's currency is unmeasured, never
    zero. Nothing is saved. A tagCoverageBelow alert is refused, and so is a condition on anything but
    cost. A unitCostAbove alert replays each day's seven-day cost per unit of `unitCostMetricId`, which
    it needs. A grouped condition is replayed per group over its eight largest groups, listed in
    `groups`; `groupsLeftOut` says whether more groups exist, which a created alert evaluates too.
    `message` is the message the latest notifying day, or `messageDay`, would have sent through the
    channel kind `appKey` names (email unless set), in English, from that day's figures; null when no
    day notifies. `thresholdType` sets what `thresholdValue` measures: `absolute`, the increase in cost
    against `comparisonPeriod`, in the alert's currency; `percentageIncrease`, that increase as a
    percentage; `budgetPercentage`, the month-to-date spend, from the 1st of the month through the last
    settled day, reaching `thresholdValue` in the alert's currency; `tagCoverageBelow`, the workspace's
    tag coverage falling below `thresholdValue` percent; `unitCostAbove`, the cost per unit of
    `unitCostMetricId` over the trailing seven settled days, as a report's unit cost line states it,
    rising above `thresholdValue`; `anomaly`, each value of `groupBy`, which it requires, scored on the
    last settled day against its own daily pattern as anomaly detection scores spend, firing once its
    cost is above its usual daily cost by at least `thresholdValue` in the alert's currency, where 0
    tells every value that stands out. `budgetPercentage` references no budget; its name is kept for
    compatibility.

    Needs a token with `viewCosts` on the workspace.

    Args:
        body (PreviewCostAlertRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CostAlertPreviewResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
