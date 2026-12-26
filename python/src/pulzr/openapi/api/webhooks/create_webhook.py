from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_create import WebhookCreate
from ...models.webhook_endpoint_with_secret import WebhookEndpointWithSecret
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: WebhookCreate,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/webhooks",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | WebhookEndpointWithSecret | None:
    if response.status_code == 201:
        response_201 = WebhookEndpointWithSecret.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | WebhookEndpointWithSecret]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: WebhookCreate,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | WebhookEndpointWithSecret]:
    """Create a webhook endpoint

     Org admin. The response carries `secret` (`whsec_...`); it is shown this once. Verify deliveries
    with it.
    Deliveries are signed to the Standard Webhooks spec (`webhook-id`, `webhook-timestamp`, `webhook-
    signature: v1,<base64>`), so any Standard Webhooks library verifies them with the secret as it is.
    `Pulzr-Signature: t=<unix>,v1=<hex>`, HMAC-SHA256 of `<t>.<body>`, is sent alongside until
    2027-06-30.
    `applicationIds` narrows device events to those applications; empty means all.
    The URL must be HTTPS to a public host. At most 25 endpoints per organization (409).

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (WebhookCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookEndpointWithSecret]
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
    body: WebhookCreate,
    x_active_org: str | Unset = UNSET,
) -> Error | WebhookEndpointWithSecret | None:
    """Create a webhook endpoint

     Org admin. The response carries `secret` (`whsec_...`); it is shown this once. Verify deliveries
    with it.
    Deliveries are signed to the Standard Webhooks spec (`webhook-id`, `webhook-timestamp`, `webhook-
    signature: v1,<base64>`), so any Standard Webhooks library verifies them with the secret as it is.
    `Pulzr-Signature: t=<unix>,v1=<hex>`, HMAC-SHA256 of `<t>.<body>`, is sent alongside until
    2027-06-30.
    `applicationIds` narrows device events to those applications; empty means all.
    The URL must be HTTPS to a public host. At most 25 endpoints per organization (409).

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (WebhookCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookEndpointWithSecret
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: WebhookCreate,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | WebhookEndpointWithSecret]:
    """Create a webhook endpoint

     Org admin. The response carries `secret` (`whsec_...`); it is shown this once. Verify deliveries
    with it.
    Deliveries are signed to the Standard Webhooks spec (`webhook-id`, `webhook-timestamp`, `webhook-
    signature: v1,<base64>`), so any Standard Webhooks library verifies them with the secret as it is.
    `Pulzr-Signature: t=<unix>,v1=<hex>`, HMAC-SHA256 of `<t>.<body>`, is sent alongside until
    2027-06-30.
    `applicationIds` narrows device events to those applications; empty means all.
    The URL must be HTTPS to a public host. At most 25 endpoints per organization (409).

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (WebhookCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookEndpointWithSecret]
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
    body: WebhookCreate,
    x_active_org: str | Unset = UNSET,
) -> Error | WebhookEndpointWithSecret | None:
    """Create a webhook endpoint

     Org admin. The response carries `secret` (`whsec_...`); it is shown this once. Verify deliveries
    with it.
    Deliveries are signed to the Standard Webhooks spec (`webhook-id`, `webhook-timestamp`, `webhook-
    signature: v1,<base64>`), so any Standard Webhooks library verifies them with the secret as it is.
    `Pulzr-Signature: t=<unix>,v1=<hex>`, HMAC-SHA256 of `<t>.<body>`, is sent alongside until
    2027-06-30.
    `applicationIds` narrows device events to those applications; empty means all.
    The URL must be HTTPS to a public host. At most 25 endpoints per organization (409).

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (WebhookCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookEndpointWithSecret
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
