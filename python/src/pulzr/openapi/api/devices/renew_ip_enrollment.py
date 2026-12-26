from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_enrollment import DeviceEnrollment
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    enrollment_id: int,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/ip-devices/enrollments/{enrollment_id}/code".format(
            enrollment_id=quote(str(enrollment_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceEnrollment | Error | None:
    if response.status_code == 201:
        response_201 = DeviceEnrollment.from_dict(response.json())

        return response_201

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
) -> Response[DeviceEnrollment | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    enrollment_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceEnrollment | Error]:
    """A new code for an enrollment nobody has used

     Lapsed or not: the same name, type and application, and the old code stops working. Shown once. `GET
    /api/v1/ip-devices?pending=all` lists codes that lapsed in the last week.

    Args:
        enrollment_id (int):  Example: 12.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceEnrollment | Error]
    """

    kwargs = _get_kwargs(
        enrollment_id=enrollment_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enrollment_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> DeviceEnrollment | Error | None:
    """A new code for an enrollment nobody has used

     Lapsed or not: the same name, type and application, and the old code stops working. Shown once. `GET
    /api/v1/ip-devices?pending=all` lists codes that lapsed in the last week.

    Args:
        enrollment_id (int):  Example: 12.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceEnrollment | Error
    """

    return sync_detailed(
        enrollment_id=enrollment_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    enrollment_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceEnrollment | Error]:
    """A new code for an enrollment nobody has used

     Lapsed or not: the same name, type and application, and the old code stops working. Shown once. `GET
    /api/v1/ip-devices?pending=all` lists codes that lapsed in the last week.

    Args:
        enrollment_id (int):  Example: 12.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceEnrollment | Error]
    """

    kwargs = _get_kwargs(
        enrollment_id=enrollment_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enrollment_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> DeviceEnrollment | Error | None:
    """A new code for an enrollment nobody has used

     Lapsed or not: the same name, type and application, and the old code stops working. Shown once. `GET
    /api/v1/ip-devices?pending=all` lists codes that lapsed in the last week.

    Args:
        enrollment_id (int):  Example: 12.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceEnrollment | Error
    """

    return (
        await asyncio_detailed(
            enrollment_id=enrollment_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
