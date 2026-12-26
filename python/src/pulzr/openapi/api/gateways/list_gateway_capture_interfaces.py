from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_gateway_capture_interfaces_response_200 import (
    ListGatewayCaptureInterfacesResponse200,
)
from ...types import Response


def _get_kwargs(
    gateway_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gateway-ops/{gateway_id}/capture/interfaces".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ListGatewayCaptureInterfacesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListGatewayCaptureInterfacesResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 501:
        response_501 = cast(Any, None)
        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | ListGatewayCaptureInterfacesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | ListGatewayCaptureInterfacesResponse200]:
    """What a capture can run on

     A PulzrOS gateway's ports and interfaces, by their Linux names, and `any`. An org admin's, as every
    capture route is.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ListGatewayCaptureInterfacesResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | ListGatewayCaptureInterfacesResponse200 | None:
    """What a capture can run on

     A PulzrOS gateway's ports and interfaces, by their Linux names, and `any`. An org admin's, as every
    capture route is.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ListGatewayCaptureInterfacesResponse200
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | ListGatewayCaptureInterfacesResponse200]:
    """What a capture can run on

     A PulzrOS gateway's ports and interfaces, by their Linux names, and `any`. An org admin's, as every
    capture route is.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ListGatewayCaptureInterfacesResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | ListGatewayCaptureInterfacesResponse200 | None:
    """What a capture can run on

     A PulzrOS gateway's ports and interfaces, by their Linux names, and `any`. An org admin's, as every
    capture route is.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ListGatewayCaptureInterfacesResponse200
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
        )
    ).parsed
