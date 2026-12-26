from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.read_gateway_capture_response_200 import ReadGatewayCaptureResponse200
from ...models.read_gateway_capture_view import (
    ReadGatewayCaptureView,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    capture_id: str,
    *,
    view: ReadGatewayCaptureView | Unset = UNSET,
    limit: int | Unset = UNSET,
    hex_: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view

    params["view"] = json_view

    params["limit"] = limit

    params["hex"] = hex_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gateway-ops/{gateway_id}/captures/{capture_id}".format(
            gateway_id=quote(str(gateway_id), safe=""),
            capture_id=quote(str(capture_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ReadGatewayCaptureResponse200 | None:
    if response.status_code == 200:
        response_200 = ReadGatewayCaptureResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | ReadGatewayCaptureResponse200]:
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
    view: ReadGatewayCaptureView | Unset = UNSET,
    limit: int | Unset = UNSET,
    hex_: bool | Unset = UNSET,
) -> Response[Any | ReadGatewayCaptureResponse200]:
    """A capture's summary or packets

     Its summary, or with `view=packets` its packets as tcpdump reads them, a line each (`hex=1` adds
    their bytes).

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        capture_id (str):  Example: 3f9a0c21.
        view (ReadGatewayCaptureView | Unset):
        limit (int | Unset):
        hex_ (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReadGatewayCaptureResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        capture_id=capture_id,
        view=view,
        limit=limit,
        hex_=hex_,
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
    view: ReadGatewayCaptureView | Unset = UNSET,
    limit: int | Unset = UNSET,
    hex_: bool | Unset = UNSET,
) -> Any | ReadGatewayCaptureResponse200 | None:
    """A capture's summary or packets

     Its summary, or with `view=packets` its packets as tcpdump reads them, a line each (`hex=1` adds
    their bytes).

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        capture_id (str):  Example: 3f9a0c21.
        view (ReadGatewayCaptureView | Unset):
        limit (int | Unset):
        hex_ (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReadGatewayCaptureResponse200
    """

    return sync_detailed(
        gateway_id=gateway_id,
        capture_id=capture_id,
        client=client,
        view=view,
        limit=limit,
        hex_=hex_,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    capture_id: str,
    *,
    client: AuthenticatedClient | Client,
    view: ReadGatewayCaptureView | Unset = UNSET,
    limit: int | Unset = UNSET,
    hex_: bool | Unset = UNSET,
) -> Response[Any | ReadGatewayCaptureResponse200]:
    """A capture's summary or packets

     Its summary, or with `view=packets` its packets as tcpdump reads them, a line each (`hex=1` adds
    their bytes).

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        capture_id (str):  Example: 3f9a0c21.
        view (ReadGatewayCaptureView | Unset):
        limit (int | Unset):
        hex_ (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReadGatewayCaptureResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        capture_id=capture_id,
        view=view,
        limit=limit,
        hex_=hex_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    capture_id: str,
    *,
    client: AuthenticatedClient | Client,
    view: ReadGatewayCaptureView | Unset = UNSET,
    limit: int | Unset = UNSET,
    hex_: bool | Unset = UNSET,
) -> Any | ReadGatewayCaptureResponse200 | None:
    """A capture's summary or packets

     Its summary, or with `view=packets` its packets as tcpdump reads them, a line each (`hex=1` adds
    their bytes).

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        capture_id (str):  Example: 3f9a0c21.
        view (ReadGatewayCaptureView | Unset):
        limit (int | Unset):
        hex_ (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReadGatewayCaptureResponse200
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            capture_id=capture_id,
            client=client,
            view=view,
            limit=limit,
            hex_=hex_,
        )
    ).parsed
