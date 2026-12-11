from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.http_status_400_error_object import HTTPStatus400ErrorObject
from ...models.http_status_401_error_object import HTTPStatus401ErrorObject
from ...models.http_status_403_error_object import HTTPStatus403ErrorObject
from ...models.http_status_429_error_object import HTTPStatus429ErrorObject
from ...models.http_status_500_error_object import HTTPStatus500ErrorObject
from ...models.token_unlock_allocations_response_model import TokenUnlockAllocationsResponseModel
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["crypto_id"] = crypto_id

    params["crypto_slug"] = crypto_slug

    params["symbol"] = symbol

    params["skip_invalid"] = skip_invalid


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v5/cryptocurrency/token-unlocks/allocations",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel | None:
    if response.status_code == 200:
        response_200 = TokenUnlockAllocationsResponseModel.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = HTTPStatus400ErrorObject.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = HTTPStatus401ErrorObject.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = HTTPStatus403ErrorObject.from_dict(response.json())



        return response_403

    if response.status_code == 429:
        response_429 = HTTPStatus429ErrorObject.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = HTTPStatus500ErrorObject.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel]:
    """ Token Unlock Allocations

     Returns how each cryptocurrency's supply is split between its allocations, for example Investors,
    Team or Treasury, and how much of each allocation has unlocked so far. This is the **Allocation**
    chart on a coin page's Token Unlocks tab. Coins are returned in the order you requested and
    allocations in the project's own order. You can pass up to 100 identifiers per request.

    `total_percentage` and `unlocked_percentage` are percentage points of the coin's max supply, so they
    match the project's published tokenomics. `unlock_progress` is the exception: it is the share of the
    allocation's own total that has unlocked, so `100` means the allocation is fully vested. Allocation
    names are the project's own labels and are not normalised across projects. The totals always count
    every unlock, small ones included.

    This endpoint returns no prices, so it takes no `convert` or `convert_id`. For the next unlock and
    its value, use [/v5/cryptocurrency/token-unlocks/latest](/pro-api-reference/cryptocurrency#token-
    unlocks-latest).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster. `schedule_last_updated` shows when
    CoinMarketCap last updated a coin's unlock schedule.
    **Plan credit use:** 1 call credit per 100 cryptocurrencies returned (rounded up).
    **CMC equivalent page:** the Allocation chart on a coin page's Token Unlocks tab, e.g. [coinmarketca
    p.com/currencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_unloc
    ks)

    Args:
        crypto_id (str | Unset):  Example: 11841,20947.
        crypto_slug (str | Unset):  Example: arbitrum,sui.
        symbol (str | Unset):  Example: ARB,SUI.
        skip_invalid (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel | None:
    """ Token Unlock Allocations

     Returns how each cryptocurrency's supply is split between its allocations, for example Investors,
    Team or Treasury, and how much of each allocation has unlocked so far. This is the **Allocation**
    chart on a coin page's Token Unlocks tab. Coins are returned in the order you requested and
    allocations in the project's own order. You can pass up to 100 identifiers per request.

    `total_percentage` and `unlocked_percentage` are percentage points of the coin's max supply, so they
    match the project's published tokenomics. `unlock_progress` is the exception: it is the share of the
    allocation's own total that has unlocked, so `100` means the allocation is fully vested. Allocation
    names are the project's own labels and are not normalised across projects. The totals always count
    every unlock, small ones included.

    This endpoint returns no prices, so it takes no `convert` or `convert_id`. For the next unlock and
    its value, use [/v5/cryptocurrency/token-unlocks/latest](/pro-api-reference/cryptocurrency#token-
    unlocks-latest).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster. `schedule_last_updated` shows when
    CoinMarketCap last updated a coin's unlock schedule.
    **Plan credit use:** 1 call credit per 100 cryptocurrencies returned (rounded up).
    **CMC equivalent page:** the Allocation chart on a coin page's Token Unlocks tab, e.g. [coinmarketca
    p.com/currencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_unloc
    ks)

    Args:
        crypto_id (str | Unset):  Example: 11841,20947.
        crypto_slug (str | Unset):  Example: arbitrum,sui.
        symbol (str | Unset):  Example: ARB,SUI.
        skip_invalid (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel
     """


    return sync_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel]:
    """ Token Unlock Allocations

     Returns how each cryptocurrency's supply is split between its allocations, for example Investors,
    Team or Treasury, and how much of each allocation has unlocked so far. This is the **Allocation**
    chart on a coin page's Token Unlocks tab. Coins are returned in the order you requested and
    allocations in the project's own order. You can pass up to 100 identifiers per request.

    `total_percentage` and `unlocked_percentage` are percentage points of the coin's max supply, so they
    match the project's published tokenomics. `unlock_progress` is the exception: it is the share of the
    allocation's own total that has unlocked, so `100` means the allocation is fully vested. Allocation
    names are the project's own labels and are not normalised across projects. The totals always count
    every unlock, small ones included.

    This endpoint returns no prices, so it takes no `convert` or `convert_id`. For the next unlock and
    its value, use [/v5/cryptocurrency/token-unlocks/latest](/pro-api-reference/cryptocurrency#token-
    unlocks-latest).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster. `schedule_last_updated` shows when
    CoinMarketCap last updated a coin's unlock schedule.
    **Plan credit use:** 1 call credit per 100 cryptocurrencies returned (rounded up).
    **CMC equivalent page:** the Allocation chart on a coin page's Token Unlocks tab, e.g. [coinmarketca
    p.com/currencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_unloc
    ks)

    Args:
        crypto_id (str | Unset):  Example: 11841,20947.
        crypto_slug (str | Unset):  Example: arbitrum,sui.
        symbol (str | Unset):  Example: ARB,SUI.
        skip_invalid (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel | None:
    """ Token Unlock Allocations

     Returns how each cryptocurrency's supply is split between its allocations, for example Investors,
    Team or Treasury, and how much of each allocation has unlocked so far. This is the **Allocation**
    chart on a coin page's Token Unlocks tab. Coins are returned in the order you requested and
    allocations in the project's own order. You can pass up to 100 identifiers per request.

    `total_percentage` and `unlocked_percentage` are percentage points of the coin's max supply, so they
    match the project's published tokenomics. `unlock_progress` is the exception: it is the share of the
    allocation's own total that has unlocked, so `100` means the allocation is fully vested. Allocation
    names are the project's own labels and are not normalised across projects. The totals always count
    every unlock, small ones included.

    This endpoint returns no prices, so it takes no `convert` or `convert_id`. For the next unlock and
    its value, use [/v5/cryptocurrency/token-unlocks/latest](/pro-api-reference/cryptocurrency#token-
    unlocks-latest).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster. `schedule_last_updated` shows when
    CoinMarketCap last updated a coin's unlock schedule.
    **Plan credit use:** 1 call credit per 100 cryptocurrencies returned (rounded up).
    **CMC equivalent page:** the Allocation chart on a coin page's Token Unlocks tab, e.g. [coinmarketca
    p.com/currencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_unloc
    ks)

    Args:
        crypto_id (str | Unset):  Example: 11841,20947.
        crypto_slug (str | Unset):  Example: arbitrum,sui.
        symbol (str | Unset):  Example: ARB,SUI.
        skip_invalid (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockAllocationsResponseModel
     """


    return (await asyncio_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,

    )).parsed
