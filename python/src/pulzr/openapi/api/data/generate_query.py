from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.generate_query_request import GenerateQueryRequest
from ...models.generated_query import GeneratedQuery
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: GenerateQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/ai/queries/generate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GeneratedQuery | None:
    if response.status_code == 200:
        response_200 = GeneratedQuery.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GeneratedQuery]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GeneratedQuery]:
    """A question in words, as an explore query

     Returned, never run: load it, check it, then send it to
    `/api/v1/data/explore`. Uses only fields and devices this org has; a
    query naming anything else is 422 with the names in `details`. The
    answer's `from` is a window (`now-24h`); explore takes it as
    `timeRange.from`. Reads only; an API key needs `data:read`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (GenerateQueryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GeneratedQuery]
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
    body: GenerateQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GeneratedQuery | None:
    """A question in words, as an explore query

     Returned, never run: load it, check it, then send it to
    `/api/v1/data/explore`. Uses only fields and devices this org has; a
    query naming anything else is 422 with the names in `details`. The
    answer's `from` is a window (`now-24h`); explore takes it as
    `timeRange.from`. Reads only; an API key needs `data:read`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (GenerateQueryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GeneratedQuery
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GeneratedQuery]:
    """A question in words, as an explore query

     Returned, never run: load it, check it, then send it to
    `/api/v1/data/explore`. Uses only fields and devices this org has; a
    query naming anything else is 422 with the names in `details`. The
    answer's `from` is a window (`now-24h`); explore takes it as
    `timeRange.from`. Reads only; an API key needs `data:read`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (GenerateQueryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GeneratedQuery]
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
    body: GenerateQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GeneratedQuery | None:
    """A question in words, as an explore query

     Returned, never run: load it, check it, then send it to
    `/api/v1/data/explore`. Uses only fields and devices this org has; a
    query naming anything else is 422 with the names in `details`. The
    answer's `from` is a window (`now-24h`); explore takes it as
    `timeRange.from`. Reads only; an API key needs `data:read`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (GenerateQueryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GeneratedQuery
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
