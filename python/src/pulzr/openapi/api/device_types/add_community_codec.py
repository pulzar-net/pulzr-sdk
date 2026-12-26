from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_community_codec_response_201 import AddCommunityCodecResponse201
from ...models.community_codec_added import CommunityCodecAdded
from ...types import UNSET, Response, Unset


def _get_kwargs(
    listing_id: str,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/community-codecs/{listing_id}/add".format(
            listing_id=quote(str(listing_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AddCommunityCodecResponse201 | Any | CommunityCodecAdded | None:
    if response.status_code == 200:
        response_200 = CommunityCodecAdded.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = AddCommunityCodecResponse201.from_dict(response.json())

        return response_201

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 422:
        response_422 = cast(Any, None)
        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AddCommunityCodecResponse201 | Any | CommunityCodecAdded]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    listing_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[AddCommunityCodecResponse201 | Any | CommunityCodecAdded]:
    """Add a community codec as a device type

     An IP device type from a listing's package at its commit, its libraries bundled and its examples run
    in Pulzr's codec runtime first, then deployed. 200 with the type this organization already has for
    the listing.

    Args:
        listing_id (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddCommunityCodecResponse201 | Any | CommunityCodecAdded]
    """

    kwargs = _get_kwargs(
        listing_id=listing_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    listing_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> AddCommunityCodecResponse201 | Any | CommunityCodecAdded | None:
    """Add a community codec as a device type

     An IP device type from a listing's package at its commit, its libraries bundled and its examples run
    in Pulzr's codec runtime first, then deployed. 200 with the type this organization already has for
    the listing.

    Args:
        listing_id (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddCommunityCodecResponse201 | Any | CommunityCodecAdded
    """

    return sync_detailed(
        listing_id=listing_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    listing_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[AddCommunityCodecResponse201 | Any | CommunityCodecAdded]:
    """Add a community codec as a device type

     An IP device type from a listing's package at its commit, its libraries bundled and its examples run
    in Pulzr's codec runtime first, then deployed. 200 with the type this organization already has for
    the listing.

    Args:
        listing_id (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddCommunityCodecResponse201 | Any | CommunityCodecAdded]
    """

    kwargs = _get_kwargs(
        listing_id=listing_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    listing_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> AddCommunityCodecResponse201 | Any | CommunityCodecAdded | None:
    """Add a community codec as a device type

     An IP device type from a listing's package at its commit, its libraries bundled and its examples run
    in Pulzr's codec runtime first, then deployed. 200 with the type this organization already has for
    the listing.

    Args:
        listing_id (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddCommunityCodecResponse201 | Any | CommunityCodecAdded
    """

    return (
        await asyncio_detailed(
            listing_id=listing_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
