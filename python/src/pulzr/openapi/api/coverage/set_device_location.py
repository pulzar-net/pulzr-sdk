from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_location import DeviceLocation
from ...models.error import Error
from ...models.set_device_location_request import SetDeviceLocationRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    body: SetDeviceLocationRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/devices/{dev_eui}/location".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceLocation | Error | None:
    if response.status_code == 200:
        response_200 = DeviceLocation.from_dict(response.json())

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
) -> Response[DeviceLocation | Error]:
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
    body: SetDeviceLocationRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceLocation | Error]:
    """Set where a device is by hand

     For a sensor whose spot is known and that cannot report it: one mounted at a bay, or placed by a
    parking platform. Replaces any earlier placement; sending the same position again changes nothing.
    It shows as `manual` wherever a location is returned, below the device's own fix and above a solved
    or gateway position.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceLocationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceLocation | Error]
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
    body: SetDeviceLocationRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceLocation | Error | None:
    """Set where a device is by hand

     For a sensor whose spot is known and that cannot report it: one mounted at a bay, or placed by a
    parking platform. Replaces any earlier placement; sending the same position again changes nothing.
    It shows as `manual` wherever a location is returned, below the device's own fix and above a solved
    or gateway position.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceLocationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceLocation | Error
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
    body: SetDeviceLocationRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceLocation | Error]:
    """Set where a device is by hand

     For a sensor whose spot is known and that cannot report it: one mounted at a bay, or placed by a
    parking platform. Replaces any earlier placement; sending the same position again changes nothing.
    It shows as `manual` wherever a location is returned, below the device's own fix and above a solved
    or gateway position.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceLocationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceLocation | Error]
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
    body: SetDeviceLocationRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceLocation | Error | None:
    """Set where a device is by hand

     For a sensor whose spot is known and that cannot report it: one mounted at a bay, or placed by a
    parking platform. Replaces any earlier placement; sending the same position again changes nothing.
    It shows as `manual` wherever a location is returned, below the device's own fix and above a solved
    or gateway position.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceLocationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceLocation | Error
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
