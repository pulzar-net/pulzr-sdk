from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.accept_onboarding_decoder_request import AcceptOnboardingDecoderRequest
from ...models.error import Error
from ...models.onboarding_session import OnboardingSession
from ...types import UNSET, Response, Unset


def _get_kwargs(
    session_id: UUID,
    *,
    body: AcceptOnboardingDecoderRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/onboarding/sessions/{session_id}/accept".format(
            session_id=quote(str(session_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | OnboardingSession | None:
    if response.status_code == 200:
        response_200 = OnboardingSession.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | OnboardingSession]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptOnboardingDecoderRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | OnboardingSession]:
    """Accept the decoder and deploy it

     Org admin. Only a `ready` session. Creates or reuses the device type, commits the codec, attaches
    the
    datasheet, creates a device profile in this organization's tenant (LoRaWAN) and deploys. On success
    the
    session is `registering`. On any failure it goes back to `ready` with `failure` set, and accepting
    again is a retry.

    `lorawan` overrides the identified profile settings; `fieldSchema` changes only `quantity` and
    `channel` of fields the decoder emits.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.
        body (AcceptOnboardingDecoderRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OnboardingSession]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptOnboardingDecoderRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | OnboardingSession | None:
    """Accept the decoder and deploy it

     Org admin. Only a `ready` session. Creates or reuses the device type, commits the codec, attaches
    the
    datasheet, creates a device profile in this organization's tenant (LoRaWAN) and deploys. On success
    the
    session is `registering`. On any failure it goes back to `ready` with `failure` set, and accepting
    again is a retry.

    `lorawan` overrides the identified profile settings; `fieldSchema` changes only `quantity` and
    `channel` of fields the decoder emits.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.
        body (AcceptOnboardingDecoderRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OnboardingSession
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptOnboardingDecoderRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | OnboardingSession]:
    """Accept the decoder and deploy it

     Org admin. Only a `ready` session. Creates or reuses the device type, commits the codec, attaches
    the
    datasheet, creates a device profile in this organization's tenant (LoRaWAN) and deploys. On success
    the
    session is `registering`. On any failure it goes back to `ready` with `failure` set, and accepting
    again is a retry.

    `lorawan` overrides the identified profile settings; `fieldSchema` changes only `quantity` and
    `channel` of fields the decoder emits.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.
        body (AcceptOnboardingDecoderRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OnboardingSession]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptOnboardingDecoderRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | OnboardingSession | None:
    """Accept the decoder and deploy it

     Org admin. Only a `ready` session. Creates or reuses the device type, commits the codec, attaches
    the
    datasheet, creates a device profile in this organization's tenant (LoRaWAN) and deploys. On success
    the
    session is `registering`. On any failure it goes back to `ready` with `failure` set, and accepting
    again is a retry.

    `lorawan` overrides the identified profile settings; `fieldSchema` changes only `quantity` and
    `channel` of fields the decoder emits.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.
        body (AcceptOnboardingDecoderRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OnboardingSession
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
