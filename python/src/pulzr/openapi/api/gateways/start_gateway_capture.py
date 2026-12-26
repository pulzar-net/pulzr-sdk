from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.capture_request import CaptureRequest
from ...models.start_gateway_capture_response_201 import StartGatewayCaptureResponse201
from ...types import Response


def _get_kwargs(
    gateway_id: str,
    *,
    body: CaptureRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/{gateway_id}/captures".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | StartGatewayCaptureResponse201 | None:
    if response.status_code == 201:
        response_201 = StartGatewayCaptureResponse201.from_dict(response.json())

        return response_201

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | StartGatewayCaptureResponse201]:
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
    body: CaptureRequest,
) -> Response[Any | StartGatewayCaptureResponse201]:
    """Start a capture

     tcpdump on one of the gateway's interfaces, in the background. Kept in the gateway's memory until
    ten minutes after it ends, then deleted. One at a time.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CaptureRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | StartGatewayCaptureResponse201]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CaptureRequest,
) -> Any | StartGatewayCaptureResponse201 | None:
    """Start a capture

     tcpdump on one of the gateway's interfaces, in the background. Kept in the gateway's memory until
    ten minutes after it ends, then deleted. One at a time.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CaptureRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | StartGatewayCaptureResponse201
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CaptureRequest,
) -> Response[Any | StartGatewayCaptureResponse201]:
    """Start a capture

     tcpdump on one of the gateway's interfaces, in the background. Kept in the gateway's memory until
    ten minutes after it ends, then deleted. One at a time.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CaptureRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | StartGatewayCaptureResponse201]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CaptureRequest,
) -> Any | StartGatewayCaptureResponse201 | None:
    """Start a capture

     tcpdump on one of the gateway's interfaces, in the background. Kept in the gateway's memory until
    ten minutes after it ends, then deleted. One at a time.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CaptureRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | StartGatewayCaptureResponse201
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            body=body,
        )
    ).parsed
