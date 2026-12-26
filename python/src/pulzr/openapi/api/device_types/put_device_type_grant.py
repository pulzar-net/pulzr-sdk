from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_type_grant_list import DeviceTypeGrantList
from ...models.error import Error
from ...models.put_device_type_grant_request import PutDeviceTypeGrantRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_type_id: UUID,
    grantee: str,
    *,
    body: PutDeviceTypeGrantRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/device-types/{device_type_id}/grants/{grantee}".format(
            device_type_id=quote(str(device_type_id), safe=""),
            grantee=quote(str(grantee), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceTypeGrantList | Error | None:
    if response.status_code == 200:
        response_200 = DeviceTypeGrantList.from_dict(response.json())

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
) -> Response[DeviceTypeGrantList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    device_type_id: UUID,
    grantee: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutDeviceTypeGrantRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceTypeGrantList | Error]:
    """Share the type with an organization

     Org admin of the owner. `use`: list, onboard, deploy and decode with it, without its codec. `read`:
    its codec too. `edit`: change the type and commit its codec. Replaces the organization's grant.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        grantee (str):  Example: uscpts.
        x_active_org (str | Unset):  Example: usc.
        body (PutDeviceTypeGrantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceTypeGrantList | Error]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        grantee=grantee,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_type_id: UUID,
    grantee: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutDeviceTypeGrantRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceTypeGrantList | Error | None:
    """Share the type with an organization

     Org admin of the owner. `use`: list, onboard, deploy and decode with it, without its codec. `read`:
    its codec too. `edit`: change the type and commit its codec. Replaces the organization's grant.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        grantee (str):  Example: uscpts.
        x_active_org (str | Unset):  Example: usc.
        body (PutDeviceTypeGrantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceTypeGrantList | Error
    """

    return sync_detailed(
        device_type_id=device_type_id,
        grantee=grantee,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    grantee: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutDeviceTypeGrantRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceTypeGrantList | Error]:
    """Share the type with an organization

     Org admin of the owner. `use`: list, onboard, deploy and decode with it, without its codec. `read`:
    its codec too. `edit`: change the type and commit its codec. Replaces the organization's grant.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        grantee (str):  Example: uscpts.
        x_active_org (str | Unset):  Example: usc.
        body (PutDeviceTypeGrantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceTypeGrantList | Error]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        grantee=grantee,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_type_id: UUID,
    grantee: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutDeviceTypeGrantRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceTypeGrantList | Error | None:
    """Share the type with an organization

     Org admin of the owner. `use`: list, onboard, deploy and decode with it, without its codec. `read`:
    its codec too. `edit`: change the type and commit its codec. Replaces the organization's grant.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        grantee (str):  Example: uscpts.
        x_active_org (str | Unset):  Example: usc.
        body (PutDeviceTypeGrantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceTypeGrantList | Error
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            grantee=grantee,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
