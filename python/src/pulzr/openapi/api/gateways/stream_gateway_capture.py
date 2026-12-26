from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.capture_request import CaptureRequest
from ...types import Response


def _get_kwargs(
    gateway_id: str,
    *,
    body: CaptureRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/{gateway_id}/capture".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 409:
        return None

    if response.status_code == 501:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any]:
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
) -> Response[Any]:
    """Capture packets, streamed

     tcpdump on one of the gateway's interfaces, its pcap streamed back as it is written and deleted from
    the gateway when the stream ends. Nothing is stored. The capture's id is in `X-Pulzr-Capture`, for
    stopping it.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CaptureRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CaptureRequest,
) -> Response[Any]:
    """Capture packets, streamed

     tcpdump on one of the gateway's interfaces, its pcap streamed back as it is written and deleted from
    the gateway when the stream ends. Nothing is stored. The capture's id is in `X-Pulzr-Capture`, for
    stopping it.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CaptureRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
