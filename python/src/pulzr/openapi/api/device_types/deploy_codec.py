from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.codec_deploy import CodecDeploy
from ...models.deployment import Deployment
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_type_id: UUID,
    *,
    body: CodecDeploy | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/device-types/{device_type_id}/deploy".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Deployment | Error | None:
    if response.status_code == 200:
        response_200 = Deployment.from_dict(response.json())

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
) -> Response[Deployment | Error]:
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
    body: CodecDeploy | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Deployment | Error]:
    """Deploy a codec

     Org admin. Makes a commit the one that decodes live traffic. `commit` defaults to the tip.
    LoRaWAN: writes the codec into `deviceProfileId`, which must be in a tenant this organization owns.
    BLE: no profile; the type's beacons decode with it at once. A shared type is deployed by Pulzr only.
    A refusal from the LNS is returned with the LNS's status, its own error under `lns`.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (CodecDeploy | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Deployment | Error]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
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
    body: CodecDeploy | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Deployment | Error | None:
    """Deploy a codec

     Org admin. Makes a commit the one that decodes live traffic. `commit` defaults to the tip.
    LoRaWAN: writes the codec into `deviceProfileId`, which must be in a tenant this organization owns.
    BLE: no profile; the type's beacons decode with it at once. A shared type is deployed by Pulzr only.
    A refusal from the LNS is returned with the LNS's status, its own error under `lns`.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (CodecDeploy | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Deployment | Error
    """

    return sync_detailed(
        device_type_id=device_type_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CodecDeploy | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Deployment | Error]:
    """Deploy a codec

     Org admin. Makes a commit the one that decodes live traffic. `commit` defaults to the tip.
    LoRaWAN: writes the codec into `deviceProfileId`, which must be in a tenant this organization owns.
    BLE: no profile; the type's beacons decode with it at once. A shared type is deployed by Pulzr only.
    A refusal from the LNS is returned with the LNS's status, its own error under `lns`.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (CodecDeploy | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Deployment | Error]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CodecDeploy | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Deployment | Error | None:
    """Deploy a codec

     Org admin. Makes a commit the one that decodes live traffic. `commit` defaults to the tip.
    LoRaWAN: writes the codec into `deviceProfileId`, which must be in a tenant this organization owns.
    BLE: no profile; the type's beacons decode with it at once. A shared type is deployed by Pulzr only.
    A refusal from the LNS is returned with the LNS's status, its own error under `lns`.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (CodecDeploy | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Deployment | Error
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
