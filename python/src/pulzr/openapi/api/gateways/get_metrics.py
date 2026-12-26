from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_metrics_kind import GetMetricsKind
from ...models.get_metrics_response import GetMetricsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    kind: GetMetricsKind,
    id: str,
    metric: str,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    step: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_kind: str = kind
    params["kind"] = json_kind

    params["id"] = id

    params["metric"] = metric

    params["from"] = from_

    params["to"] = to

    params["step"] = step

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/metrics",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetMetricsResponse | None:
    if response.status_code == 200:
        response_200 = GetMetricsResponse.from_dict(response.json())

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
) -> Response[Error | GetMetricsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: GetMetricsKind,
    id: str,
    metric: str,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    step: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetMetricsResponse]:
    """One statistic of one gateway or IP device, over time

     A series from the metrics store, for the key's own organization only. `metric`
    must be in the catalog (`/api/v1/metrics/catalog`) for that `kind`. A gauge
    answers average, minimum and maximum per step. A counter is stored cumulative
    and answers its rate per second and its increase per step, with a reset (a reboot, a
    new broker session) counted from zero. Minute data is kept 30 days, hourly a year,
    daily five years; a step of a whole number of hours or days reads the rollups.

    Args:
        kind (GetMetricsKind):
        id (str):
        metric (str):
        from_ (str | Unset):
        to (str | Unset):
        step (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetMetricsResponse]
    """

    kwargs = _get_kwargs(
        kind=kind,
        id=id,
        metric=metric,
        from_=from_,
        to=to,
        step=step,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    kind: GetMetricsKind,
    id: str,
    metric: str,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    step: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GetMetricsResponse | None:
    """One statistic of one gateway or IP device, over time

     A series from the metrics store, for the key's own organization only. `metric`
    must be in the catalog (`/api/v1/metrics/catalog`) for that `kind`. A gauge
    answers average, minimum and maximum per step. A counter is stored cumulative
    and answers its rate per second and its increase per step, with a reset (a reboot, a
    new broker session) counted from zero. Minute data is kept 30 days, hourly a year,
    daily five years; a step of a whole number of hours or days reads the rollups.

    Args:
        kind (GetMetricsKind):
        id (str):
        metric (str):
        from_ (str | Unset):
        to (str | Unset):
        step (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetMetricsResponse
    """

    return sync_detailed(
        client=client,
        kind=kind,
        id=id,
        metric=metric,
        from_=from_,
        to=to,
        step=step,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: GetMetricsKind,
    id: str,
    metric: str,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    step: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetMetricsResponse]:
    """One statistic of one gateway or IP device, over time

     A series from the metrics store, for the key's own organization only. `metric`
    must be in the catalog (`/api/v1/metrics/catalog`) for that `kind`. A gauge
    answers average, minimum and maximum per step. A counter is stored cumulative
    and answers its rate per second and its increase per step, with a reset (a reboot, a
    new broker session) counted from zero. Minute data is kept 30 days, hourly a year,
    daily five years; a step of a whole number of hours or days reads the rollups.

    Args:
        kind (GetMetricsKind):
        id (str):
        metric (str):
        from_ (str | Unset):
        to (str | Unset):
        step (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetMetricsResponse]
    """

    kwargs = _get_kwargs(
        kind=kind,
        id=id,
        metric=metric,
        from_=from_,
        to=to,
        step=step,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    kind: GetMetricsKind,
    id: str,
    metric: str,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    step: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GetMetricsResponse | None:
    """One statistic of one gateway or IP device, over time

     A series from the metrics store, for the key's own organization only. `metric`
    must be in the catalog (`/api/v1/metrics/catalog`) for that `kind`. A gauge
    answers average, minimum and maximum per step. A counter is stored cumulative
    and answers its rate per second and its increase per step, with a reset (a reboot, a
    new broker session) counted from zero. Minute data is kept 30 days, hourly a year,
    daily five years; a step of a whole number of hours or days reads the rollups.

    Args:
        kind (GetMetricsKind):
        id (str):
        metric (str):
        from_ (str | Unset):
        to (str | Unset):
        step (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetMetricsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            kind=kind,
            id=id,
            metric=metric,
            from_=from_,
            to=to,
            step=step,
            x_active_org=x_active_org,
        )
    ).parsed
