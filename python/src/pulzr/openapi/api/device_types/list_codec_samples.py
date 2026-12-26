from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_codec_samples_response import ListCodecSamplesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_type_id: UUID,
    *,
    limit: int | Unset = 20,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/device-types/{device_type_id}/samples".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListCodecSamplesResponse | None:
    if response.status_code == 200:
        response_200 = ListCodecSamplesResponse.from_dict(response.json())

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
) -> Response[Error | ListCodecSamplesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListCodecSamplesResponse]:
    """Recent frames as test vectors

     Real frames, raw bytes as hex, with what the deployed codec made of them (`decoded`, a reference
    rather than a verdict). LoRaWAN: the organization's latest frame per device and port, last 30 days.
    BLE: the type's beacons'
    raw advertisements, last 7 days, `fPort` carrying the advertisement type and `decoded` null.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        limit (int | Unset):  Default: 20.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCodecSamplesResponse]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    x_active_org: str | Unset = UNSET,
) -> Error | ListCodecSamplesResponse | None:
    """Recent frames as test vectors

     Real frames, raw bytes as hex, with what the deployed codec made of them (`decoded`, a reference
    rather than a verdict). LoRaWAN: the organization's latest frame per device and port, last 30 days.
    BLE: the type's beacons'
    raw advertisements, last 7 days, `fPort` carrying the advertisement type and `decoded` null.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        limit (int | Unset):  Default: 20.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCodecSamplesResponse
    """

    return sync_detailed(
        device_type_id=device_type_id,
        client=client,
        limit=limit,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListCodecSamplesResponse]:
    """Recent frames as test vectors

     Real frames, raw bytes as hex, with what the deployed codec made of them (`decoded`, a reference
    rather than a verdict). LoRaWAN: the organization's latest frame per device and port, last 30 days.
    BLE: the type's beacons'
    raw advertisements, last 7 days, `fPort` carrying the advertisement type and `decoded` null.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        limit (int | Unset):  Default: 20.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCodecSamplesResponse]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    x_active_org: str | Unset = UNSET,
) -> Error | ListCodecSamplesResponse | None:
    """Recent frames as test vectors

     Real frames, raw bytes as hex, with what the deployed codec made of them (`decoded`, a reference
    rather than a verdict). LoRaWAN: the organization's latest frame per device and port, last 30 days.
    BLE: the type's beacons'
    raw advertisements, last 7 days, `fPort` carrying the advertisement type and `decoded` null.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        limit (int | Unset):  Default: 20.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCodecSamplesResponse
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
            limit=limit,
            x_active_org=x_active_org,
        )
    ).parsed
