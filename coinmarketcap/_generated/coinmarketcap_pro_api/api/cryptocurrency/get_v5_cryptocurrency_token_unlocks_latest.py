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
from ...models.token_unlocks_latest_response_model import TokenUnlocksLatestResponseModel
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,
    include_small_unlocks: bool | Unset = False,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["crypto_id"] = crypto_id

    params["crypto_slug"] = crypto_slug

    params["symbol"] = symbol

    params["skip_invalid"] = skip_invalid

    params["include_small_unlocks"] = include_small_unlocks

    params["convert"] = convert

    params["convert_id"] = convert_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v5/cryptocurrency/token-unlocks/latest",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel | None:
    if response.status_code == 200:
        response_200 = TokenUnlocksLatestResponseModel.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel]:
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
    include_small_unlocks: bool | Unset = False,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel]:
    """ Token Unlocks Latest

     Returns the current token unlock state of the cryptocurrencies you pass by `crypto_id`,
    `crypto_slug` or `symbol`: unlocked, locked and untracked supply, the unlocked market cap, the next
    unlock, and whether the project reported the schedule itself. This is the summary at the top of the
    **Token Unlocks** tab on a coin page. Each coin is the same object that [/v5/cryptocurrency/token-
    unlocks/list](/pro-api-reference/cryptocurrency#token-unlocks-list) returns, in the order you
    requested, without paging or sorting. Inactive coins are returned too. You can pass up to 100
    identifiers per request.

    By default `next_unlock` skips small unlocks: it is the coin's next unlock that isn't small, or
    `null` if there is none, for example after vesting has finished. Pass `include_small_unlocks=true`
    to get the very next unlock, small or not. This setting never leaves a coin out.

    Every `*_amount` field is a number of tokens, and every `*_percentage` field is percentage points of
    the coin's max supply. Prices and values are in `quotes[]`, one entry per convert currency.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster. `schedule_last_updated` shows when
    CoinMarketCap last updated a coin's unlock schedule.
    **Plan credit use:** 1 call credit per 100 cryptocurrencies returned (rounded up), plus 1 credit per
    `convert` / `convert_id` option beyond the first.
    **CMC equivalent page:** the summary on a coin page's Token Unlocks tab, e.g. [coinmarketcap.com/cur
    rencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_unlocks)

    Args:
        crypto_id (str | Unset):  Example: 11841,20947.
        crypto_slug (str | Unset):  Example: arbitrum,sui.
        symbol (str | Unset):  Example: ARB,SUI.
        skip_invalid (bool | Unset):  Default: False.
        include_small_unlocks (bool | Unset):  Default: False.
        convert (str | Unset):  Default: 'USD'. Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,
include_small_unlocks=include_small_unlocks,
convert=convert,
convert_id=convert_id,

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
    include_small_unlocks: bool | Unset = False,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel | None:
    """ Token Unlocks Latest

     Returns the current token unlock state of the cryptocurrencies you pass by `crypto_id`,
    `crypto_slug` or `symbol`: unlocked, locked and untracked supply, the unlocked market cap, the next
    unlock, and whether the project reported the schedule itself. This is the summary at the top of the
    **Token Unlocks** tab on a coin page. Each coin is the same object that [/v5/cryptocurrency/token-
    unlocks/list](/pro-api-reference/cryptocurrency#token-unlocks-list) returns, in the order you
    requested, without paging or sorting. Inactive coins are returned too. You can pass up to 100
    identifiers per request.

    By default `next_unlock` skips small unlocks: it is the coin's next unlock that isn't small, or
    `null` if there is none, for example after vesting has finished. Pass `include_small_unlocks=true`
    to get the very next unlock, small or not. This setting never leaves a coin out.

    Every `*_amount` field is a number of tokens, and every `*_percentage` field is percentage points of
    the coin's max supply. Prices and values are in `quotes[]`, one entry per convert currency.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster. `schedule_last_updated` shows when
    CoinMarketCap last updated a coin's unlock schedule.
    **Plan credit use:** 1 call credit per 100 cryptocurrencies returned (rounded up), plus 1 credit per
    `convert` / `convert_id` option beyond the first.
    **CMC equivalent page:** the summary on a coin page's Token Unlocks tab, e.g. [coinmarketcap.com/cur
    rencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_unlocks)

    Args:
        crypto_id (str | Unset):  Example: 11841,20947.
        crypto_slug (str | Unset):  Example: arbitrum,sui.
        symbol (str | Unset):  Example: ARB,SUI.
        skip_invalid (bool | Unset):  Default: False.
        include_small_unlocks (bool | Unset):  Default: False.
        convert (str | Unset):  Default: 'USD'. Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel
     """


    return sync_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,
include_small_unlocks=include_small_unlocks,
convert=convert,
convert_id=convert_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,
    include_small_unlocks: bool | Unset = False,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel]:
    """ Token Unlocks Latest

     Returns the current token unlock state of the cryptocurrencies you pass by `crypto_id`,
    `crypto_slug` or `symbol`: unlocked, locked and untracked supply, the unlocked market cap, the next
    unlock, and whether the project reported the schedule itself. This is the summary at the top of the
    **Token Unlocks** tab on a coin page. Each coin is the same object that [/v5/cryptocurrency/token-
    unlocks/list](/pro-api-reference/cryptocurrency#token-unlocks-list) returns, in the order you
    requested, without paging or sorting. Inactive coins are returned too. You can pass up to 100
    identifiers per request.

    By default `next_unlock` skips small unlocks: it is the coin's next unlock that isn't small, or
    `null` if there is none, for example after vesting has finished. Pass `include_small_unlocks=true`
    to get the very next unlock, small or not. This setting never leaves a coin out.

    Every `*_amount` field is a number of tokens, and every `*_percentage` field is percentage points of
    the coin's max supply. Prices and values are in `quotes[]`, one entry per convert currency.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster. `schedule_last_updated` shows when
    CoinMarketCap last updated a coin's unlock schedule.
    **Plan credit use:** 1 call credit per 100 cryptocurrencies returned (rounded up), plus 1 credit per
    `convert` / `convert_id` option beyond the first.
    **CMC equivalent page:** the summary on a coin page's Token Unlocks tab, e.g. [coinmarketcap.com/cur
    rencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_unlocks)

    Args:
        crypto_id (str | Unset):  Example: 11841,20947.
        crypto_slug (str | Unset):  Example: arbitrum,sui.
        symbol (str | Unset):  Example: ARB,SUI.
        skip_invalid (bool | Unset):  Default: False.
        include_small_unlocks (bool | Unset):  Default: False.
        convert (str | Unset):  Default: 'USD'. Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,
include_small_unlocks=include_small_unlocks,
convert=convert,
convert_id=convert_id,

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
    include_small_unlocks: bool | Unset = False,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel | None:
    """ Token Unlocks Latest

     Returns the current token unlock state of the cryptocurrencies you pass by `crypto_id`,
    `crypto_slug` or `symbol`: unlocked, locked and untracked supply, the unlocked market cap, the next
    unlock, and whether the project reported the schedule itself. This is the summary at the top of the
    **Token Unlocks** tab on a coin page. Each coin is the same object that [/v5/cryptocurrency/token-
    unlocks/list](/pro-api-reference/cryptocurrency#token-unlocks-list) returns, in the order you
    requested, without paging or sorting. Inactive coins are returned too. You can pass up to 100
    identifiers per request.

    By default `next_unlock` skips small unlocks: it is the coin's next unlock that isn't small, or
    `null` if there is none, for example after vesting has finished. Pass `include_small_unlocks=true`
    to get the very next unlock, small or not. This setting never leaves a coin out.

    Every `*_amount` field is a number of tokens, and every `*_percentage` field is percentage points of
    the coin's max supply. Prices and values are in `quotes[]`, one entry per convert currency.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster. `schedule_last_updated` shows when
    CoinMarketCap last updated a coin's unlock schedule.
    **Plan credit use:** 1 call credit per 100 cryptocurrencies returned (rounded up), plus 1 credit per
    `convert` / `convert_id` option beyond the first.
    **CMC equivalent page:** the summary on a coin page's Token Unlocks tab, e.g. [coinmarketcap.com/cur
    rencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_unlocks)

    Args:
        crypto_id (str | Unset):  Example: 11841,20947.
        crypto_slug (str | Unset):  Example: arbitrum,sui.
        symbol (str | Unset):  Example: ARB,SUI.
        skip_invalid (bool | Unset):  Default: False.
        include_small_unlocks (bool | Unset):  Default: False.
        convert (str | Unset):  Default: 'USD'. Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksLatestResponseModel
     """


    return (await asyncio_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,
include_small_unlocks=include_small_unlocks,
convert=convert,
convert_id=convert_id,

    )).parsed
