from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.deleted import Deleted
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    image_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/firmware/images/{image_id}".format(
            image_id=quote(str(image_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Deleted | Error | QuotaError | None:
    if response.status_code == 200:
        response_200 = Deleted.from_dict(response.json())

        return response_200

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Deleted | Error | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Deleted | Error | QuotaError]:
    """Delete or withdraw an image

     Org admin of the organization that owns the image. An image no deployment used is deleted; one a
    deployment used (here or in an organization its type is granted to) is withdrawn instead, kept as
    that deployment's record.

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Deleted | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Deleted | Error | QuotaError | None:
    """Delete or withdraw an image

     Org admin of the organization that owns the image. An image no deployment used is deleted; one a
    deployment used (here or in an organization its type is granted to) is withdrawn instead, kept as
    that deployment's record.

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Deleted | Error | QuotaError
    """

    return sync_detailed(
        image_id=image_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Deleted | Error | QuotaError]:
    """Delete or withdraw an image

     Org admin of the organization that owns the image. An image no deployment used is deleted; one a
    deployment used (here or in an organization its type is granted to) is withdrawn instead, kept as
    that deployment's record.

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Deleted | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Deleted | Error | QuotaError | None:
    """Delete or withdraw an image

     Org admin of the organization that owns the image. An image no deployment used is deleted; one a
    deployment used (here or in an organization its type is granted to) is withdrawn instead, kept as
    that deployment's record.

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Deleted | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            image_id=image_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
