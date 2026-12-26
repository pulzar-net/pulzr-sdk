from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.config_validation_error import ConfigValidationError
from ...models.device_config import DeviceConfig
from ...models.device_config_write import DeviceConfigWrite
from ...models.error import Error
from ...models.put_device_config_response_409 import PutDeviceConfigResponse409
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    body: DeviceConfigWrite,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/provisioning/devices/{dev_eui}/config".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409 | None:
    if response.status_code == 200:
        response_200 = DeviceConfig.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ConfigValidationError.from_dict(response.json())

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
        response_409 = PutDeviceConfigResponse409.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409
]:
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
    body: DeviceConfigWrite,
    x_active_org: str | Unset = UNSET,
) -> Response[
    ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409
]:
    """Replace a device's config document

     Org admin. Whole-document replace, never a merge. Send `version` (the
    one you loaded, 0 for a first write) to be refused with 409 and the
    current document if someone changed it since. A document that fails
    the type's schema is 400 with every problem in `fields`.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (DeviceConfigWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409]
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
    body: DeviceConfigWrite,
    x_active_org: str | Unset = UNSET,
) -> ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409 | None:
    """Replace a device's config document

     Org admin. Whole-document replace, never a merge. Send `version` (the
    one you loaded, 0 for a first write) to be refused with 409 and the
    current document if someone changed it since. A document that fails
    the type's schema is 400 with every problem in `fields`.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (DeviceConfigWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409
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
    body: DeviceConfigWrite,
    x_active_org: str | Unset = UNSET,
) -> Response[
    ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409
]:
    """Replace a device's config document

     Org admin. Whole-document replace, never a merge. Send `version` (the
    one you loaded, 0 for a first write) to be refused with 409 and the
    current document if someone changed it since. A document that fails
    the type's schema is 400 with every problem in `fields`.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (DeviceConfigWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409]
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
    body: DeviceConfigWrite,
    x_active_org: str | Unset = UNSET,
) -> ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409 | None:
    """Replace a device's config document

     Org admin. Whole-document replace, never a merge. Send `version` (the
    one you loaded, 0 for a first write) to be refused with 409 and the
    current document if someone changed it since. A document that fails
    the type's schema is 400 with every problem in `fields`.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (DeviceConfigWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigValidationError | DeviceConfig | Error | PutDeviceConfigResponse409
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
