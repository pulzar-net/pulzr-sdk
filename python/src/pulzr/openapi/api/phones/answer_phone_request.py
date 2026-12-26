from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.answer_phone_request_request import AnswerPhoneRequestRequest
from ...models.answer_phone_request_response import AnswerPhoneRequestResponse
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...types import Response


def _get_kwargs(
    request_id: UUID,
    *,
    body: AnswerPhoneRequestRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/phone-requests/{request_id}/answer".format(
            request_id=quote(str(request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AnswerPhoneRequestResponse | Error | QuotaError | None:
    if response.status_code == 200:
        response_200 = AnswerPhoneRequestResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AnswerPhoneRequestResponse | Error | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    request_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AnswerPhoneRequestRequest,
) -> Response[AnswerPhoneRequestResponse | Error | QuotaError]:
    """Answer a phone request

     The Pulzar app. An `approve` answer carries `signature`: base64 DER ECDSA P-256
    SHA-256 by the phone's key over `pulzar-approve\\n<id>\\n<decision>\\n<number>`.

    Args:
        request_id (UUID):
        body (AnswerPhoneRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnswerPhoneRequestResponse | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    request_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AnswerPhoneRequestRequest,
) -> AnswerPhoneRequestResponse | Error | QuotaError | None:
    """Answer a phone request

     The Pulzar app. An `approve` answer carries `signature`: base64 DER ECDSA P-256
    SHA-256 by the phone's key over `pulzar-approve\\n<id>\\n<decision>\\n<number>`.

    Args:
        request_id (UUID):
        body (AnswerPhoneRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnswerPhoneRequestResponse | Error | QuotaError
    """

    return sync_detailed(
        request_id=request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    request_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AnswerPhoneRequestRequest,
) -> Response[AnswerPhoneRequestResponse | Error | QuotaError]:
    """Answer a phone request

     The Pulzar app. An `approve` answer carries `signature`: base64 DER ECDSA P-256
    SHA-256 by the phone's key over `pulzar-approve\\n<id>\\n<decision>\\n<number>`.

    Args:
        request_id (UUID):
        body (AnswerPhoneRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnswerPhoneRequestResponse | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    request_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AnswerPhoneRequestRequest,
) -> AnswerPhoneRequestResponse | Error | QuotaError | None:
    """Answer a phone request

     The Pulzar app. An `approve` answer carries `signature`: base64 DER ECDSA P-256
    SHA-256 by the phone's key over `pulzar-approve\\n<id>\\n<decision>\\n<number>`.

    Args:
        request_id (UUID):
        body (AnswerPhoneRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnswerPhoneRequestResponse | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            request_id=request_id,
            client=client,
            body=body,
        )
    ).parsed
