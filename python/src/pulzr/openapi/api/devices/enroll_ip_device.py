from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.enroll_ip_device_request import EnrollIpDeviceRequest
from ...models.enroll_ip_device_response import EnrollIpDeviceResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: EnrollIpDeviceRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/devices/enroll",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnrollIpDeviceResponse | Error | None:
    if response.status_code == 200:
        response_200 = EnrollIpDeviceResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnrollIpDeviceResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: EnrollIpDeviceRequest,
) -> Response[EnrollIpDeviceResponse | Error]:
    """An IP device trades its enrollment code for a certificate

     Called by the device, once, with a code an org admin got from `POST /api/v1/ip-devices`. No
    credential: the code is single use and lasts a day. The certificate's subject is `CN=<eui>` with its
    serial as `serialNumber`, for a year. See docs/device-protocol.md section 2.

    Args:
        body (EnrollIpDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnrollIpDeviceResponse | Error]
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
    body: EnrollIpDeviceRequest,
) -> EnrollIpDeviceResponse | Error | None:
    """An IP device trades its enrollment code for a certificate

     Called by the device, once, with a code an org admin got from `POST /api/v1/ip-devices`. No
    credential: the code is single use and lasts a day. The certificate's subject is `CN=<eui>` with its
    serial as `serialNumber`, for a year. See docs/device-protocol.md section 2.

    Args:
        body (EnrollIpDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnrollIpDeviceResponse | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: EnrollIpDeviceRequest,
) -> Response[EnrollIpDeviceResponse | Error]:
    """An IP device trades its enrollment code for a certificate

     Called by the device, once, with a code an org admin got from `POST /api/v1/ip-devices`. No
    credential: the code is single use and lasts a day. The certificate's subject is `CN=<eui>` with its
    serial as `serialNumber`, for a year. See docs/device-protocol.md section 2.

    Args:
        body (EnrollIpDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnrollIpDeviceResponse | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: EnrollIpDeviceRequest,
) -> EnrollIpDeviceResponse | Error | None:
    """An IP device trades its enrollment code for a certificate

     Called by the device, once, with a code an org admin got from `POST /api/v1/ip-devices`. No
    credential: the code is single use and lasts a day. The certificate's subject is `CN=<eui>` with its
    serial as `serialNumber`, for a year. See docs/device-protocol.md section 2.

    Args:
        body (EnrollIpDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnrollIpDeviceResponse | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
