from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provision_ble_request import ProvisionBleRequest
from ...models.provision_lorawan_request import ProvisionLorawanRequest
from ...models.provision_result import ProvisionResult
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ProvisionBleRequest | ProvisionLorawanRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/provisioning/devices",
    }

    if isinstance(body, ProvisionLorawanRequest):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ProvisionResult | QuotaError | None:
    if response.status_code == 201:
        response_201 = ProvisionResult.from_dict(response.json())

        return response_201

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ProvisionResult | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProvisionBleRequest | ProvisionLorawanRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ProvisionResult | QuotaError]:
    """Register a device, keys and all

     Org admin. A LoRaWAN device (`devEui`, `appKey`, `deviceProfile`) or,
    when `transport` is `ble` or `mac` is given, a Bluetooth beacon
    (`mac`, `deviceType`).

    Idempotent per device: one already in this org is updated
    (`created: false`), so an installer can retry after a timeout. One
    registered to another org is 409. Creating counts against the device
    quota (409 with `resource`/`limit`).

    `application` (id or name) defaults to the org's `parking`
    application, created on first use; a named one that does not exist is
    404. `deviceProfile` and `deviceType` take an id or a name.
    `joinEui` defaults to zeros. The AppKey is written as the LoRaWAN 1.0.x
    root key every time.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ProvisionBleRequest | ProvisionLorawanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProvisionResult | QuotaError]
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
    body: ProvisionBleRequest | ProvisionLorawanRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | ProvisionResult | QuotaError | None:
    """Register a device, keys and all

     Org admin. A LoRaWAN device (`devEui`, `appKey`, `deviceProfile`) or,
    when `transport` is `ble` or `mac` is given, a Bluetooth beacon
    (`mac`, `deviceType`).

    Idempotent per device: one already in this org is updated
    (`created: false`), so an installer can retry after a timeout. One
    registered to another org is 409. Creating counts against the device
    quota (409 with `resource`/`limit`).

    `application` (id or name) defaults to the org's `parking`
    application, created on first use; a named one that does not exist is
    404. `deviceProfile` and `deviceType` take an id or a name.
    `joinEui` defaults to zeros. The AppKey is written as the LoRaWAN 1.0.x
    root key every time.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ProvisionBleRequest | ProvisionLorawanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProvisionResult | QuotaError
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProvisionBleRequest | ProvisionLorawanRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ProvisionResult | QuotaError]:
    """Register a device, keys and all

     Org admin. A LoRaWAN device (`devEui`, `appKey`, `deviceProfile`) or,
    when `transport` is `ble` or `mac` is given, a Bluetooth beacon
    (`mac`, `deviceType`).

    Idempotent per device: one already in this org is updated
    (`created: false`), so an installer can retry after a timeout. One
    registered to another org is 409. Creating counts against the device
    quota (409 with `resource`/`limit`).

    `application` (id or name) defaults to the org's `parking`
    application, created on first use; a named one that does not exist is
    404. `deviceProfile` and `deviceType` take an id or a name.
    `joinEui` defaults to zeros. The AppKey is written as the LoRaWAN 1.0.x
    root key every time.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ProvisionBleRequest | ProvisionLorawanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProvisionResult | QuotaError]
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
    body: ProvisionBleRequest | ProvisionLorawanRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | ProvisionResult | QuotaError | None:
    """Register a device, keys and all

     Org admin. A LoRaWAN device (`devEui`, `appKey`, `deviceProfile`) or,
    when `transport` is `ble` or `mac` is given, a Bluetooth beacon
    (`mac`, `deviceType`).

    Idempotent per device: one already in this org is updated
    (`created: false`), so an installer can retry after a timeout. One
    registered to another org is 409. Creating counts against the device
    quota (409 with `resource`/`limit`).

    `application` (id or name) defaults to the org's `parking`
    application, created on first use; a named one that does not exist is
    404. `deviceProfile` and `deviceType` take an id or a name.
    `joinEui` defaults to zeros. The AppKey is written as the LoRaWAN 1.0.x
    root key every time.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ProvisionBleRequest | ProvisionLorawanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProvisionResult | QuotaError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
