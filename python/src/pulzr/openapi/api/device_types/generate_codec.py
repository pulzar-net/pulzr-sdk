from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.codec_generate import CodecGenerate
from ...models.error import Error
from ...models.generated_codec import GeneratedCodec
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CodecGenerate,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/ai/codecs/generate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GeneratedCodec | None:
    if response.status_code == 200:
        response_200 = GeneratedCodec.from_dict(response.json())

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
) -> Response[Error | GeneratedCodec]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CodecGenerate,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GeneratedCodec]:
    """Draft a decoder from a datasheet

     Org admin. Returns a decoder, its field schema and test vectors; saves and deploys nothing. Run the
    vectors in the editor's sandbox before saving. `datasheet` is the payload documentation as text;
    for a PDF, start an onboarding session instead. Takes minutes.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CodecGenerate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GeneratedCodec]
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
    body: CodecGenerate,
    x_active_org: str | Unset = UNSET,
) -> Error | GeneratedCodec | None:
    """Draft a decoder from a datasheet

     Org admin. Returns a decoder, its field schema and test vectors; saves and deploys nothing. Run the
    vectors in the editor's sandbox before saving. `datasheet` is the payload documentation as text;
    for a PDF, start an onboarding session instead. Takes minutes.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CodecGenerate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GeneratedCodec
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CodecGenerate,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GeneratedCodec]:
    """Draft a decoder from a datasheet

     Org admin. Returns a decoder, its field schema and test vectors; saves and deploys nothing. Run the
    vectors in the editor's sandbox before saving. `datasheet` is the payload documentation as text;
    for a PDF, start an onboarding session instead. Takes minutes.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CodecGenerate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GeneratedCodec]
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
    body: CodecGenerate,
    x_active_org: str | Unset = UNSET,
) -> Error | GeneratedCodec | None:
    """Draft a decoder from a datasheet

     Org admin. Returns a decoder, its field schema and test vectors; saves and deploys nothing. Run the
    vectors in the editor's sandbox before saving. `datasheet` is the payload documentation as text;
    for a PDF, start an onboarding session instead. Takes minutes.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CodecGenerate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GeneratedCodec
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
