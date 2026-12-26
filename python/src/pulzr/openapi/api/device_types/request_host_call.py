from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.request_host_call_request import RequestHostCallRequest
from ...models.request_host_call_response_201 import RequestHostCallResponse201
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RequestHostCallRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/codec-host-calls",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | RequestHostCallResponse201 | None:
    if response.status_code == 201:
        response_201 = RequestHostCallResponse201.from_dict(response.json())

        return response_201

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | RequestHostCallResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RequestHostCallRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | RequestHostCallResponse201]:
    """Ask for a codec host call

     Ask Pulzr for a call in the codec runtime's API that a device's codec needs (a key exchange, a
    cipher, inflate), with the standard it implements, the use case and test vectors. Pulzr answers
    planned, shipped (in a runtime version) or declined. At most ten open at once.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RequestHostCallRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RequestHostCallResponse201]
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
    body: RequestHostCallRequest,
    x_active_org: str | Unset = UNSET,
) -> Any | RequestHostCallResponse201 | None:
    """Ask for a codec host call

     Ask Pulzr for a call in the codec runtime's API that a device's codec needs (a key exchange, a
    cipher, inflate), with the standard it implements, the use case and test vectors. Pulzr answers
    planned, shipped (in a runtime version) or declined. At most ten open at once.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RequestHostCallRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RequestHostCallResponse201
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RequestHostCallRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | RequestHostCallResponse201]:
    """Ask for a codec host call

     Ask Pulzr for a call in the codec runtime's API that a device's codec needs (a key exchange, a
    cipher, inflate), with the standard it implements, the use case and test vectors. Pulzr answers
    planned, shipped (in a runtime version) or declined. At most ten open at once.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RequestHostCallRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RequestHostCallResponse201]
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
    body: RequestHostCallRequest,
    x_active_org: str | Unset = UNSET,
) -> Any | RequestHostCallResponse201 | None:
    """Ask for a codec host call

     Ask Pulzr for a call in the codec runtime's API that a device's codec needs (a key exchange, a
    cipher, inflate), with the standard it implements, the use case and test vectors. Pulzr answers
    planned, shipped (in a runtime version) or declined. At most ten open at once.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RequestHostCallRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RequestHostCallResponse201
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
