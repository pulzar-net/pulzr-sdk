from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.billing_redirect import BillingRedirect
from ...models.error import Error
from ...models.start_checkout_request import StartCheckoutRequest
from ...models.start_checkout_response_409 import StartCheckoutResponse409
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: StartCheckoutRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/billing/checkout",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BillingRedirect | Error | StartCheckoutResponse409 | None:
    if response.status_code == 200:
        response_200 = BillingRedirect.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = StartCheckoutResponse409.from_dict(response.json())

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
) -> Response[BillingRedirect | Error | StartCheckoutResponse409]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StartCheckoutRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[BillingRedirect | Error | StartCheckoutResponse409]:
    """Start a Stripe Checkout for a plan

     Org admin, signed in. Not available to API keys: the answer is a URL that acts on the organization's
    card
    for whoever opens it. Open `url` in a browser. An organization already paying changes plan in the
    portal
    (409 with `portal` true); one invoiced directly cannot check out (409).

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (StartCheckoutRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingRedirect | Error | StartCheckoutResponse409]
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
    body: StartCheckoutRequest,
    x_active_org: str | Unset = UNSET,
) -> BillingRedirect | Error | StartCheckoutResponse409 | None:
    """Start a Stripe Checkout for a plan

     Org admin, signed in. Not available to API keys: the answer is a URL that acts on the organization's
    card
    for whoever opens it. Open `url` in a browser. An organization already paying changes plan in the
    portal
    (409 with `portal` true); one invoiced directly cannot check out (409).

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (StartCheckoutRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingRedirect | Error | StartCheckoutResponse409
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StartCheckoutRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[BillingRedirect | Error | StartCheckoutResponse409]:
    """Start a Stripe Checkout for a plan

     Org admin, signed in. Not available to API keys: the answer is a URL that acts on the organization's
    card
    for whoever opens it. Open `url` in a browser. An organization already paying changes plan in the
    portal
    (409 with `portal` true); one invoiced directly cannot check out (409).

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (StartCheckoutRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingRedirect | Error | StartCheckoutResponse409]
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
    body: StartCheckoutRequest,
    x_active_org: str | Unset = UNSET,
) -> BillingRedirect | Error | StartCheckoutResponse409 | None:
    """Start a Stripe Checkout for a plan

     Org admin, signed in. Not available to API keys: the answer is a URL that acts on the organization's
    card
    for whoever opens it. Open `url` in a browser. An organization already paying changes plan in the
    portal
    (409 with `portal` true); one invoiced directly cannot check out (409).

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (StartCheckoutRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingRedirect | Error | StartCheckoutResponse409
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
