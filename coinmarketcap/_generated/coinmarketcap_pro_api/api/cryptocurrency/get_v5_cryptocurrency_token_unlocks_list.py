from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_v5_cryptocurrency_token_unlocks_list_sort import check_get_v5_cryptocurrency_token_unlocks_list_sort
from ...models.get_v5_cryptocurrency_token_unlocks_list_sort import GetV5CryptocurrencyTokenUnlocksListSort
from ...models.get_v5_cryptocurrency_token_unlocks_list_sort_dir import check_get_v5_cryptocurrency_token_unlocks_list_sort_dir
from ...models.get_v5_cryptocurrency_token_unlocks_list_sort_dir import GetV5CryptocurrencyTokenUnlocksListSortDir
from ...models.http_status_400_error_object import HTTPStatus400ErrorObject
from ...models.http_status_401_error_object import HTTPStatus401ErrorObject
from ...models.http_status_403_error_object import HTTPStatus403ErrorObject
from ...models.http_status_429_error_object import HTTPStatus429ErrorObject
from ...models.http_status_500_error_object import HTTPStatus500ErrorObject
from ...models.token_unlocks_list_response_model import TokenUnlocksListResponseModel
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,
    include_small_unlocks: bool | Unset = False,
    sort: GetV5CryptocurrencyTokenUnlocksListSort | Unset = 'next_unlock_date',
    sort_dir: GetV5CryptocurrencyTokenUnlocksListSortDir | Unset = 'asc',
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["crypto_id"] = crypto_id

    params["crypto_slug"] = crypto_slug

    params["symbol"] = symbol

    params["skip_invalid"] = skip_invalid

    params["include_small_unlocks"] = include_small_unlocks

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    json_sort_dir: str | Unset = UNSET
    if not isinstance(sort_dir, Unset):
        json_sort_dir = sort_dir

    params["sort_dir"] = json_sort_dir

    params["start"] = start

    params["limit"] = limit

    params["convert"] = convert

    params["convert_id"] = convert_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v5/cryptocurrency/token-unlocks/list",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel | None:
    if response.status_code == 200:
        response_200 = TokenUnlocksListResponseModel.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel]:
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
    sort: GetV5CryptocurrencyTokenUnlocksListSort | Unset = 'next_unlock_date',
    sort_dir: GetV5CryptocurrencyTokenUnlocksListSortDir | Unset = 'asc',
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel]:
    """ Token Unlocks List

     Returns a paginated list of every active cryptocurrency with a token unlock (vesting) schedule that
    CoinMarketCap tracks. Each coin shows how much of its max supply is unlocked, still locked and not
    covered by the schedule, and the date, size and value of its next unlock. This is the table on the
    [CoinMarketCap Token Unlocks page](https://coinmarketcap.com/token-unlocks/). When you call it
    without any filters, it returns coins sorted by their next unlock date, soonest first.

    By default, the list leaves out coins whose next unlock is a small unlock and coins with no upcoming
    unlock, like the website with its **Small Unlocks** toggle switched off. Pass
    `include_small_unlocks=true` to include them. `total_size` counts the coins after this filter.

    Every `*_amount` field is a number of tokens, and every `*_percentage` field is percentage points of
    the coin's max supply (`41.8721` means 41.8721%). Prices and values are in `quotes[]`, one entry per
    convert currency: `unlocked_market_cap` is `price` × `unlocked_amount`, and `next_unlock_value` is
    `price` × `next_unlock.amount`.

    To look up specific coins without paging or sorting, including inactive coins, use
    [/v5/cryptocurrency/token-unlocks/latest](/pro-api-reference/cryptocurrency#token-unlocks-latest).
    For how each coin's supply is split between holder groups, use [/v5/cryptocurrency/token-
    unlocks/allocations](/pro-api-reference/cryptocurrency#token-unlock-allocations).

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
    **CMC equivalent page:** [coinmarketcap.com/token-unlocks/](https://coinmarketcap.com/token-
    unlocks/)

    Args:
        crypto_id (str | Unset):  Example: 37456,29370.
        crypto_slug (str | Unset):  Example: openledger,ta-da.
        symbol (str | Unset):  Example: OPEN,TADA.
        skip_invalid (bool | Unset):  Default: False.
        include_small_unlocks (bool | Unset):  Default: False.
        sort (GetV5CryptocurrencyTokenUnlocksListSort | Unset):  Default: 'next_unlock_date'.
        sort_dir (GetV5CryptocurrencyTokenUnlocksListSortDir | Unset):  Default: 'asc'.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.
        convert (str | Unset):  Default: 'USD'. Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,
include_small_unlocks=include_small_unlocks,
sort=sort,
sort_dir=sort_dir,
start=start,
limit=limit,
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
    sort: GetV5CryptocurrencyTokenUnlocksListSort | Unset = 'next_unlock_date',
    sort_dir: GetV5CryptocurrencyTokenUnlocksListSortDir | Unset = 'asc',
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel | None:
    """ Token Unlocks List

     Returns a paginated list of every active cryptocurrency with a token unlock (vesting) schedule that
    CoinMarketCap tracks. Each coin shows how much of its max supply is unlocked, still locked and not
    covered by the schedule, and the date, size and value of its next unlock. This is the table on the
    [CoinMarketCap Token Unlocks page](https://coinmarketcap.com/token-unlocks/). When you call it
    without any filters, it returns coins sorted by their next unlock date, soonest first.

    By default, the list leaves out coins whose next unlock is a small unlock and coins with no upcoming
    unlock, like the website with its **Small Unlocks** toggle switched off. Pass
    `include_small_unlocks=true` to include them. `total_size` counts the coins after this filter.

    Every `*_amount` field is a number of tokens, and every `*_percentage` field is percentage points of
    the coin's max supply (`41.8721` means 41.8721%). Prices and values are in `quotes[]`, one entry per
    convert currency: `unlocked_market_cap` is `price` × `unlocked_amount`, and `next_unlock_value` is
    `price` × `next_unlock.amount`.

    To look up specific coins without paging or sorting, including inactive coins, use
    [/v5/cryptocurrency/token-unlocks/latest](/pro-api-reference/cryptocurrency#token-unlocks-latest).
    For how each coin's supply is split between holder groups, use [/v5/cryptocurrency/token-
    unlocks/allocations](/pro-api-reference/cryptocurrency#token-unlock-allocations).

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
    **CMC equivalent page:** [coinmarketcap.com/token-unlocks/](https://coinmarketcap.com/token-
    unlocks/)

    Args:
        crypto_id (str | Unset):  Example: 37456,29370.
        crypto_slug (str | Unset):  Example: openledger,ta-da.
        symbol (str | Unset):  Example: OPEN,TADA.
        skip_invalid (bool | Unset):  Default: False.
        include_small_unlocks (bool | Unset):  Default: False.
        sort (GetV5CryptocurrencyTokenUnlocksListSort | Unset):  Default: 'next_unlock_date'.
        sort_dir (GetV5CryptocurrencyTokenUnlocksListSortDir | Unset):  Default: 'asc'.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.
        convert (str | Unset):  Default: 'USD'. Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel
     """


    return sync_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,
include_small_unlocks=include_small_unlocks,
sort=sort,
sort_dir=sort_dir,
start=start,
limit=limit,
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
    sort: GetV5CryptocurrencyTokenUnlocksListSort | Unset = 'next_unlock_date',
    sort_dir: GetV5CryptocurrencyTokenUnlocksListSortDir | Unset = 'asc',
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel]:
    """ Token Unlocks List

     Returns a paginated list of every active cryptocurrency with a token unlock (vesting) schedule that
    CoinMarketCap tracks. Each coin shows how much of its max supply is unlocked, still locked and not
    covered by the schedule, and the date, size and value of its next unlock. This is the table on the
    [CoinMarketCap Token Unlocks page](https://coinmarketcap.com/token-unlocks/). When you call it
    without any filters, it returns coins sorted by their next unlock date, soonest first.

    By default, the list leaves out coins whose next unlock is a small unlock and coins with no upcoming
    unlock, like the website with its **Small Unlocks** toggle switched off. Pass
    `include_small_unlocks=true` to include them. `total_size` counts the coins after this filter.

    Every `*_amount` field is a number of tokens, and every `*_percentage` field is percentage points of
    the coin's max supply (`41.8721` means 41.8721%). Prices and values are in `quotes[]`, one entry per
    convert currency: `unlocked_market_cap` is `price` × `unlocked_amount`, and `next_unlock_value` is
    `price` × `next_unlock.amount`.

    To look up specific coins without paging or sorting, including inactive coins, use
    [/v5/cryptocurrency/token-unlocks/latest](/pro-api-reference/cryptocurrency#token-unlocks-latest).
    For how each coin's supply is split between holder groups, use [/v5/cryptocurrency/token-
    unlocks/allocations](/pro-api-reference/cryptocurrency#token-unlock-allocations).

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
    **CMC equivalent page:** [coinmarketcap.com/token-unlocks/](https://coinmarketcap.com/token-
    unlocks/)

    Args:
        crypto_id (str | Unset):  Example: 37456,29370.
        crypto_slug (str | Unset):  Example: openledger,ta-da.
        symbol (str | Unset):  Example: OPEN,TADA.
        skip_invalid (bool | Unset):  Default: False.
        include_small_unlocks (bool | Unset):  Default: False.
        sort (GetV5CryptocurrencyTokenUnlocksListSort | Unset):  Default: 'next_unlock_date'.
        sort_dir (GetV5CryptocurrencyTokenUnlocksListSortDir | Unset):  Default: 'asc'.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.
        convert (str | Unset):  Default: 'USD'. Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,
include_small_unlocks=include_small_unlocks,
sort=sort,
sort_dir=sort_dir,
start=start,
limit=limit,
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
    sort: GetV5CryptocurrencyTokenUnlocksListSort | Unset = 'next_unlock_date',
    sort_dir: GetV5CryptocurrencyTokenUnlocksListSortDir | Unset = 'asc',
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = 'USD',
    convert_id: str | Unset = UNSET,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel | None:
    """ Token Unlocks List

     Returns a paginated list of every active cryptocurrency with a token unlock (vesting) schedule that
    CoinMarketCap tracks. Each coin shows how much of its max supply is unlocked, still locked and not
    covered by the schedule, and the date, size and value of its next unlock. This is the table on the
    [CoinMarketCap Token Unlocks page](https://coinmarketcap.com/token-unlocks/). When you call it
    without any filters, it returns coins sorted by their next unlock date, soonest first.

    By default, the list leaves out coins whose next unlock is a small unlock and coins with no upcoming
    unlock, like the website with its **Small Unlocks** toggle switched off. Pass
    `include_small_unlocks=true` to include them. `total_size` counts the coins after this filter.

    Every `*_amount` field is a number of tokens, and every `*_percentage` field is percentage points of
    the coin's max supply (`41.8721` means 41.8721%). Prices and values are in `quotes[]`, one entry per
    convert currency: `unlocked_market_cap` is `price` × `unlocked_amount`, and `next_unlock_value` is
    `price` × `next_unlock.amount`.

    To look up specific coins without paging or sorting, including inactive coins, use
    [/v5/cryptocurrency/token-unlocks/latest](/pro-api-reference/cryptocurrency#token-unlocks-latest).
    For how each coin's supply is split between holder groups, use [/v5/cryptocurrency/token-
    unlocks/allocations](/pro-api-reference/cryptocurrency#token-unlock-allocations).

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
    **CMC equivalent page:** [coinmarketcap.com/token-unlocks/](https://coinmarketcap.com/token-
    unlocks/)

    Args:
        crypto_id (str | Unset):  Example: 37456,29370.
        crypto_slug (str | Unset):  Example: openledger,ta-da.
        symbol (str | Unset):  Example: OPEN,TADA.
        skip_invalid (bool | Unset):  Default: False.
        include_small_unlocks (bool | Unset):  Default: False.
        sort (GetV5CryptocurrencyTokenUnlocksListSort | Unset):  Default: 'next_unlock_date'.
        sort_dir (GetV5CryptocurrencyTokenUnlocksListSortDir | Unset):  Default: 'asc'.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.
        convert (str | Unset):  Default: 'USD'. Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlocksListResponseModel
     """


    return (await asyncio_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
skip_invalid=skip_invalid,
include_small_unlocks=include_small_unlocks,
sort=sort,
sort_dir=sort_dir,
start=start,
limit=limit,
convert=convert,
convert_id=convert_id,

    )).parsed
