from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_integration_deliveries_response import (
    ListIntegrationDeliveriesResponse,
)
from ...models.list_integration_deliveries_status import (
    ListIntegrationDeliveriesStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    integration_id: UUID,
    *,
    status: ListIntegrationDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/integrations/{integration_id}/deliveries".format(
            integration_id=quote(str(integration_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListIntegrationDeliveriesResponse | None:
    if response.status_code == 200:
        response_200 = ListIntegrationDeliveriesResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListIntegrationDeliveriesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    integration_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: ListIntegrationDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListIntegrationDeliveriesResponse]:
    """Deliveries of an integration

     Newest first. Headers are as sent, credentials masked; the body is rendered again from the event
    with today's settings. A batch's body is not shown; `events` says how many it carried. Up to 8
    attempts each, then `abandoned`.

    Args:
        integration_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        status (ListIntegrationDeliveriesStatus | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListIntegrationDeliveriesResponse]
    """

    kwargs = _get_kwargs(
        integration_id=integration_id,
        status=status,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    integration_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: ListIntegrationDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Error | ListIntegrationDeliveriesResponse | None:
    """Deliveries of an integration

     Newest first. Headers are as sent, credentials masked; the body is rendered again from the event
    with today's settings. A batch's body is not shown; `events` says how many it carried. Up to 8
    attempts each, then `abandoned`.

    Args:
        integration_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        status (ListIntegrationDeliveriesStatus | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListIntegrationDeliveriesResponse
    """

    return sync_detailed(
        integration_id=integration_id,
        client=client,
        status=status,
        limit=limit,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    integration_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: ListIntegrationDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListIntegrationDeliveriesResponse]:
    """Deliveries of an integration

     Newest first. Headers are as sent, credentials masked; the body is rendered again from the event
    with today's settings. A batch's body is not shown; `events` says how many it carried. Up to 8
    attempts each, then `abandoned`.

    Args:
        integration_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        status (ListIntegrationDeliveriesStatus | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListIntegrationDeliveriesResponse]
    """

    kwargs = _get_kwargs(
        integration_id=integration_id,
        status=status,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    integration_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: ListIntegrationDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Error | ListIntegrationDeliveriesResponse | None:
    """Deliveries of an integration

     Newest first. Headers are as sent, credentials masked; the body is rendered again from the event
    with today's settings. A batch's body is not shown; `events` says how many it carried. Up to 8
    attempts each, then `abandoned`.

    Args:
        integration_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        status (ListIntegrationDeliveriesStatus | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListIntegrationDeliveriesResponse
    """

    return (
        await asyncio_detailed(
            integration_id=integration_id,
            client=client,
            status=status,
            limit=limit,
            x_active_org=x_active_org,
        )
    ).parsed
