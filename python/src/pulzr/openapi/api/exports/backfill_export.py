from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.backfill_export_request import BackfillExportRequest
from ...models.error import Error
from ...models.export import Export
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    export_id: UUID,
    *,
    body: BackfillExportRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/exports/{export_id}/backfill".format(
            export_id=quote(str(export_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Export | QuotaError | None:
    if response.status_code == 202:
        response_202 = Export.from_dict(response.json())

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
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | Export | QuotaError]:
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
    body: BackfillExportRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Export | QuotaError]:
    """Backfill a date range

     Org admin, audited. Rewrites every partition in [`from`, `to`), rounded outward to partition
    boundaries and capped at the cursor; later ones are the schedule's. Runs in the background, a few
    dozen partitions per run; `backfill` on the export shows where it is. One at a time: 409 while one
    is running. Overwrites, so it is safe to repeat.

    Args:
        export_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.
        body (BackfillExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Export | QuotaError]
    """

    kwargs = _get_kwargs(
        export_id=export_id,
        body=body,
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
    body: BackfillExportRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | Export | QuotaError | None:
    """Backfill a date range

     Org admin, audited. Rewrites every partition in [`from`, `to`), rounded outward to partition
    boundaries and capped at the cursor; later ones are the schedule's. Runs in the background, a few
    dozen partitions per run; `backfill` on the export shows where it is. One at a time: 409 while one
    is running. Overwrites, so it is safe to repeat.

    Args:
        export_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.
        body (BackfillExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Export | QuotaError
    """

    return sync_detailed(
        export_id=export_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BackfillExportRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Export | QuotaError]:
    """Backfill a date range

     Org admin, audited. Rewrites every partition in [`from`, `to`), rounded outward to partition
    boundaries and capped at the cursor; later ones are the schedule's. Runs in the background, a few
    dozen partitions per run; `backfill` on the export shows where it is. One at a time: 409 while one
    is running. Overwrites, so it is safe to repeat.

    Args:
        export_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.
        body (BackfillExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Export | QuotaError]
    """

    kwargs = _get_kwargs(
        export_id=export_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BackfillExportRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | Export | QuotaError | None:
    """Backfill a date range

     Org admin, audited. Rewrites every partition in [`from`, `to`), rounded outward to partition
    boundaries and capped at the cursor; later ones are the schedule's. Runs in the background, a few
    dozen partitions per run; `backfill` on the export shows where it is. One at a time: 409 while one
    is running. Overwrites, so it is safe to repeat.

    Args:
        export_id (UUID):  Example: 6f1d2c3b-4a5e-4f60-9b7a-8c9d0e1f2a3b.
        x_active_org (str | Unset):  Example: usc.
        body (BackfillExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Export | QuotaError
    """

    return (
        await asyncio_detailed(
            export_id=export_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
