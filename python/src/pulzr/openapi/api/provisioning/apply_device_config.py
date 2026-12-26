from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.apply_device_config_request import ApplyDeviceConfigRequest
from ...models.apply_device_config_response import ApplyDeviceConfigResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    body: ApplyDeviceConfigRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/provisioning/devices/{dev_eui}/config/apply".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApplyDeviceConfigResponse | Error | None:
    if response.status_code == 202:
        response_202 = ApplyDeviceConfigResponse.from_dict(response.json())

        return response_202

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
        response_409 = Error.from_dict(response.json())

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
) -> Response[ApplyDeviceConfigResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyDeviceConfigRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[ApplyDeviceConfigResponse | Error]:
    """Deliver the config document to a device over the air

     Org admin. Two ways, which the config's `paths` lists for the device.
    `bleGateway`: the write and the read-backs are relayed by a gateway that
    hears the device; the outcome lands in the config's `appliedVersion` and
    `reported`, typically within a minute. `lorawan`: one downlink per setting
    whose command sets it, sent at the device's next uplink; `result` is those
    commands. Without `via`, the relay when a gateway heard the device in the
    last 15 minutes, otherwise LoRaWAN. Returns at once either way.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (ApplyDeviceConfigRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplyDeviceConfigResponse | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyDeviceConfigRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> ApplyDeviceConfigResponse | Error | None:
    """Deliver the config document to a device over the air

     Org admin. Two ways, which the config's `paths` lists for the device.
    `bleGateway`: the write and the read-backs are relayed by a gateway that
    hears the device; the outcome lands in the config's `appliedVersion` and
    `reported`, typically within a minute. `lorawan`: one downlink per setting
    whose command sets it, sent at the device's next uplink; `result` is those
    commands. Without `via`, the relay when a gateway heard the device in the
    last 15 minutes, otherwise LoRaWAN. Returns at once either way.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (ApplyDeviceConfigRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplyDeviceConfigResponse | Error
    """

    return sync_detailed(
        dev_eui=dev_eui,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyDeviceConfigRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[ApplyDeviceConfigResponse | Error]:
    """Deliver the config document to a device over the air

     Org admin. Two ways, which the config's `paths` lists for the device.
    `bleGateway`: the write and the read-backs are relayed by a gateway that
    hears the device; the outcome lands in the config's `appliedVersion` and
    `reported`, typically within a minute. `lorawan`: one downlink per setting
    whose command sets it, sent at the device's next uplink; `result` is those
    commands. Without `via`, the relay when a gateway heard the device in the
    last 15 minutes, otherwise LoRaWAN. Returns at once either way.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (ApplyDeviceConfigRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplyDeviceConfigResponse | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyDeviceConfigRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> ApplyDeviceConfigResponse | Error | None:
    """Deliver the config document to a device over the air

     Org admin. Two ways, which the config's `paths` lists for the device.
    `bleGateway`: the write and the read-backs are relayed by a gateway that
    hears the device; the outcome lands in the config's `appliedVersion` and
    `reported`, typically within a minute. `lorawan`: one downlink per setting
    whose command sets it, sent at the device's next uplink; `result` is those
    commands. Without `via`, the relay when a gateway heard the device in the
    last 15 minutes, otherwise LoRaWAN. Returns at once either way.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (ApplyDeviceConfigRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplyDeviceConfigResponse | Error
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
