from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.test_export_response import TestExportResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    export_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/exports/{export_id}/test".format(
            export_id=quote(str(export_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | TestExportResponse | None:
    if response.status_code == 200:
        response_200 = TestExportResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | TestExportResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | TestExportResponse]:
    """Test the connection

     Org admin, audited. Writes a marker object and deletes it. Answers 200 with `ok: false` and the
    store's error when it was refused.

    Args:
        export_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TestExportResponse]
    """

    kwargs = _get_kwargs(
        export_id=export_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | TestExportResponse | None:
    """Test the connection

     Org admin, audited. Writes a marker object and deletes it. Answers 200 with `ok: false` and the
    store's error when it was refused.

    Args:
        export_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TestExportResponse
    """

    return sync_detailed(
        export_id=export_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | TestExportResponse]:
    """Test the connection

     Org admin, audited. Writes a marker object and deletes it. Answers 200 with `ok: false` and the
    store's error when it was refused.

    Args:
        export_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TestExportResponse]
    """

    kwargs = _get_kwargs(
        export_id=export_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | TestExportResponse | None:
    """Test the connection

     Org admin, audited. Writes a marker object and deletes it. Answers 200 with `ok: false` and the
    store's error when it was refused.

    Args:
        export_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TestExportResponse
    """

    return (
        await asyncio_detailed(
            export_id=export_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
