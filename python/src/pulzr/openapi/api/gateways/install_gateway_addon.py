from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.install_gateway_addon_request import InstallGatewayAddonRequest
from ...models.install_gateway_addon_response_202 import InstallGatewayAddonResponse202
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    name: str,
    *,
    body: InstallGatewayAddonRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/{gateway_id}/addons/{name}".format(
            gateway_id=quote(str(gateway_id), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | InstallGatewayAddonResponse202 | None:
    if response.status_code == 202:
        response_202 = InstallGatewayAddonResponse202.from_dict(response.json())

        return response_202

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | InstallGatewayAddonResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: InstallGatewayAddonRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | InstallGatewayAddonResponse202]:
    """Install an add-on on a PulzrOS gateway

     Org admin of the owner or Pulzr staff, themselves or through an API key or an agent. The gateway
    downloads and installs it from its release's signed repository; the job settles against its report.
    Over a SIM it is refused (409, `cellular: true`, `bytes`) unless `overCellular` says the person was
    told.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        name (str):  Example: pulzr-edge.
        x_active_org (str | Unset):  Example: usc.
        body (InstallGatewayAddonRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InstallGatewayAddonResponse202]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        name=name,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: InstallGatewayAddonRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Any | InstallGatewayAddonResponse202 | None:
    """Install an add-on on a PulzrOS gateway

     Org admin of the owner or Pulzr staff, themselves or through an API key or an agent. The gateway
    downloads and installs it from its release's signed repository; the job settles against its report.
    Over a SIM it is refused (409, `cellular: true`, `bytes`) unless `overCellular` says the person was
    told.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        name (str):  Example: pulzr-edge.
        x_active_org (str | Unset):  Example: usc.
        body (InstallGatewayAddonRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InstallGatewayAddonResponse202
    """

    return sync_detailed(
        gateway_id=gateway_id,
        name=name,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: InstallGatewayAddonRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | InstallGatewayAddonResponse202]:
    """Install an add-on on a PulzrOS gateway

     Org admin of the owner or Pulzr staff, themselves or through an API key or an agent. The gateway
    downloads and installs it from its release's signed repository; the job settles against its report.
    Over a SIM it is refused (409, `cellular: true`, `bytes`) unless `overCellular` says the person was
    told.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        name (str):  Example: pulzr-edge.
        x_active_org (str | Unset):  Example: usc.
        body (InstallGatewayAddonRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InstallGatewayAddonResponse202]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        name=name,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: InstallGatewayAddonRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Any | InstallGatewayAddonResponse202 | None:
    """Install an add-on on a PulzrOS gateway

     Org admin of the owner or Pulzr staff, themselves or through an API key or an agent. The gateway
    downloads and installs it from its release's signed repository; the job settles against its report.
    Over a SIM it is refused (409, `cellular: true`, `bytes`) unless `overCellular` says the person was
    told.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        name (str):  Example: pulzr-edge.
        x_active_org (str | Unset):  Example: usc.
        body (InstallGatewayAddonRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InstallGatewayAddonResponse202
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            name=name,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
