from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.usage_value_report import UsageValueReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    month: str | Unset = UNSET,
    org: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["month"] = month

    params["org"] = org

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/usage-value",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | UsageValueReport | None:
    if response.status_code == 200:
        response_200 = UsageValueReport.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | UsageValueReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    month: str | Unset = UNSET,
    org: str | Unset = UNSET,
) -> Response[Error | UsageValueReport]:
    """What each organization's month is worth and costs

     Network staff only; not available to API keys, an organization's own people or a platform. Per
    organization: `charged`, its statement; `listValue`, the same usage priced on the reference plan
    (`referencePlan`); `directCost`, what serving it cost Pulzr: SIMs and their data from 1NCE's order
    prices (or the list price, labelled so), model tokens priced per model, by person in `aiByUser`, and
    telemetry storage. All USD. A `directCost` line with `amount` null has no rate and is not in
    `total`; `excluded` lists it.

    Args:
        month (str | Unset):
        org (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UsageValueReport]
    """

    kwargs = _get_kwargs(
        month=month,
        org=org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    month: str | Unset = UNSET,
    org: str | Unset = UNSET,
) -> Error | UsageValueReport | None:
    """What each organization's month is worth and costs

     Network staff only; not available to API keys, an organization's own people or a platform. Per
    organization: `charged`, its statement; `listValue`, the same usage priced on the reference plan
    (`referencePlan`); `directCost`, what serving it cost Pulzr: SIMs and their data from 1NCE's order
    prices (or the list price, labelled so), model tokens priced per model, by person in `aiByUser`, and
    telemetry storage. All USD. A `directCost` line with `amount` null has no rate and is not in
    `total`; `excluded` lists it.

    Args:
        month (str | Unset):
        org (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UsageValueReport
    """

    return sync_detailed(
        client=client,
        month=month,
        org=org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    month: str | Unset = UNSET,
    org: str | Unset = UNSET,
) -> Response[Error | UsageValueReport]:
    """What each organization's month is worth and costs

     Network staff only; not available to API keys, an organization's own people or a platform. Per
    organization: `charged`, its statement; `listValue`, the same usage priced on the reference plan
    (`referencePlan`); `directCost`, what serving it cost Pulzr: SIMs and their data from 1NCE's order
    prices (or the list price, labelled so), model tokens priced per model, by person in `aiByUser`, and
    telemetry storage. All USD. A `directCost` line with `amount` null has no rate and is not in
    `total`; `excluded` lists it.

    Args:
        month (str | Unset):
        org (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UsageValueReport]
    """

    kwargs = _get_kwargs(
        month=month,
        org=org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    month: str | Unset = UNSET,
    org: str | Unset = UNSET,
) -> Error | UsageValueReport | None:
    """What each organization's month is worth and costs

     Network staff only; not available to API keys, an organization's own people or a platform. Per
    organization: `charged`, its statement; `listValue`, the same usage priced on the reference plan
    (`referencePlan`); `directCost`, what serving it cost Pulzr: SIMs and their data from 1NCE's order
    prices (or the list price, labelled so), model tokens priced per model, by person in `aiByUser`, and
    telemetry storage. All USD. A `directCost` line with `amount` null has no rate and is not in
    `total`; `excluded` lists it.

    Args:
        month (str | Unset):
        org (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UsageValueReport
    """

    return (
        await asyncio_detailed(
            client=client,
            month=month,
            org=org,
        )
    ).parsed
