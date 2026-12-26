from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.gateway_ble_smp_upload_request import GatewayBleSmpUploadRequest
from ...models.gateway_ble_smp_upload_request_form_data import (
    GatewayBleSmpUploadRequestFormData,
)
from ...models.gatt_step import GattStep
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    mac: str,
    *,
    body: GatewayBleSmpUploadRequestFormData
    | GatewayBleSmpUploadRequest
    | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateways/{gateway_id}/ble/{mac}/smp/upload".format(
            gateway_id=quote(str(gateway_id), safe=""),
            mac=quote(str(mac), safe=""),
        ),
    }

    if isinstance(body, GatewayBleSmpUploadRequestFormData):
        _kwargs["files"] = body.to_multipart()

    if isinstance(body, GatewayBleSmpUploadRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GattStep | QuotaError | None:
    if response.status_code == 200:
        response_200 = GattStep.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = GattStep.from_dict(response.json())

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
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GattStep | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: GatewayBleSmpUploadRequestFormData
    | GatewayBleSmpUploadRequest
    | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GattStep | QuotaError]:
    """Upload firmware to any MCUboot device over Bluetooth SMP

     A one-off image (multipart `file`) or one of the organization's firmware images (`imageId`), with no
    deployment and no registered device. Uploaded on the session (authenticate first with write and
    subscribe, if the device wants it), marked for a test boot, the device reset; never confirmed by the
    gateway. Answers at once with the step: GET it for how it went. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        mac (str):  Example: D4:2F:1C:09:7A:31.
        x_active_org (str | Unset):  Example: usc.
        body (GatewayBleSmpUploadRequestFormData):
        body (GatewayBleSmpUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GattStep | QuotaError]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        mac=mac,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: GatewayBleSmpUploadRequestFormData
    | GatewayBleSmpUploadRequest
    | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GattStep | QuotaError | None:
    """Upload firmware to any MCUboot device over Bluetooth SMP

     A one-off image (multipart `file`) or one of the organization's firmware images (`imageId`), with no
    deployment and no registered device. Uploaded on the session (authenticate first with write and
    subscribe, if the device wants it), marked for a test boot, the device reset; never confirmed by the
    gateway. Answers at once with the step: GET it for how it went. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        mac (str):  Example: D4:2F:1C:09:7A:31.
        x_active_org (str | Unset):  Example: usc.
        body (GatewayBleSmpUploadRequestFormData):
        body (GatewayBleSmpUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GattStep | QuotaError
    """

    return sync_detailed(
        gateway_id=gateway_id,
        mac=mac,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: GatewayBleSmpUploadRequestFormData
    | GatewayBleSmpUploadRequest
    | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GattStep | QuotaError]:
    """Upload firmware to any MCUboot device over Bluetooth SMP

     A one-off image (multipart `file`) or one of the organization's firmware images (`imageId`), with no
    deployment and no registered device. Uploaded on the session (authenticate first with write and
    subscribe, if the device wants it), marked for a test boot, the device reset; never confirmed by the
    gateway. Answers at once with the step: GET it for how it went. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        mac (str):  Example: D4:2F:1C:09:7A:31.
        x_active_org (str | Unset):  Example: usc.
        body (GatewayBleSmpUploadRequestFormData):
        body (GatewayBleSmpUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GattStep | QuotaError]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        mac=mac,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: GatewayBleSmpUploadRequestFormData
    | GatewayBleSmpUploadRequest
    | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GattStep | QuotaError | None:
    """Upload firmware to any MCUboot device over Bluetooth SMP

     A one-off image (multipart `file`) or one of the organization's firmware images (`imageId`), with no
    deployment and no registered device. Uploaded on the session (authenticate first with write and
    subscribe, if the device wants it), marked for a test boot, the device reset; never confirmed by the
    gateway. Answers at once with the step: GET it for how it went. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        mac (str):  Example: D4:2F:1C:09:7A:31.
        x_active_org (str | Unset):  Example: usc.
        body (GatewayBleSmpUploadRequestFormData):
        body (GatewayBleSmpUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GattStep | QuotaError
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            mac=mac,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
