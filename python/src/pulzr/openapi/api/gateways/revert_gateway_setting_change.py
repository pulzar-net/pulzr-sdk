from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.gateway_setting_change import GatewaySettingChange
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    change_id: int,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/{gateway_id}/settings/changes/{change_id}/revert".format(
            gateway_id=quote(str(gateway_id), safe=""),
            change_id=quote(str(change_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | GatewaySettingChange | None:
    if response.status_code == 200:
        response_200 = GatewaySettingChange.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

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
) -> Response[Any | Error | GatewaySettingChange]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    change_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | Error | GatewaySettingChange]:
    """Undo a network change while the gateway waits for it to be confirmed

     Org admin of the owner or Pulzr staff, as a person. Only a `confirming` change (a network change
    inside the gateway's rollback window) can be reverted. The gateway puts its previous configuration
    back and the change ends `rolled_back`, naming who reverted it.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        change_id (int):  Example: 12.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GatewaySettingChange]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        change_id=change_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    change_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | GatewaySettingChange | None:
    """Undo a network change while the gateway waits for it to be confirmed

     Org admin of the owner or Pulzr staff, as a person. Only a `confirming` change (a network change
    inside the gateway's rollback window) can be reverted. The gateway puts its previous configuration
    back and the change ends `rolled_back`, naming who reverted it.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        change_id (int):  Example: 12.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GatewaySettingChange
    """

    return sync_detailed(
        gateway_id=gateway_id,
        change_id=change_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    change_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | Error | GatewaySettingChange]:
    """Undo a network change while the gateway waits for it to be confirmed

     Org admin of the owner or Pulzr staff, as a person. Only a `confirming` change (a network change
    inside the gateway's rollback window) can be reverted. The gateway puts its previous configuration
    back and the change ends `rolled_back`, naming who reverted it.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        change_id (int):  Example: 12.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GatewaySettingChange]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        change_id=change_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    change_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | GatewaySettingChange | None:
    """Undo a network change while the gateway waits for it to be confirmed

     Org admin of the owner or Pulzr staff, as a person. Only a `confirming` change (a network change
    inside the gateway's rollback window) can be reverted. The gateway puts its previous configuration
    back and the change ends `rolled_back`, naming who reverted it.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        change_id (int):  Example: 12.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GatewaySettingChange
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            change_id=change_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
