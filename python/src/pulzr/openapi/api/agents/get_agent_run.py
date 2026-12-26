from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.run_detail import RunDetail
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/runs/{run_id}".format(
            run_id=quote(str(run_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | RunDetail | None:
    if response.status_code == 200:
        response_200 = RunDetail.from_dict(response.json())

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
) -> Response[Error | RunDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RunDetail]:
    """A background run's transcript

     Org admin: an approved call's result (a secret, invoices) is in the transcript. Members see that a
    run
    happened in the agent's run list. The assistant's runs are read through their conversation (404
    here).

    Args:
        run_id (UUID):  Example: 9e1b3d5f-7a2c-4e6b-8d0f-2b4d6f8a0c1e.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RunDetail]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | RunDetail | None:
    """A background run's transcript

     Org admin: an approved call's result (a secret, invoices) is in the transcript. Members see that a
    run
    happened in the agent's run list. The assistant's runs are read through their conversation (404
    here).

    Args:
        run_id (UUID):  Example: 9e1b3d5f-7a2c-4e6b-8d0f-2b4d6f8a0c1e.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RunDetail
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RunDetail]:
    """A background run's transcript

     Org admin: an approved call's result (a secret, invoices) is in the transcript. Members see that a
    run
    happened in the agent's run list. The assistant's runs are read through their conversation (404
    here).

    Args:
        run_id (UUID):  Example: 9e1b3d5f-7a2c-4e6b-8d0f-2b4d6f8a0c1e.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RunDetail]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | RunDetail | None:
    """A background run's transcript

     Org admin: an approved call's result (a secret, invoices) is in the transcript. Members see that a
    run
    happened in the agent's run list. The assistant's runs are read through their conversation (404
    here).

    Args:
        run_id (UUID):  Example: 9e1b3d5f-7a2c-4e6b-8d0f-2b4d6f8a0c1e.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RunDetail
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
