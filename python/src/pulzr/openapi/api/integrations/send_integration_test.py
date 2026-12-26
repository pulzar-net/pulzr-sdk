from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.send_integration_test_request import SendIntegrationTestRequest
from ...models.send_integration_test_response import SendIntegrationTestResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    integration_id: UUID,
    *,
    body: SendIntegrationTestRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/integrations/{integration_id}/test".format(
            integration_id=quote(str(integration_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SendIntegrationTestResponse | None:
    if response.status_code == 202:
        response_202 = SendIntegrationTestResponse.from_dict(response.json())

        return response_202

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
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SendIntegrationTestResponse]:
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
    body: SendIntegrationTestRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SendIntegrationTestResponse]:
    """Send a test delivery

     Org admin. Queues a synthetic `uplink.received` (one reading of each kind, `data.test` true) for
    this integration alone, sent within seconds by the path real events take. Not written to the event
    log. `devEui` sets the device it claims to be from, for a target that refuses unknown devices. The
    response shows the request as it will be rendered, credentials masked. The integration must be
    enabled (409).

    Args:
        integration_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.
        body (SendIntegrationTestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendIntegrationTestResponse]
    """

    kwargs = _get_kwargs(
        integration_id=integration_id,
        body=body,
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
    body: SendIntegrationTestRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | SendIntegrationTestResponse | None:
    """Send a test delivery

     Org admin. Queues a synthetic `uplink.received` (one reading of each kind, `data.test` true) for
    this integration alone, sent within seconds by the path real events take. Not written to the event
    log. `devEui` sets the device it claims to be from, for a target that refuses unknown devices. The
    response shows the request as it will be rendered, credentials masked. The integration must be
    enabled (409).

    Args:
        integration_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.
        body (SendIntegrationTestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendIntegrationTestResponse
    """

    return sync_detailed(
        integration_id=integration_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    integration_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SendIntegrationTestRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SendIntegrationTestResponse]:
    """Send a test delivery

     Org admin. Queues a synthetic `uplink.received` (one reading of each kind, `data.test` true) for
    this integration alone, sent within seconds by the path real events take. Not written to the event
    log. `devEui` sets the device it claims to be from, for a target that refuses unknown devices. The
    response shows the request as it will be rendered, credentials masked. The integration must be
    enabled (409).

    Args:
        integration_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.
        body (SendIntegrationTestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendIntegrationTestResponse]
    """

    kwargs = _get_kwargs(
        integration_id=integration_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    integration_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SendIntegrationTestRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | SendIntegrationTestResponse | None:
    """Send a test delivery

     Org admin. Queues a synthetic `uplink.received` (one reading of each kind, `data.test` true) for
    this integration alone, sent within seconds by the path real events take. Not written to the event
    log. `devEui` sets the device it claims to be from, for a target that refuses unknown devices. The
    response shows the request as it will be rendered, credentials masked. The integration must be
    enabled (409).

    Args:
        integration_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.
        body (SendIntegrationTestRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendIntegrationTestResponse
    """

    return (
        await asyncio_detailed(
            integration_id=integration_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
