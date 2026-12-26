from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.onboarding_session import OnboardingSession
from ...models.onboarding_start import OnboardingStart
from ...models.start_onboarding_session_request_form_data import (
    StartOnboardingSessionRequestFormData,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: OnboardingStart | StartOnboardingSessionRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/onboarding/sessions",
    }

    if isinstance(body, OnboardingStart):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, StartOnboardingSessionRequestFormData):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | OnboardingSession | None:
    if response.status_code == 202:
        response_202 = OnboardingSession.from_dict(response.json())

        return response_202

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 415:
        response_415 = Error.from_dict(response.json())

        return response_415

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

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
    *,
    client: AuthenticatedClient | Client,
    body: OnboardingStart | StartOnboardingSessionRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | OnboardingSession]:
    """Start onboarding a sensor

     Start from a catalog hit (`catalog`), or from a datasheet and/or a label photo. Returns at once in
    `identifying`; follow it with `GET .../sessions/{sessionId}` or `.../watch`.

    Generating a decoder (no `catalog`) is org admin. A catalog pick is not.
    At most 5 sessions per organization may be working at once (429).

    JSON or multipart. In JSON, `datasheetPdf` and `labelPhoto` are base64 (or `{data: <base64>}`);
    in multipart they are file parts (`datasheet` is accepted for the PDF) and `catalog` is a JSON
    string.
    Files are checked by their bytes: the datasheet must be a PDF, the photo PNG or JPEG, 20 MB each.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (OnboardingStart):
        body (StartOnboardingSessionRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OnboardingSession]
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
    body: OnboardingStart | StartOnboardingSessionRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | OnboardingSession | None:
    """Start onboarding a sensor

     Start from a catalog hit (`catalog`), or from a datasheet and/or a label photo. Returns at once in
    `identifying`; follow it with `GET .../sessions/{sessionId}` or `.../watch`.

    Generating a decoder (no `catalog`) is org admin. A catalog pick is not.
    At most 5 sessions per organization may be working at once (429).

    JSON or multipart. In JSON, `datasheetPdf` and `labelPhoto` are base64 (or `{data: <base64>}`);
    in multipart they are file parts (`datasheet` is accepted for the PDF) and `catalog` is a JSON
    string.
    Files are checked by their bytes: the datasheet must be a PDF, the photo PNG or JPEG, 20 MB each.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (OnboardingStart):
        body (StartOnboardingSessionRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OnboardingSession
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OnboardingStart | StartOnboardingSessionRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | OnboardingSession]:
    """Start onboarding a sensor

     Start from a catalog hit (`catalog`), or from a datasheet and/or a label photo. Returns at once in
    `identifying`; follow it with `GET .../sessions/{sessionId}` or `.../watch`.

    Generating a decoder (no `catalog`) is org admin. A catalog pick is not.
    At most 5 sessions per organization may be working at once (429).

    JSON or multipart. In JSON, `datasheetPdf` and `labelPhoto` are base64 (or `{data: <base64>}`);
    in multipart they are file parts (`datasheet` is accepted for the PDF) and `catalog` is a JSON
    string.
    Files are checked by their bytes: the datasheet must be a PDF, the photo PNG or JPEG, 20 MB each.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (OnboardingStart):
        body (StartOnboardingSessionRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OnboardingSession]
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
    body: OnboardingStart | StartOnboardingSessionRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | OnboardingSession | None:
    """Start onboarding a sensor

     Start from a catalog hit (`catalog`), or from a datasheet and/or a label photo. Returns at once in
    `identifying`; follow it with `GET .../sessions/{sessionId}` or `.../watch`.

    Generating a decoder (no `catalog`) is org admin. A catalog pick is not.
    At most 5 sessions per organization may be working at once (429).

    JSON or multipart. In JSON, `datasheetPdf` and `labelPhoto` are base64 (or `{data: <base64>}`);
    in multipart they are file parts (`datasheet` is accepted for the PDF) and `catalog` is a JSON
    string.
    Files are checked by their bytes: the datasheet must be a PDF, the photo PNG or JPEG, 20 MB each.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (OnboardingStart):
        body (StartOnboardingSessionRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OnboardingSession
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
