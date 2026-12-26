from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_type_transfer import DeviceTypeTransfer
from ...models.error import Error
from ...models.transfer_device_type_owner_request import TransferDeviceTypeOwnerRequest
from ...types import Response


def _get_kwargs(
    device_type_id: UUID,
    *,
    body: TransferDeviceTypeOwnerRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/device-types/{device_type_id}/owner".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceTypeTransfer | Error | None:
    if response.status_code == 200:
        response_200 = DeviceTypeTransfer.from_dict(response.json())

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
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceTypeTransfer | Error]:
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
    body: TransferDeviceTypeOwnerRequest,
) -> Response[DeviceTypeTransfer | Error]:
    """Give the type a new owner

     Network staff only; not available to API keys. In one transaction the type gets a new owner and the
    previous owner the grant `keep` names (`use` when omitted, `none` for nothing, refused while the
    previous owner still has devices, dashboards or firmware on it). The codec's history, the
    deployments in the previous owner's device profiles, firmware and dashboards stay as they are. A
    GitHub link the previous owner made ends, unless it keeps `edit` and GitHub says the repository is
    private; a link another org made under its own grant stays. Recorded as `device_type.transfer` in
    both organizations' activity.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        body (TransferDeviceTypeOwnerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceTypeTransfer | Error]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TransferDeviceTypeOwnerRequest,
) -> DeviceTypeTransfer | Error | None:
    """Give the type a new owner

     Network staff only; not available to API keys. In one transaction the type gets a new owner and the
    previous owner the grant `keep` names (`use` when omitted, `none` for nothing, refused while the
    previous owner still has devices, dashboards or firmware on it). The codec's history, the
    deployments in the previous owner's device profiles, firmware and dashboards stay as they are. A
    GitHub link the previous owner made ends, unless it keeps `edit` and GitHub says the repository is
    private; a link another org made under its own grant stays. Recorded as `device_type.transfer` in
    both organizations' activity.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        body (TransferDeviceTypeOwnerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceTypeTransfer | Error
    """

    return sync_detailed(
        device_type_id=device_type_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TransferDeviceTypeOwnerRequest,
) -> Response[DeviceTypeTransfer | Error]:
    """Give the type a new owner

     Network staff only; not available to API keys. In one transaction the type gets a new owner and the
    previous owner the grant `keep` names (`use` when omitted, `none` for nothing, refused while the
    previous owner still has devices, dashboards or firmware on it). The codec's history, the
    deployments in the previous owner's device profiles, firmware and dashboards stay as they are. A
    GitHub link the previous owner made ends, unless it keeps `edit` and GitHub says the repository is
    private; a link another org made under its own grant stays. Recorded as `device_type.transfer` in
    both organizations' activity.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        body (TransferDeviceTypeOwnerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceTypeTransfer | Error]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TransferDeviceTypeOwnerRequest,
) -> DeviceTypeTransfer | Error | None:
    """Give the type a new owner

     Network staff only; not available to API keys. In one transaction the type gets a new owner and the
    previous owner the grant `keep` names (`use` when omitted, `none` for nothing, refused while the
    previous owner still has devices, dashboards or firmware on it). The codec's history, the
    deployments in the previous owner's device profiles, firmware and dashboards stay as they are. A
    GitHub link the previous owner made ends, unless it keeps `edit` and GitHub says the repository is
    private; a link another org made under its own grant stays. Recorded as `device_type.transfer` in
    both organizations' activity.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        body (TransferDeviceTypeOwnerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceTypeTransfer | Error
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
            body=body,
        )
    ).parsed
