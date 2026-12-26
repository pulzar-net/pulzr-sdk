from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_application_devices_response import ListApplicationDevicesResponse
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    application: str,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/provisioning/applications/{application}/devices".format(
            application=quote(str(application), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListApplicationDevicesResponse | QuotaError | None:
    if response.status_code == 200:
        response_200 = ListApplicationDevicesResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListApplicationDevicesResponse | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListApplicationDevicesResponse | QuotaError]:
    """Devices registered in one application

     Org admin. What is registered, heard or not: LoRaWAN devices from the
    LNS, then Bluetooth beacons. `boundSpace` is the device's
    parking space, from the tag a parking platform sets.
    (`parkeze_space` until that tag is renamed).

    Args:
        application (str):  Example: Osborne.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListApplicationDevicesResponse | QuotaError]
    """

    kwargs = _get_kwargs(
        application=application,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    application: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListApplicationDevicesResponse | QuotaError | None:
    """Devices registered in one application

     Org admin. What is registered, heard or not: LoRaWAN devices from the
    LNS, then Bluetooth beacons. `boundSpace` is the device's
    parking space, from the tag a parking platform sets.
    (`parkeze_space` until that tag is renamed).

    Args:
        application (str):  Example: Osborne.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListApplicationDevicesResponse | QuotaError
    """

    return sync_detailed(
        application=application,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    application: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListApplicationDevicesResponse | QuotaError]:
    """Devices registered in one application

     Org admin. What is registered, heard or not: LoRaWAN devices from the
    LNS, then Bluetooth beacons. `boundSpace` is the device's
    parking space, from the tag a parking platform sets.
    (`parkeze_space` until that tag is renamed).

    Args:
        application (str):  Example: Osborne.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListApplicationDevicesResponse | QuotaError]
    """

    kwargs = _get_kwargs(
        application=application,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    application: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListApplicationDevicesResponse | QuotaError | None:
    """Devices registered in one application

     Org admin. What is registered, heard or not: LoRaWAN devices from the
    LNS, then Bluetooth beacons. `boundSpace` is the device's
    parking space, from the tag a parking platform sets.
    (`parkeze_space` until that tag is renamed).

    Args:
        application (str):  Example: Osborne.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListApplicationDevicesResponse | QuotaError
    """

    return (
        await asyncio_detailed(
            application=application,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
