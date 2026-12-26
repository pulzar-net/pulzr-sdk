from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.import_library_device_request import ImportLibraryDeviceRequest
from ...models.library_import import LibraryImport
from ...types import Response


def _get_kwargs(
    *,
    body: ImportLibraryDeviceRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/device-types/from-library",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | LibraryImport | None:
    if response.status_code == 200:
        response_200 = LibraryImport.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = LibraryImport.from_dict(response.json())

        return response_201

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | LibraryImport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportLibraryDeviceRequest,
) -> Response[Any | LibraryImport]:
    """Import a device from a device library

     A device type of this organization from the community's device libraries: for Zigbee, the zigbee-
    herdsman-converters definition for a gateway's interview of the device (or the one the library
    generates for a device it does not know), as a library codec the decoder runtime runs; for Z-Wave,
    the device's Z-Wave JS configuration file and its templates. Each is a revision of the type's codec,
    pinned. An existing type of the same vendor and model is updated to the release asked for.

    Args:
        body (ImportLibraryDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LibraryImport]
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
    client: AuthenticatedClient | Client,
    body: ImportLibraryDeviceRequest,
) -> Any | LibraryImport | None:
    """Import a device from a device library

     A device type of this organization from the community's device libraries: for Zigbee, the zigbee-
    herdsman-converters definition for a gateway's interview of the device (or the one the library
    generates for a device it does not know), as a library codec the decoder runtime runs; for Z-Wave,
    the device's Z-Wave JS configuration file and its templates. Each is a revision of the type's codec,
    pinned. An existing type of the same vendor and model is updated to the release asked for.

    Args:
        body (ImportLibraryDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LibraryImport
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportLibraryDeviceRequest,
) -> Response[Any | LibraryImport]:
    """Import a device from a device library

     A device type of this organization from the community's device libraries: for Zigbee, the zigbee-
    herdsman-converters definition for a gateway's interview of the device (or the one the library
    generates for a device it does not know), as a library codec the decoder runtime runs; for Z-Wave,
    the device's Z-Wave JS configuration file and its templates. Each is a revision of the type's codec,
    pinned. An existing type of the same vendor and model is updated to the release asked for.

    Args:
        body (ImportLibraryDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LibraryImport]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ImportLibraryDeviceRequest,
) -> Any | LibraryImport | None:
    """Import a device from a device library

     A device type of this organization from the community's device libraries: for Zigbee, the zigbee-
    herdsman-converters definition for a gateway's interview of the device (or the one the library
    generates for a device it does not know), as a library codec the decoder runtime runs; for Z-Wave,
    the device's Z-Wave JS configuration file and its templates. Each is a revision of the type's codec,
    pinned. An existing type of the same vendor and model is updated to the release asked for.

    Args:
        body (ImportLibraryDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LibraryImport
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
