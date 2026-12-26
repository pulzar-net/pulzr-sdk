from http import HTTPStatus
from typing import Any, Literal, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.remove_gateway_addon_response_202 import RemoveGatewayAddonResponse202
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    name: str,
    *,
    purge: Literal["1"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["purge"] = purge

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/gateway-ops/{gateway_id}/addons/{name}".format(
            gateway_id=quote(str(gateway_id), safe=""),
            name=quote(str(name), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | RemoveGatewayAddonResponse202 | None:
    if response.status_code == 202:
        response_202 = RemoveGatewayAddonResponse202.from_dict(response.json())

        return response_202

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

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
) -> Response[Any | Error | RemoveGatewayAddonResponse202]:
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
    purge: Literal["1"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | Error | RemoveGatewayAddonResponse202]:
    """Remove an add-on; `purge=1` drops its settings too

     Org admin of the owner or Pulzr staff, as a person.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        name (str):  Example: pulzr-edge.
        purge (Literal['1'] | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | RemoveGatewayAddonResponse202]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        name=name,
        purge=purge,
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
    purge: Literal["1"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | RemoveGatewayAddonResponse202 | None:
    """Remove an add-on; `purge=1` drops its settings too

     Org admin of the owner or Pulzr staff, as a person.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        name (str):  Example: pulzr-edge.
        purge (Literal['1'] | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | RemoveGatewayAddonResponse202
    """

    return sync_detailed(
        gateway_id=gateway_id,
        name=name,
        client=client,
        purge=purge,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    purge: Literal["1"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | Error | RemoveGatewayAddonResponse202]:
    """Remove an add-on; `purge=1` drops its settings too

     Org admin of the owner or Pulzr staff, as a person.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        name (str):  Example: pulzr-edge.
        purge (Literal['1'] | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | RemoveGatewayAddonResponse202]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        name=name,
        purge=purge,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    purge: Literal["1"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | RemoveGatewayAddonResponse202 | None:
    """Remove an add-on; `purge=1` drops its settings too

     Org admin of the owner or Pulzr staff, as a person.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        name (str):  Example: pulzr-edge.
        purge (Literal['1'] | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | RemoveGatewayAddonResponse202
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            name=name,
            client=client,
            purge=purge,
            x_active_org=x_active_org,
        )
    ).parsed
