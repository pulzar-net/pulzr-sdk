from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.read_gateway_setting_area import (
    ReadGatewaySettingArea,
)
from ...models.read_gateway_setting_request import ReadGatewaySettingRequest
from ...models.read_gateway_setting_response_200 import ReadGatewaySettingResponse200
from ...models.read_gateway_setting_response_409 import ReadGatewaySettingResponse409
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    area: ReadGatewaySettingArea,
    *,
    body: ReadGatewaySettingRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/{gateway_id}/settings/{area}/read".format(
            gateway_id=quote(str(gateway_id), safe=""),
            area=quote(str(area), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409 | None:
    if response.status_code == 200:
        response_200 = ReadGatewaySettingResponse200.from_dict(response.json())

        return response_200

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
        response_409 = ReadGatewaySettingResponse409.from_dict(response.json())

        return response_409

    if response.status_code == 504:
        response_504 = cast(Any, None)
        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    area: ReadGatewaySettingArea,
    *,
    client: AuthenticatedClient | Client,
    body: ReadGatewaySettingRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[
    Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409
]:
    """Ask the gateway for one setting now

     Org admin of the owner. Costs a message each way, a few kilobytes at
    most. Refused with 409 and `cellular: true` when the gateway is
    reached over a SIM, unless the body says `overCellular: true`. An
    area read through the gateway's console is refused to an API key,
    because the gateway signs in as the person asking.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        area (ReadGatewaySettingArea):
        x_active_org (str | Unset):  Example: usc.
        body (ReadGatewaySettingRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        area=area,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    area: ReadGatewaySettingArea,
    *,
    client: AuthenticatedClient | Client,
    body: ReadGatewaySettingRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409 | None:
    """Ask the gateway for one setting now

     Org admin of the owner. Costs a message each way, a few kilobytes at
    most. Refused with 409 and `cellular: true` when the gateway is
    reached over a SIM, unless the body says `overCellular: true`. An
    area read through the gateway's console is refused to an API key,
    because the gateway signs in as the person asking.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        area (ReadGatewaySettingArea):
        x_active_org (str | Unset):  Example: usc.
        body (ReadGatewaySettingRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409
    """

    return sync_detailed(
        gateway_id=gateway_id,
        area=area,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    area: ReadGatewaySettingArea,
    *,
    client: AuthenticatedClient | Client,
    body: ReadGatewaySettingRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[
    Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409
]:
    """Ask the gateway for one setting now

     Org admin of the owner. Costs a message each way, a few kilobytes at
    most. Refused with 409 and `cellular: true` when the gateway is
    reached over a SIM, unless the body says `overCellular: true`. An
    area read through the gateway's console is refused to an API key,
    because the gateway signs in as the person asking.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        area (ReadGatewaySettingArea):
        x_active_org (str | Unset):  Example: usc.
        body (ReadGatewaySettingRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        area=area,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    area: ReadGatewaySettingArea,
    *,
    client: AuthenticatedClient | Client,
    body: ReadGatewaySettingRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409 | None:
    """Ask the gateway for one setting now

     Org admin of the owner. Costs a message each way, a few kilobytes at
    most. Refused with 409 and `cellular: true` when the gateway is
    reached over a SIM, unless the body says `overCellular: true`. An
    area read through the gateway's console is refused to an API key,
    because the gateway signs in as the person asking.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        area (ReadGatewaySettingArea):
        x_active_org (str | Unset):  Example: usc.
        body (ReadGatewaySettingRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ReadGatewaySettingResponse200 | ReadGatewaySettingResponse409
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            area=area,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
