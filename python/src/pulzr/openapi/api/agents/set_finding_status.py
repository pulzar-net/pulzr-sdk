from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.finding import Finding
from ...models.set_finding_status_request import SetFindingStatusRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    finding_id: UUID,
    *,
    body: SetFindingStatusRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agents/findings/{finding_id}".format(
            finding_id=quote(str(finding_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Finding | None:
    if response.status_code == 200:
        response_200 = Finding.from_dict(response.json())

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
) -> Response[Error | Finding]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    finding_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetFindingStatusRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Finding]:
    """Acknowledge, resolve or reopen a finding

    Args:
        finding_id (UUID):  Example: e8a0c2e4-6b8d-4f0a-9c2e-4b6d8f0a2c5e.
        x_active_org (str | Unset):  Example: usc.
        body (SetFindingStatusRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Finding]
    """

    kwargs = _get_kwargs(
        finding_id=finding_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    finding_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetFindingStatusRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | Finding | None:
    """Acknowledge, resolve or reopen a finding

    Args:
        finding_id (UUID):  Example: e8a0c2e4-6b8d-4f0a-9c2e-4b6d8f0a2c5e.
        x_active_org (str | Unset):  Example: usc.
        body (SetFindingStatusRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Finding
    """

    return sync_detailed(
        finding_id=finding_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    finding_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetFindingStatusRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Finding]:
    """Acknowledge, resolve or reopen a finding

    Args:
        finding_id (UUID):  Example: e8a0c2e4-6b8d-4f0a-9c2e-4b6d8f0a2c5e.
        x_active_org (str | Unset):  Example: usc.
        body (SetFindingStatusRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Finding]
    """

    kwargs = _get_kwargs(
        finding_id=finding_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    finding_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetFindingStatusRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | Finding | None:
    """Acknowledge, resolve or reopen a finding

    Args:
        finding_id (UUID):  Example: e8a0c2e4-6b8d-4f0a-9c2e-4b6d8f0a2c5e.
        x_active_org (str | Unset):  Example: usc.
        body (SetFindingStatusRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Finding
    """

    return (
        await asyncio_detailed(
            finding_id=finding_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
