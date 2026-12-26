from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.enqueue_multicast_downlink_request import EnqueueMulticastDownlinkRequest
from ...models.enqueue_multicast_downlink_response import (
    EnqueueMulticastDownlinkResponse,
)
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    group_id: UUID,
    *,
    body: EnqueueMulticastDownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/multicast-groups/{group_id}/queue".format(
            group_id=quote(str(group_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnqueueMulticastDownlinkResponse | Error | None:
    if response.status_code == 201:
        response_201 = EnqueueMulticastDownlinkResponse.from_dict(response.json())

        return response_201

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
) -> Response[EnqueueMulticastDownlinkResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: EnqueueMulticastDownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[EnqueueMulticastDownlinkResponse | Error]:
    """Send one downlink to every member

     The application's owner, or an org admin; a key's owner must be one.
    `fPort` 1 to 223 and base64 `data`, no larger than the group's data rate carries. There is no
    `object`: a group has no codec.

    Args:
        group_id (UUID):  Example: aaaaaaaa-0000-4000-8000-000000000001.
        x_active_org (str | Unset):  Example: usc.
        body (EnqueueMulticastDownlinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnqueueMulticastDownlinkResponse | Error]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: EnqueueMulticastDownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> EnqueueMulticastDownlinkResponse | Error | None:
    """Send one downlink to every member

     The application's owner, or an org admin; a key's owner must be one.
    `fPort` 1 to 223 and base64 `data`, no larger than the group's data rate carries. There is no
    `object`: a group has no codec.

    Args:
        group_id (UUID):  Example: aaaaaaaa-0000-4000-8000-000000000001.
        x_active_org (str | Unset):  Example: usc.
        body (EnqueueMulticastDownlinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnqueueMulticastDownlinkResponse | Error
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: EnqueueMulticastDownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[EnqueueMulticastDownlinkResponse | Error]:
    """Send one downlink to every member

     The application's owner, or an org admin; a key's owner must be one.
    `fPort` 1 to 223 and base64 `data`, no larger than the group's data rate carries. There is no
    `object`: a group has no codec.

    Args:
        group_id (UUID):  Example: aaaaaaaa-0000-4000-8000-000000000001.
        x_active_org (str | Unset):  Example: usc.
        body (EnqueueMulticastDownlinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnqueueMulticastDownlinkResponse | Error]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: EnqueueMulticastDownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> EnqueueMulticastDownlinkResponse | Error | None:
    """Send one downlink to every member

     The application's owner, or an org admin; a key's owner must be one.
    `fPort` 1 to 223 and base64 `data`, no larger than the group's data rate carries. There is no
    `object`: a group has no codec.

    Args:
        group_id (UUID):  Example: aaaaaaaa-0000-4000-8000-000000000001.
        x_active_org (str | Unset):  Example: usc.
        body (EnqueueMulticastDownlinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnqueueMulticastDownlinkResponse | Error
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
