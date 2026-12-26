from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.run_sql_request import RunSqlRequest
from ...models.run_sql_response import RunSqlResponse
from ...models.run_sql_response_400 import RunSqlResponse400
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RunSqlRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/sql",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | RunSqlResponse | RunSqlResponse400 | None:
    if response.status_code == 200:
        response_200 = RunSqlResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RunSqlResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 408:
        response_408 = Error.from_dict(response.json())

        return response_408

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | RunSqlResponse | RunSqlResponse400]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RunSqlRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RunSqlResponse | RunSqlResponse400]:
    """Run a read-only SQL query over your own data

     One SELECT over the organization's sensor data, the tables `GET /api/v1/sql/schema` lists:
    `readings`, `readings_hourly`, `readings_daily`, `fields` and `uplinks`. Every table holds this
    organization's rows and, for a person, those of the sub-organizations it manages, each named by
    `org`; a key reads its own organization only, and one limited to some applications sees only theirs.
    Anything but a single SELECT is refused. 15 s at most; `limit` 1 to 10000, default 1000; `truncated`
    says there were more rows. At most 2 queries run at once per organization.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RunSqlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RunSqlResponse | RunSqlResponse400]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: RunSqlRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | RunSqlResponse | RunSqlResponse400 | None:
    """Run a read-only SQL query over your own data

     One SELECT over the organization's sensor data, the tables `GET /api/v1/sql/schema` lists:
    `readings`, `readings_hourly`, `readings_daily`, `fields` and `uplinks`. Every table holds this
    organization's rows and, for a person, those of the sub-organizations it manages, each named by
    `org`; a key reads its own organization only, and one limited to some applications sees only theirs.
    Anything but a single SELECT is refused. 15 s at most; `limit` 1 to 10000, default 1000; `truncated`
    says there were more rows. At most 2 queries run at once per organization.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RunSqlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RunSqlResponse | RunSqlResponse400
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RunSqlRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RunSqlResponse | RunSqlResponse400]:
    """Run a read-only SQL query over your own data

     One SELECT over the organization's sensor data, the tables `GET /api/v1/sql/schema` lists:
    `readings`, `readings_hourly`, `readings_daily`, `fields` and `uplinks`. Every table holds this
    organization's rows and, for a person, those of the sub-organizations it manages, each named by
    `org`; a key reads its own organization only, and one limited to some applications sees only theirs.
    Anything but a single SELECT is refused. 15 s at most; `limit` 1 to 10000, default 1000; `truncated`
    says there were more rows. At most 2 queries run at once per organization.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RunSqlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RunSqlResponse | RunSqlResponse400]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: RunSqlRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | RunSqlResponse | RunSqlResponse400 | None:
    """Run a read-only SQL query over your own data

     One SELECT over the organization's sensor data, the tables `GET /api/v1/sql/schema` lists:
    `readings`, `readings_hourly`, `readings_daily`, `fields` and `uplinks`. Every table holds this
    organization's rows and, for a person, those of the sub-organizations it manages, each named by
    `org`; a key reads its own organization only, and one limited to some applications sees only theirs.
    Anything but a single SELECT is refused. 15 s at most; `limit` 1 to 10000, default 1000; `truncated`
    says there were more rows. At most 2 queries run at once per organization.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RunSqlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RunSqlResponse | RunSqlResponse400
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
