from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dashboard_validation import DashboardValidation
from ...models.error import Error
from ...models.validate_dashboard_request import ValidateDashboardRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ValidateDashboardRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/dashboards/validate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DashboardValidation | Error | None:
    if response.status_code == 200:
        response_200 = DashboardValidation.from_dict(response.json())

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
) -> Response[DashboardValidation | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ValidateDashboardRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DashboardValidation | Error]:
    """Check a dashboard spec

     Validates without saving. Reads only, so a `dashboards:read` key may call it. An invalid spec is a
    200 with `valid` false.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ValidateDashboardRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DashboardValidation | Error]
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
    body: ValidateDashboardRequest,
    x_active_org: str | Unset = UNSET,
) -> DashboardValidation | Error | None:
    """Check a dashboard spec

     Validates without saving. Reads only, so a `dashboards:read` key may call it. An invalid spec is a
    200 with `valid` false.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ValidateDashboardRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DashboardValidation | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ValidateDashboardRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DashboardValidation | Error]:
    """Check a dashboard spec

     Validates without saving. Reads only, so a `dashboards:read` key may call it. An invalid spec is a
    200 with `valid` false.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ValidateDashboardRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DashboardValidation | Error]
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
    body: ValidateDashboardRequest,
    x_active_org: str | Unset = UNSET,
) -> DashboardValidation | Error | None:
    """Check a dashboard spec

     Validates without saving. Reads only, so a `dashboards:read` key may call it. An invalid spec is a
    200 with `valid` false.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ValidateDashboardRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DashboardValidation | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
