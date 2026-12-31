from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_v5_cryptocurrency_token_unlocks_events_type import check_get_v5_cryptocurrency_token_unlocks_events_type
from ...models.get_v5_cryptocurrency_token_unlocks_events_type import GetV5CryptocurrencyTokenUnlocksEventsType
from ...models.http_status_400_error_object import HTTPStatus400ErrorObject
from ...models.http_status_401_error_object import HTTPStatus401ErrorObject
from ...models.http_status_403_error_object import HTTPStatus403ErrorObject
from ...models.http_status_429_error_object import HTTPStatus429ErrorObject
from ...models.http_status_500_error_object import HTTPStatus500ErrorObject
from ...models.token_unlock_events_response_model import TokenUnlockEventsResponseModel
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    type_: GetV5CryptocurrencyTokenUnlocksEventsType | Unset = 'upcoming',
    include_small_unlocks: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["crypto_id"] = crypto_id

    params["crypto_slug"] = crypto_slug

    params["symbol"] = symbol

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_

    params["type"] = json_type_

    params["include_small_unlocks"] = include_small_unlocks

    params["start"] = start

    params["limit"] = limit

    params["convert"] = convert

    params["convert_id"] = convert_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v5/cryptocurrency/token-unlocks/events",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel | None:
    if response.status_code == 200:
        response_200 = TokenUnlockEventsResponseModel.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel]:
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
    type_: GetV5CryptocurrencyTokenUnlocksEventsType | Unset = 'upcoming',
    include_small_unlocks: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel]:
    """ Token Unlock Events

     Returns the token unlock events of one cryptocurrency, upcoming or past, each with its date, size,
    split between allocations and value. This is the **Unlock Events** table on a coin page's **Token
    Unlocks** tab. By default it returns upcoming events, soonest first. Pass `type=past` for events
    that already happened, most recent first.

    By default small unlocks are left out, like the website with its **Small Unlocks** toggle switched
    off. Pass `include_small_unlocks=true` to include them. `total_size` counts the events after this
    filter.

    Upcoming events are valued at the current price. Past events are valued at the price at or just
    before the unlock, so the value shows what the tokens were worth then. `value` is `null` when
    CoinMarketCap has no price for that time, for example before the coin was listed.
    `quotes[].last_updated` is the time of the price used.

    For the running total of unlocked supply over time, use [/v5/cryptocurrency/token-
    unlocks/schedule](/pro-api-reference/cryptocurrency#token-unlock-schedule).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster.
    **Plan credit use:** 1 call credit per 100 events returned (rounded up, minimum 1), plus 1 credit
    per `convert` / `convert_id` option beyond the first.
    **CMC equivalent page:** the Unlock Events table on a coin page's Token Unlocks tab, e.g. [coinmarke
    tcap.com/currencies/ethena/#token_unlocks](https://coinmarketcap.com/currencies/ethena/#token_unlock
    s)

    Args:
        crypto_id (str | Unset):  Example: 30171.
        crypto_slug (str | Unset):  Example: ethena.
        symbol (str | Unset):  Example: ENA.
        type_ (GetV5CryptocurrencyTokenUnlocksEventsType | Unset):  Default: 'upcoming'.
        include_small_unlocks (bool | Unset):  Default: False.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.
        convert (str | Unset):  Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
type_=type_,
include_small_unlocks=include_small_unlocks,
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
    type_: GetV5CryptocurrencyTokenUnlocksEventsType | Unset = 'upcoming',
    include_small_unlocks: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel | None:
    """ Token Unlock Events

     Returns the token unlock events of one cryptocurrency, upcoming or past, each with its date, size,
    split between allocations and value. This is the **Unlock Events** table on a coin page's **Token
    Unlocks** tab. By default it returns upcoming events, soonest first. Pass `type=past` for events
    that already happened, most recent first.

    By default small unlocks are left out, like the website with its **Small Unlocks** toggle switched
    off. Pass `include_small_unlocks=true` to include them. `total_size` counts the events after this
    filter.

    Upcoming events are valued at the current price. Past events are valued at the price at or just
    before the unlock, so the value shows what the tokens were worth then. `value` is `null` when
    CoinMarketCap has no price for that time, for example before the coin was listed.
    `quotes[].last_updated` is the time of the price used.

    For the running total of unlocked supply over time, use [/v5/cryptocurrency/token-
    unlocks/schedule](/pro-api-reference/cryptocurrency#token-unlock-schedule).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster.
    **Plan credit use:** 1 call credit per 100 events returned (rounded up, minimum 1), plus 1 credit
    per `convert` / `convert_id` option beyond the first.
    **CMC equivalent page:** the Unlock Events table on a coin page's Token Unlocks tab, e.g. [coinmarke
    tcap.com/currencies/ethena/#token_unlocks](https://coinmarketcap.com/currencies/ethena/#token_unlock
    s)

    Args:
        crypto_id (str | Unset):  Example: 30171.
        crypto_slug (str | Unset):  Example: ethena.
        symbol (str | Unset):  Example: ENA.
        type_ (GetV5CryptocurrencyTokenUnlocksEventsType | Unset):  Default: 'upcoming'.
        include_small_unlocks (bool | Unset):  Default: False.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.
        convert (str | Unset):  Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel
     """


    return sync_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
type_=type_,
include_small_unlocks=include_small_unlocks,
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
    type_: GetV5CryptocurrencyTokenUnlocksEventsType | Unset = 'upcoming',
    include_small_unlocks: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel]:
    """ Token Unlock Events

     Returns the token unlock events of one cryptocurrency, upcoming or past, each with its date, size,
    split between allocations and value. This is the **Unlock Events** table on a coin page's **Token
    Unlocks** tab. By default it returns upcoming events, soonest first. Pass `type=past` for events
    that already happened, most recent first.

    By default small unlocks are left out, like the website with its **Small Unlocks** toggle switched
    off. Pass `include_small_unlocks=true` to include them. `total_size` counts the events after this
    filter.

    Upcoming events are valued at the current price. Past events are valued at the price at or just
    before the unlock, so the value shows what the tokens were worth then. `value` is `null` when
    CoinMarketCap has no price for that time, for example before the coin was listed.
    `quotes[].last_updated` is the time of the price used.

    For the running total of unlocked supply over time, use [/v5/cryptocurrency/token-
    unlocks/schedule](/pro-api-reference/cryptocurrency#token-unlock-schedule).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster.
    **Plan credit use:** 1 call credit per 100 events returned (rounded up, minimum 1), plus 1 credit
    per `convert` / `convert_id` option beyond the first.
    **CMC equivalent page:** the Unlock Events table on a coin page's Token Unlocks tab, e.g. [coinmarke
    tcap.com/currencies/ethena/#token_unlocks](https://coinmarketcap.com/currencies/ethena/#token_unlock
    s)

    Args:
        crypto_id (str | Unset):  Example: 30171.
        crypto_slug (str | Unset):  Example: ethena.
        symbol (str | Unset):  Example: ENA.
        type_ (GetV5CryptocurrencyTokenUnlocksEventsType | Unset):  Default: 'upcoming'.
        include_small_unlocks (bool | Unset):  Default: False.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.
        convert (str | Unset):  Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
type_=type_,
include_small_unlocks=include_small_unlocks,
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
    type_: GetV5CryptocurrencyTokenUnlocksEventsType | Unset = 'upcoming',
    include_small_unlocks: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel | None:
    """ Token Unlock Events

     Returns the token unlock events of one cryptocurrency, upcoming or past, each with its date, size,
    split between allocations and value. This is the **Unlock Events** table on a coin page's **Token
    Unlocks** tab. By default it returns upcoming events, soonest first. Pass `type=past` for events
    that already happened, most recent first.

    By default small unlocks are left out, like the website with its **Small Unlocks** toggle switched
    off. Pass `include_small_unlocks=true` to include them. `total_size` counts the events after this
    filter.

    Upcoming events are valued at the current price. Past events are valued at the price at or just
    before the unlock, so the value shows what the tokens were worth then. `value` is `null` when
    CoinMarketCap has no price for that time, for example before the coin was listed.
    `quotes[].last_updated` is the time of the price used.

    For the running total of unlocked supply over time, use [/v5/cryptocurrency/token-
    unlocks/schedule](/pro-api-reference/cryptocurrency#token-unlock-schedule).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster.
    **Plan credit use:** 1 call credit per 100 events returned (rounded up, minimum 1), plus 1 credit
    per `convert` / `convert_id` option beyond the first.
    **CMC equivalent page:** the Unlock Events table on a coin page's Token Unlocks tab, e.g. [coinmarke
    tcap.com/currencies/ethena/#token_unlocks](https://coinmarketcap.com/currencies/ethena/#token_unlock
    s)

    Args:
        crypto_id (str | Unset):  Example: 30171.
        crypto_slug (str | Unset):  Example: ethena.
        symbol (str | Unset):  Example: ENA.
        type_ (GetV5CryptocurrencyTokenUnlocksEventsType | Unset):  Default: 'upcoming'.
        include_small_unlocks (bool | Unset):  Default: False.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.
        convert (str | Unset):  Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockEventsResponseModel
     """


    return (await asyncio_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
type_=type_,
include_small_unlocks=include_small_unlocks,
start=start,
limit=limit,
convert=convert,
convert_id=convert_id,

    )).parsed
