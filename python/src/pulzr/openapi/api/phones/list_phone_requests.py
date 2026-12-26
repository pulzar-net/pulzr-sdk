from http import HTTPStatus
from typing import Any, Literal

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_phone_requests_response_list_phone_requests_response_item import (
    ListPhoneRequestsResponseListPhoneRequestsResponseItem,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: Literal["pending"] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["status"] = status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/phone-requests",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for componentsschemas_list_phone_requests_response_item_data in _response_200:
            componentsschemas_list_phone_requests_response_item = (
                ListPhoneRequestsResponseListPhoneRequestsResponseItem.from_dict(
                    componentsschemas_list_phone_requests_response_item_data
                )
            )

            response_200.append(componentsschemas_list_phone_requests_response_item)

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: Literal["pending"] | Unset = UNSET,
) -> Response[Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem]]:
    """The caller's pending phone requests

     What the Pulzar app lists when it opens, with each payload opened.

    Args:
        status (Literal['pending'] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem]]
    """

    kwargs = _get_kwargs(
        status=status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    status: Literal["pending"] | Unset = UNSET,
) -> Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem] | None:
    """The caller's pending phone requests

     What the Pulzar app lists when it opens, with each payload opened.

    Args:
        status (Literal['pending'] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem]
    """

    return sync_detailed(
        client=client,
        status=status,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: Literal["pending"] | Unset = UNSET,
) -> Response[Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem]]:
    """The caller's pending phone requests

     What the Pulzar app lists when it opens, with each payload opened.

    Args:
        status (Literal['pending'] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem]]
    """

    kwargs = _get_kwargs(
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: Literal["pending"] | Unset = UNSET,
) -> Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem] | None:
    """The caller's pending phone requests

     What the Pulzar app lists when it opens, with each payload opened.

    Args:
        status (Literal['pending'] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[ListPhoneRequestsResponseListPhoneRequestsResponseItem]
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
        )
    ).parsed
