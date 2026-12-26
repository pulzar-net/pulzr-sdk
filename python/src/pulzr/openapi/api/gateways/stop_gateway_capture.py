from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stop_gateway_capture_response_200 import StopGatewayCaptureResponse200
from ...types import Response


def _get_kwargs(
    gateway_id: str,
    capture_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/{gateway_id}/captures/{capture_id}/stop".format(
            gateway_id=quote(str(gateway_id), safe=""),
            capture_id=quote(str(capture_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> StopGatewayCaptureResponse200 | None:
    if response.status_code == 200:
        response_200 = StopGatewayCaptureResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[StopGatewayCaptureResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    capture_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[StopGatewayCaptureResponse200]:
    """Stop a capture

     Ends a capture before its limits do; a streamed one's stream then ends with what it caught.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        capture_id (str):  Example: 3f9a0c21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StopGatewayCaptureResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        capture_id=capture_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    capture_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> StopGatewayCaptureResponse200 | None:
    """Stop a capture

     Ends a capture before its limits do; a streamed one's stream then ends with what it caught.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        capture_id (str):  Example: 3f9a0c21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StopGatewayCaptureResponse200
    """

    return sync_detailed(
        gateway_id=gateway_id,
        capture_id=capture_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    capture_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[StopGatewayCaptureResponse200]:
    """Stop a capture

     Ends a capture before its limits do; a streamed one's stream then ends with what it caught.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        capture_id (str):  Example: 3f9a0c21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StopGatewayCaptureResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        capture_id=capture_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    capture_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> StopGatewayCaptureResponse200 | None:
    """Stop a capture

     Ends a capture before its limits do; a streamed one's stream then ends with what it caught.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        capture_id (str):  Example: 3f9a0c21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StopGatewayCaptureResponse200
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            capture_id=capture_id,
            client=client,
        )
    ).parsed
