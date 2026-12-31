from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_v5_cryptocurrency_token_unlocks_schedule_interval import check_get_v5_cryptocurrency_token_unlocks_schedule_interval
from ...models.get_v5_cryptocurrency_token_unlocks_schedule_interval import GetV5CryptocurrencyTokenUnlocksScheduleInterval
from ...models.http_status_400_error_object import HTTPStatus400ErrorObject
from ...models.http_status_401_error_object import HTTPStatus401ErrorObject
from ...models.http_status_403_error_object import HTTPStatus403ErrorObject
from ...models.http_status_429_error_object import HTTPStatus429ErrorObject
from ...models.http_status_500_error_object import HTTPStatus500ErrorObject
from ...models.token_unlock_schedule_response_model import TokenUnlockScheduleResponseModel
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    time_start: str | Unset = UNSET,
    time_end: str | Unset = UNSET,
    interval: GetV5CryptocurrencyTokenUnlocksScheduleInterval | Unset = '1w',

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["crypto_id"] = crypto_id

    params["crypto_slug"] = crypto_slug

    params["symbol"] = symbol

    params["time_start"] = time_start

    params["time_end"] = time_end

    json_interval: str | Unset = UNSET
    if not isinstance(interval, Unset):
        json_interval = interval

    params["interval"] = json_interval


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v5/cryptocurrency/token-unlocks/schedule",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel | None:
    if response.status_code == 200:
        response_200 = TokenUnlockScheduleResponseModel.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel]:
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
    time_start: str | Unset = UNSET,
    time_end: str | Unset = UNSET,
    interval: GetV5CryptocurrencyTokenUnlocksScheduleInterval | Unset = '1w',

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel]:
    r""" Token Unlock Schedule

     Returns how many tokens of one cryptocurrency are unlocked at each point in time, past and future,
    in total and per allocation. Use it to answer \"how much will be unlocked by this date\". This is
    the **Unlock Schedule** chart on a coin page's **Token Unlocks** tab.

    By default it returns one point per week for the whole schedule, from the first unlock to the date
    everything is vested. Points fall on 00:00 UTC, on Mondays for `interval=1w`, and run oldest first.
    Each point is a running total that includes every unlock up to that time.

    With `interval=1d`, a request covers at most 366 days. Without dates, it returns the 183 days before
    today to the 182 days after. With only `time_start` it ends 365 days later, and with only `time_end`
    it starts 365 days earlier. A date range outside the schedule isn't an error: `points` is empty.

    Allocations are in the same order as in [/v5/cryptocurrency/token-unlocks/allocations](/pro-api-
    reference/cryptocurrency#token-unlock-allocations). For single unlocks and their value, use
    [/v5/cryptocurrency/token-unlocks/events](/pro-api-reference/cryptocurrency#token-unlock-events).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** the Unlock Schedule chart on a coin page's Token Unlocks tab, e.g. [coinmar
    ketcap.com/currencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_
    unlocks)

    Args:
        crypto_id (str | Unset):  Example: 38616.
        crypto_slug (str | Unset):  Example: coral-finance.
        symbol (str | Unset):  Example: CORL.
        time_start (str | Unset):  Example: 2026-12-28.
        time_end (str | Unset):  Example: 2027-01-11.
        interval (GetV5CryptocurrencyTokenUnlocksScheduleInterval | Unset):  Default: '1w'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
time_start=time_start,
time_end=time_end,
interval=interval,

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
    time_start: str | Unset = UNSET,
    time_end: str | Unset = UNSET,
    interval: GetV5CryptocurrencyTokenUnlocksScheduleInterval | Unset = '1w',

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel | None:
    r""" Token Unlock Schedule

     Returns how many tokens of one cryptocurrency are unlocked at each point in time, past and future,
    in total and per allocation. Use it to answer \"how much will be unlocked by this date\". This is
    the **Unlock Schedule** chart on a coin page's **Token Unlocks** tab.

    By default it returns one point per week for the whole schedule, from the first unlock to the date
    everything is vested. Points fall on 00:00 UTC, on Mondays for `interval=1w`, and run oldest first.
    Each point is a running total that includes every unlock up to that time.

    With `interval=1d`, a request covers at most 366 days. Without dates, it returns the 183 days before
    today to the 182 days after. With only `time_start` it ends 365 days later, and with only `time_end`
    it starts 365 days earlier. A date range outside the schedule isn't an error: `points` is empty.

    Allocations are in the same order as in [/v5/cryptocurrency/token-unlocks/allocations](/pro-api-
    reference/cryptocurrency#token-unlock-allocations). For single unlocks and their value, use
    [/v5/cryptocurrency/token-unlocks/events](/pro-api-reference/cryptocurrency#token-unlock-events).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** the Unlock Schedule chart on a coin page's Token Unlocks tab, e.g. [coinmar
    ketcap.com/currencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_
    unlocks)

    Args:
        crypto_id (str | Unset):  Example: 38616.
        crypto_slug (str | Unset):  Example: coral-finance.
        symbol (str | Unset):  Example: CORL.
        time_start (str | Unset):  Example: 2026-12-28.
        time_end (str | Unset):  Example: 2027-01-11.
        interval (GetV5CryptocurrencyTokenUnlocksScheduleInterval | Unset):  Default: '1w'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel
     """


    return sync_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
time_start=time_start,
time_end=time_end,
interval=interval,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    time_start: str | Unset = UNSET,
    time_end: str | Unset = UNSET,
    interval: GetV5CryptocurrencyTokenUnlocksScheduleInterval | Unset = '1w',

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel]:
    r""" Token Unlock Schedule

     Returns how many tokens of one cryptocurrency are unlocked at each point in time, past and future,
    in total and per allocation. Use it to answer \"how much will be unlocked by this date\". This is
    the **Unlock Schedule** chart on a coin page's **Token Unlocks** tab.

    By default it returns one point per week for the whole schedule, from the first unlock to the date
    everything is vested. Points fall on 00:00 UTC, on Mondays for `interval=1w`, and run oldest first.
    Each point is a running total that includes every unlock up to that time.

    With `interval=1d`, a request covers at most 366 days. Without dates, it returns the 183 days before
    today to the 182 days after. With only `time_start` it ends 365 days later, and with only `time_end`
    it starts 365 days earlier. A date range outside the schedule isn't an error: `points` is empty.

    Allocations are in the same order as in [/v5/cryptocurrency/token-unlocks/allocations](/pro-api-
    reference/cryptocurrency#token-unlock-allocations). For single unlocks and their value, use
    [/v5/cryptocurrency/token-unlocks/events](/pro-api-reference/cryptocurrency#token-unlock-events).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** the Unlock Schedule chart on a coin page's Token Unlocks tab, e.g. [coinmar
    ketcap.com/currencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_
    unlocks)

    Args:
        crypto_id (str | Unset):  Example: 38616.
        crypto_slug (str | Unset):  Example: coral-finance.
        symbol (str | Unset):  Example: CORL.
        time_start (str | Unset):  Example: 2026-12-28.
        time_end (str | Unset):  Example: 2027-01-11.
        interval (GetV5CryptocurrencyTokenUnlocksScheduleInterval | Unset):  Default: '1w'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
time_start=time_start,
time_end=time_end,
interval=interval,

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
    time_start: str | Unset = UNSET,
    time_end: str | Unset = UNSET,
    interval: GetV5CryptocurrencyTokenUnlocksScheduleInterval | Unset = '1w',

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel | None:
    r""" Token Unlock Schedule

     Returns how many tokens of one cryptocurrency are unlocked at each point in time, past and future,
    in total and per allocation. Use it to answer \"how much will be unlocked by this date\". This is
    the **Unlock Schedule** chart on a coin page's **Token Unlocks** tab.

    By default it returns one point per week for the whole schedule, from the first unlock to the date
    everything is vested. Points fall on 00:00 UTC, on Mondays for `interval=1w`, and run oldest first.
    Each point is a running total that includes every unlock up to that time.

    With `interval=1d`, a request covers at most 366 days. Without dates, it returns the 183 days before
    today to the 182 days after. With only `time_start` it ends 365 days later, and with only `time_end`
    it starts 365 days earlier. A date range outside the schedule isn't an error: `points` is empty.

    Allocations are in the same order as in [/v5/cryptocurrency/token-unlocks/allocations](/pro-api-
    reference/cryptocurrency#token-unlock-allocations). For single unlocks and their value, use
    [/v5/cryptocurrency/token-unlocks/events](/pro-api-reference/cryptocurrency#token-unlock-events).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds or faster.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** the Unlock Schedule chart on a coin page's Token Unlocks tab, e.g. [coinmar
    ketcap.com/currencies/arbitrum/#token_unlocks](https://coinmarketcap.com/currencies/arbitrum/#token_
    unlocks)

    Args:
        crypto_id (str | Unset):  Example: 38616.
        crypto_slug (str | Unset):  Example: coral-finance.
        symbol (str | Unset):  Example: CORL.
        time_start (str | Unset):  Example: 2026-12-28.
        time_end (str | Unset):  Example: 2027-01-11.
        interval (GetV5CryptocurrencyTokenUnlocksScheduleInterval | Unset):  Default: '1w'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | TokenUnlockScheduleResponseModel
     """


    return (await asyncio_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
time_start=time_start,
time_end=time_end,
interval=interval,

    )).parsed
