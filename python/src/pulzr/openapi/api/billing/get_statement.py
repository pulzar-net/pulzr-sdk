from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.statement import Statement
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    sub_org: str | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["subOrg"] = sub_org

    params["year"] = year

    params["month"] = month

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/billing/statement",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Statement | None:
    if response.status_code == 200:
        response_200 = Statement.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | Statement]:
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
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Statement]:
    """A month's charges

     Metered usage priced against the plan, as line items that sum to `total`. Money is a decimal string.
    Each organization is priced on its own plan. A parent's statement adds each sub-org's usage and
    charges in `subOrgs` and everything added up in `grandTotal`, for its admins to read; each sub-org
    is invoiced on its own. `subOrg` reads one sub-org's statement.

    Args:
        sub_org (str | Unset):
        year (int | Unset):
        month (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Statement]
    """

    kwargs = _get_kwargs(
        sub_org=sub_org,
        year=year,
        month=month,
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
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | Statement | None:
    """A month's charges

     Metered usage priced against the plan, as line items that sum to `total`. Money is a decimal string.
    Each organization is priced on its own plan. A parent's statement adds each sub-org's usage and
    charges in `subOrgs` and everything added up in `grandTotal`, for its admins to read; each sub-org
    is invoiced on its own. `subOrg` reads one sub-org's statement.

    Args:
        sub_org (str | Unset):
        year (int | Unset):
        month (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Statement
    """

    return sync_detailed(
        client=client,
        sub_org=sub_org,
        year=year,
        month=month,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    sub_org: str | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Statement]:
    """A month's charges

     Metered usage priced against the plan, as line items that sum to `total`. Money is a decimal string.
    Each organization is priced on its own plan. A parent's statement adds each sub-org's usage and
    charges in `subOrgs` and everything added up in `grandTotal`, for its admins to read; each sub-org
    is invoiced on its own. `subOrg` reads one sub-org's statement.

    Args:
        sub_org (str | Unset):
        year (int | Unset):
        month (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Statement]
    """

    kwargs = _get_kwargs(
        sub_org=sub_org,
        year=year,
        month=month,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    sub_org: str | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | Statement | None:
    """A month's charges

     Metered usage priced against the plan, as line items that sum to `total`. Money is a decimal string.
    Each organization is priced on its own plan. A parent's statement adds each sub-org's usage and
    charges in `subOrgs` and everything added up in `grandTotal`, for its admins to read; each sub-org
    is invoiced on its own. `subOrg` reads one sub-org's statement.

    Args:
        sub_org (str | Unset):
        year (int | Unset):
        month (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Statement
    """

    return (
        await asyncio_detailed(
            client=client,
            sub_org=sub_org,
            year=year,
            month=month,
            x_active_org=x_active_org,
        )
    ).parsed
