from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_reading_series_aggregate import (
    GetReadingSeriesAggregate,
)
from ...models.get_reading_series_from import (
    GetReadingSeriesFrom,
)
from ...models.get_reading_series_group_by import (
    GetReadingSeriesGroupBy,
)
from ...models.reading_series import ReadingSeries
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    quantity: str,
    channel: str | Unset = UNSET,
    from_: GetReadingSeriesFrom | Unset = "now-24h",
    interval: str | Unset = UNSET,
    aggregate: GetReadingSeriesAggregate | Unset = "mean",
    group_by: GetReadingSeriesGroupBy | Unset = "none",
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["quantity"] = quantity

    params["channel"] = channel

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_

    params["from"] = json_from_

    params["interval"] = interval

    json_aggregate: str | Unset = UNSET
    if not isinstance(aggregate, Unset):
        json_aggregate = aggregate

    params["aggregate"] = json_aggregate

    json_group_by: str | Unset = UNSET
    if not isinstance(group_by, Unset):
        json_group_by = group_by

    params["groupBy"] = json_group_by

    params["devices"] = devices

    json_application_id: str | Unset = UNSET
    if not isinstance(application_id, Unset):
        json_application_id = str(application_id)
    params["applicationId"] = json_application_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/readings",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ReadingSeries | None:
    if response.status_code == 200:
        response_200 = ReadingSeries.from_dict(response.json())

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
) -> Response[Error | ReadingSeries]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    quantity: str,
    channel: str | Unset = UNSET,
    from_: GetReadingSeriesFrom | Unset = "now-24h",
    interval: str | Unset = UNSET,
    aggregate: GetReadingSeriesAggregate | Unset = "mean",
    group_by: GetReadingSeriesGroupBy | Unset = "none",
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ReadingSeries]:
    """One quantity over time, across every vendor

     Bucketed on the quantity's canonical unit, whatever unit each codec
    reports. Booleans aggregate as 0/1, so `mean` of occupancy is the
    occupied share. `series` is pivoted: one object per bucket, a key per
    series (`value`, or each DevEUI with `groupBy=device`; `names` maps
    DevEUI to name). At most 2000 points. Shortened to the org's
    retention without error.

    Args:
        quantity (str):
        channel (str | Unset):
        from_ (GetReadingSeriesFrom | Unset):  Default: 'now-24h'.
        interval (str | Unset):
        aggregate (GetReadingSeriesAggregate | Unset):  Default: 'mean'.
        group_by (GetReadingSeriesGroupBy | Unset):  Default: 'none'.
        devices (str | Unset):
        application_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReadingSeries]
    """

    kwargs = _get_kwargs(
        quantity=quantity,
        channel=channel,
        from_=from_,
        interval=interval,
        aggregate=aggregate,
        group_by=group_by,
        devices=devices,
        application_id=application_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    quantity: str,
    channel: str | Unset = UNSET,
    from_: GetReadingSeriesFrom | Unset = "now-24h",
    interval: str | Unset = UNSET,
    aggregate: GetReadingSeriesAggregate | Unset = "mean",
    group_by: GetReadingSeriesGroupBy | Unset = "none",
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ReadingSeries | None:
    """One quantity over time, across every vendor

     Bucketed on the quantity's canonical unit, whatever unit each codec
    reports. Booleans aggregate as 0/1, so `mean` of occupancy is the
    occupied share. `series` is pivoted: one object per bucket, a key per
    series (`value`, or each DevEUI with `groupBy=device`; `names` maps
    DevEUI to name). At most 2000 points. Shortened to the org's
    retention without error.

    Args:
        quantity (str):
        channel (str | Unset):
        from_ (GetReadingSeriesFrom | Unset):  Default: 'now-24h'.
        interval (str | Unset):
        aggregate (GetReadingSeriesAggregate | Unset):  Default: 'mean'.
        group_by (GetReadingSeriesGroupBy | Unset):  Default: 'none'.
        devices (str | Unset):
        application_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReadingSeries
    """

    return sync_detailed(
        client=client,
        quantity=quantity,
        channel=channel,
        from_=from_,
        interval=interval,
        aggregate=aggregate,
        group_by=group_by,
        devices=devices,
        application_id=application_id,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    quantity: str,
    channel: str | Unset = UNSET,
    from_: GetReadingSeriesFrom | Unset = "now-24h",
    interval: str | Unset = UNSET,
    aggregate: GetReadingSeriesAggregate | Unset = "mean",
    group_by: GetReadingSeriesGroupBy | Unset = "none",
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ReadingSeries]:
    """One quantity over time, across every vendor

     Bucketed on the quantity's canonical unit, whatever unit each codec
    reports. Booleans aggregate as 0/1, so `mean` of occupancy is the
    occupied share. `series` is pivoted: one object per bucket, a key per
    series (`value`, or each DevEUI with `groupBy=device`; `names` maps
    DevEUI to name). At most 2000 points. Shortened to the org's
    retention without error.

    Args:
        quantity (str):
        channel (str | Unset):
        from_ (GetReadingSeriesFrom | Unset):  Default: 'now-24h'.
        interval (str | Unset):
        aggregate (GetReadingSeriesAggregate | Unset):  Default: 'mean'.
        group_by (GetReadingSeriesGroupBy | Unset):  Default: 'none'.
        devices (str | Unset):
        application_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReadingSeries]
    """

    kwargs = _get_kwargs(
        quantity=quantity,
        channel=channel,
        from_=from_,
        interval=interval,
        aggregate=aggregate,
        group_by=group_by,
        devices=devices,
        application_id=application_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    quantity: str,
    channel: str | Unset = UNSET,
    from_: GetReadingSeriesFrom | Unset = "now-24h",
    interval: str | Unset = UNSET,
    aggregate: GetReadingSeriesAggregate | Unset = "mean",
    group_by: GetReadingSeriesGroupBy | Unset = "none",
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ReadingSeries | None:
    """One quantity over time, across every vendor

     Bucketed on the quantity's canonical unit, whatever unit each codec
    reports. Booleans aggregate as 0/1, so `mean` of occupancy is the
    occupied share. `series` is pivoted: one object per bucket, a key per
    series (`value`, or each DevEUI with `groupBy=device`; `names` maps
    DevEUI to name). At most 2000 points. Shortened to the org's
    retention without error.

    Args:
        quantity (str):
        channel (str | Unset):
        from_ (GetReadingSeriesFrom | Unset):  Default: 'now-24h'.
        interval (str | Unset):
        aggregate (GetReadingSeriesAggregate | Unset):  Default: 'mean'.
        group_by (GetReadingSeriesGroupBy | Unset):  Default: 'none'.
        devices (str | Unset):
        application_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReadingSeries
    """

    return (
        await asyncio_detailed(
            client=client,
            quantity=quantity,
            channel=channel,
            from_=from_,
            interval=interval,
            aggregate=aggregate,
            group_by=group_by,
            devices=devices,
            application_id=application_id,
            x_active_org=x_active_org,
        )
    ).parsed
