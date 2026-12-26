from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_statements_response import ListStatementsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    sub_org: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["subOrg"] = sub_org

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/billing/statements",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListStatementsResponse | None:
    if response.status_code == 200:
        response_200 = ListStatementsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListStatementsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    sub_org: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListStatementsResponse]:
    """Closed months

     Every closed month of this organization, newest first, with the plan it was priced on, its total and
    the invoice it went on. An organization a reseller pays for sees its months without prices. `subOrg`
    reads a sub-org's.

    Args:
        sub_org (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListStatementsResponse]
    """

    kwargs = _get_kwargs(
        sub_org=sub_org,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    sub_org: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListStatementsResponse | None:
    """Closed months

     Every closed month of this organization, newest first, with the plan it was priced on, its total and
    the invoice it went on. An organization a reseller pays for sees its months without prices. `subOrg`
    reads a sub-org's.

    Args:
        sub_org (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListStatementsResponse
    """

    return sync_detailed(
        client=client,
        sub_org=sub_org,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    sub_org: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListStatementsResponse]:
    """Closed months

     Every closed month of this organization, newest first, with the plan it was priced on, its total and
    the invoice it went on. An organization a reseller pays for sees its months without prices. `subOrg`
    reads a sub-org's.

    Args:
        sub_org (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListStatementsResponse]
    """

    kwargs = _get_kwargs(
        sub_org=sub_org,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    sub_org: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListStatementsResponse | None:
    """Closed months

     Every closed month of this organization, newest first, with the plan it was priced on, its total and
    the invoice it went on. An organization a reseller pays for sees its months without prices. `subOrg`
    reads a sub-org's.

    Args:
        sub_org (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListStatementsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            sub_org=sub_org,
            x_active_org=x_active_org,
        )
    ).parsed
