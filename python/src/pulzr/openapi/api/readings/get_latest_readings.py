from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_latest_readings_response import GetLatestReadingsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    quantity: str | Unset = UNSET,
    channel: str | Unset = UNSET,
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["quantity"] = quantity

    params["channel"] = channel

    params["devices"] = devices

    json_application_id: str | Unset = UNSET
    if not isinstance(application_id, Unset):
        json_application_id = str(application_id)
    params["applicationId"] = json_application_id

    json_device_type_id: str | Unset = UNSET
    if not isinstance(device_type_id, Unset):
        json_device_type_id = str(device_type_id)
    params["deviceTypeId"] = json_device_type_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/readings/latest",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetLatestReadingsResponse | None:
    if response.status_code == 200:
        response_200 = GetLatestReadingsResponse.from_dict(response.json())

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
) -> Response[Error | GetLatestReadingsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    quantity: str | Unset = UNSET,
    channel: str | Unset = UNSET,
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetLatestReadingsResponse]:
    """Each device's newest canonical readings

     Keys are `quantity` or `quantity.channel`. Without `quantity`, merged
    from each device's last few dozen uplinks, so a value sent only in a
    daily status frame still appears. With it, the newest uplink that
    carried the quantity, however old, and only devices that have one.
    `reports` is what the device type can report, so a missing key means
    "not recently", not "never". Booleans are true/false here.

    Args:
        quantity (str | Unset):
        channel (str | Unset):
        devices (str | Unset):
        application_id (UUID | Unset):
        device_type_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLatestReadingsResponse]
    """

    kwargs = _get_kwargs(
        quantity=quantity,
        channel=channel,
        devices=devices,
        application_id=application_id,
        device_type_id=device_type_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    quantity: str | Unset = UNSET,
    channel: str | Unset = UNSET,
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GetLatestReadingsResponse | None:
    """Each device's newest canonical readings

     Keys are `quantity` or `quantity.channel`. Without `quantity`, merged
    from each device's last few dozen uplinks, so a value sent only in a
    daily status frame still appears. With it, the newest uplink that
    carried the quantity, however old, and only devices that have one.
    `reports` is what the device type can report, so a missing key means
    "not recently", not "never". Booleans are true/false here.

    Args:
        quantity (str | Unset):
        channel (str | Unset):
        devices (str | Unset):
        application_id (UUID | Unset):
        device_type_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLatestReadingsResponse
    """

    return sync_detailed(
        client=client,
        quantity=quantity,
        channel=channel,
        devices=devices,
        application_id=application_id,
        device_type_id=device_type_id,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    quantity: str | Unset = UNSET,
    channel: str | Unset = UNSET,
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetLatestReadingsResponse]:
    """Each device's newest canonical readings

     Keys are `quantity` or `quantity.channel`. Without `quantity`, merged
    from each device's last few dozen uplinks, so a value sent only in a
    daily status frame still appears. With it, the newest uplink that
    carried the quantity, however old, and only devices that have one.
    `reports` is what the device type can report, so a missing key means
    "not recently", not "never". Booleans are true/false here.

    Args:
        quantity (str | Unset):
        channel (str | Unset):
        devices (str | Unset):
        application_id (UUID | Unset):
        device_type_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLatestReadingsResponse]
    """

    kwargs = _get_kwargs(
        quantity=quantity,
        channel=channel,
        devices=devices,
        application_id=application_id,
        device_type_id=device_type_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    quantity: str | Unset = UNSET,
    channel: str | Unset = UNSET,
    devices: str | Unset = UNSET,
    application_id: UUID | Unset = UNSET,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GetLatestReadingsResponse | None:
    """Each device's newest canonical readings

     Keys are `quantity` or `quantity.channel`. Without `quantity`, merged
    from each device's last few dozen uplinks, so a value sent only in a
    daily status frame still appears. With it, the newest uplink that
    carried the quantity, however old, and only devices that have one.
    `reports` is what the device type can report, so a missing key means
    "not recently", not "never". Booleans are true/false here.

    Args:
        quantity (str | Unset):
        channel (str | Unset):
        devices (str | Unset):
        application_id (UUID | Unset):
        device_type_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLatestReadingsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            quantity=quantity,
            channel=channel,
            devices=devices,
            application_id=application_id,
            device_type_id=device_type_id,
            x_active_org=x_active_org,
        )
    ).parsed
