from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analytics_request import AnalyticsRequest
from ...models.analytics_result import AnalyticsResult
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: AnalyticsRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/data/analytics",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AnalyticsResult | Error | None:
    if response.status_code == 200:
        response_200 = AnalyticsResult.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AnalyticsResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AnalyticsRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AnalyticsResult | Error]:
    """A named occupancy metric

     `field` is the state field; a sensor counts as in the state when the
    field equals `equals`, or, without `equals`, when it is true or
    non-zero.

    - `occupancyRate`: % of sensors whose last state in the bucket was occupied, carried forward through
    silent buckets.
    - `turnover`: state changes per bucket.
    - `dwell`: mean minutes in the state before the next reading.
    - `occupancyByHour`: % occupied by ISO day of week (1 = Monday) and hour, as `matrix`.
    - `reporting`: distinct sensors heard per bucket.
    - `parking`: as `values`, `Occupied` (% of the time reported), `Stays` (arrivals), `Typical stay`
    and `Longest stay` (minutes). A stay runs from a reading in the state to the next one not in it, or
    to where the sensor went quiet past `holdFor` (2 hours by default); one under way at the first
    reading counts for its time, not as an arrival.
    - `arrivalsByHour`: stays begun in each hour of the day, in `timezone`, as `categories`.
    - `stayLengths`: stays by length (<15m to 8h+), as `categories`.

    Time range and interval as `/data/query`. `lookback` (`28d`) reads that far back from the range's
    end instead of from its start: a weekly pattern on a board showing a day. `timezone` (IANA, UTC by
    default) is the one hours and weekdays are counted in. Reads only.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AnalyticsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsResult | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AnalyticsRequest,
    x_active_org: str | Unset = UNSET,
) -> AnalyticsResult | Error | None:
    """A named occupancy metric

     `field` is the state field; a sensor counts as in the state when the
    field equals `equals`, or, without `equals`, when it is true or
    non-zero.

    - `occupancyRate`: % of sensors whose last state in the bucket was occupied, carried forward through
    silent buckets.
    - `turnover`: state changes per bucket.
    - `dwell`: mean minutes in the state before the next reading.
    - `occupancyByHour`: % occupied by ISO day of week (1 = Monday) and hour, as `matrix`.
    - `reporting`: distinct sensors heard per bucket.
    - `parking`: as `values`, `Occupied` (% of the time reported), `Stays` (arrivals), `Typical stay`
    and `Longest stay` (minutes). A stay runs from a reading in the state to the next one not in it, or
    to where the sensor went quiet past `holdFor` (2 hours by default); one under way at the first
    reading counts for its time, not as an arrival.
    - `arrivalsByHour`: stays begun in each hour of the day, in `timezone`, as `categories`.
    - `stayLengths`: stays by length (<15m to 8h+), as `categories`.

    Time range and interval as `/data/query`. `lookback` (`28d`) reads that far back from the range's
    end instead of from its start: a weekly pattern on a board showing a day. `timezone` (IANA, UTC by
    default) is the one hours and weekdays are counted in. Reads only.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AnalyticsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsResult | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AnalyticsRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AnalyticsResult | Error]:
    """A named occupancy metric

     `field` is the state field; a sensor counts as in the state when the
    field equals `equals`, or, without `equals`, when it is true or
    non-zero.

    - `occupancyRate`: % of sensors whose last state in the bucket was occupied, carried forward through
    silent buckets.
    - `turnover`: state changes per bucket.
    - `dwell`: mean minutes in the state before the next reading.
    - `occupancyByHour`: % occupied by ISO day of week (1 = Monday) and hour, as `matrix`.
    - `reporting`: distinct sensors heard per bucket.
    - `parking`: as `values`, `Occupied` (% of the time reported), `Stays` (arrivals), `Typical stay`
    and `Longest stay` (minutes). A stay runs from a reading in the state to the next one not in it, or
    to where the sensor went quiet past `holdFor` (2 hours by default); one under way at the first
    reading counts for its time, not as an arrival.
    - `arrivalsByHour`: stays begun in each hour of the day, in `timezone`, as `categories`.
    - `stayLengths`: stays by length (<15m to 8h+), as `categories`.

    Time range and interval as `/data/query`. `lookback` (`28d`) reads that far back from the range's
    end instead of from its start: a weekly pattern on a board showing a day. `timezone` (IANA, UTC by
    default) is the one hours and weekdays are counted in. Reads only.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AnalyticsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsResult | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AnalyticsRequest,
    x_active_org: str | Unset = UNSET,
) -> AnalyticsResult | Error | None:
    """A named occupancy metric

     `field` is the state field; a sensor counts as in the state when the
    field equals `equals`, or, without `equals`, when it is true or
    non-zero.

    - `occupancyRate`: % of sensors whose last state in the bucket was occupied, carried forward through
    silent buckets.
    - `turnover`: state changes per bucket.
    - `dwell`: mean minutes in the state before the next reading.
    - `occupancyByHour`: % occupied by ISO day of week (1 = Monday) and hour, as `matrix`.
    - `reporting`: distinct sensors heard per bucket.
    - `parking`: as `values`, `Occupied` (% of the time reported), `Stays` (arrivals), `Typical stay`
    and `Longest stay` (minutes). A stay runs from a reading in the state to the next one not in it, or
    to where the sensor went quiet past `holdFor` (2 hours by default); one under way at the first
    reading counts for its time, not as an arrival.
    - `arrivalsByHour`: stays begun in each hour of the day, in `timezone`, as `categories`.
    - `stayLengths`: stays by length (<15m to 8h+), as `categories`.

    Time range and interval as `/data/query`. `lookback` (`28d`) reads that far back from the range's
    end instead of from its start: a weekly pattern on a board showing a day. `timezone` (IANA, UTC by
    default) is the one hours and weekdays are counted in. Reads only.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AnalyticsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
