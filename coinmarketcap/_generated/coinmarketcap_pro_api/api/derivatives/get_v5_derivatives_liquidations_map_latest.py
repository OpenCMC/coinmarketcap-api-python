from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_v5_derivatives_liquidations_map_latest_method import check_get_v5_derivatives_liquidations_map_latest_method
from ...models.get_v5_derivatives_liquidations_map_latest_method import GetV5DerivativesLiquidationsMapLatestMethod
from ...models.http_status_400_error_object import HTTPStatus400ErrorObject
from ...models.http_status_401_error_object import HTTPStatus401ErrorObject
from ...models.http_status_403_error_object import HTTPStatus403ErrorObject
from ...models.http_status_429_error_object import HTTPStatus429ErrorObject
from ...models.http_status_500_error_object import HTTPStatus500ErrorObject
from ...models.liquidation_map_latest_response_model import LiquidationMapLatestResponseModel
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    market_id: str | Unset = UNSET,
    method: GetV5DerivativesLiquidationsMapLatestMethod | Unset = UNSET,
    price_range_percent: str | Unset = '20',
    amount_min: float | Unset = UNSET,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["crypto_id"] = crypto_id

    params["crypto_slug"] = crypto_slug

    params["symbol"] = symbol

    params["market_id"] = market_id

    json_method: str | Unset = UNSET
    if not isinstance(method, Unset):
        json_method = method

    params["method"] = json_method

    params["price_range_percent"] = price_range_percent

    params["amount_min"] = amount_min

    params["convert"] = convert

    params["convert_id"] = convert_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v5/derivatives/liquidations-map/latest",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel | None:
    if response.status_code == 200:
        response_200 = LiquidationMapLatestResponseModel.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel]:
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
    market_id: str | Unset = UNSET,
    method: GetV5DerivativesLiquidationsMapLatestMethod | Unset = UNSET,
    price_range_percent: str | Unset = '20',
    amount_min: float | Unset = UNSET,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel]:
    """ Liquidation Map Latest

     Returns the current liquidation levels of one cryptocurrency or one market: for each price band, the
    value of the long or short positions that would be liquidated if the price reached it. The levels
    cover Hyperliquid only, as on the [CoinMarketCap liquidation
    map](https://coinmarketcap.com/charts/liquidation-map/), and come from the open positions on-chain.
    For liquidations that already happened, use
    [/v5/derivatives/liquidations/cryptocurrency/list/latest](/pro-api-reference/derivatives#latest-
    liquidations-by-cryptocurrency).

    Choose one of two scopes:

    - **One coin:** pass `crypto_id`, `crypto_slug` or `symbol`, plus `method=exact`. All the coin's
    Hyperliquid markets are added together. [/v5/derivatives/liquidations-map/cryptocurrency/list](/pro-
    api-reference/derivatives#liquidation-map-cryptocurrency-list) lists the coins.
    - **One market:** pass `market_id` from [/v5/derivatives/liquidations-map/market-pairs/list](/pro-
    api-reference/derivatives#liquidation-map-market-pairs-list). `method` isn't needed.

    `long_levels` are the bands where long positions get liquidated, normally below the mark price.
    `short_levels` are the same for short positions, normally above it. `long_levels` run from the
    highest price down and `short_levels` from the lowest price up, and `cumulative_amount` adds up in
    that order.

    By default you get the levels within 20% of `mark_price`. Everything further away is summed in
    `amount_above_range` and `amount_below_range`. Change the range with `price_range_percent`, or pass
    `all` for every level.

    A coin or market without liquidation levels isn't an error: the lists are empty, the amounts are
    `0`, and `method` and `mark_price` are `null`.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds. `last_updated` shows the time of the snapshot.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** [coinmarketcap.com/charts/liquidation-
    map/](https://coinmarketcap.com/charts/liquidation-map/)

    Args:
        crypto_id (str | Unset):  Example: 1.
        crypto_slug (str | Unset):  Example: bitcoin.
        symbol (str | Unset):  Example: BTC.
        market_id (str | Unset):  Example: 1351165.
        method (GetV5DerivativesLiquidationsMapLatestMethod | Unset):  Example: exact.
        price_range_percent (str | Unset):  Default: '20'. Example: 20.
        amount_min (float | Unset):  Example: 100.
        convert (str | Unset):  Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
market_id=market_id,
method=method,
price_range_percent=price_range_percent,
amount_min=amount_min,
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
    market_id: str | Unset = UNSET,
    method: GetV5DerivativesLiquidationsMapLatestMethod | Unset = UNSET,
    price_range_percent: str | Unset = '20',
    amount_min: float | Unset = UNSET,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel | None:
    """ Liquidation Map Latest

     Returns the current liquidation levels of one cryptocurrency or one market: for each price band, the
    value of the long or short positions that would be liquidated if the price reached it. The levels
    cover Hyperliquid only, as on the [CoinMarketCap liquidation
    map](https://coinmarketcap.com/charts/liquidation-map/), and come from the open positions on-chain.
    For liquidations that already happened, use
    [/v5/derivatives/liquidations/cryptocurrency/list/latest](/pro-api-reference/derivatives#latest-
    liquidations-by-cryptocurrency).

    Choose one of two scopes:

    - **One coin:** pass `crypto_id`, `crypto_slug` or `symbol`, plus `method=exact`. All the coin's
    Hyperliquid markets are added together. [/v5/derivatives/liquidations-map/cryptocurrency/list](/pro-
    api-reference/derivatives#liquidation-map-cryptocurrency-list) lists the coins.
    - **One market:** pass `market_id` from [/v5/derivatives/liquidations-map/market-pairs/list](/pro-
    api-reference/derivatives#liquidation-map-market-pairs-list). `method` isn't needed.

    `long_levels` are the bands where long positions get liquidated, normally below the mark price.
    `short_levels` are the same for short positions, normally above it. `long_levels` run from the
    highest price down and `short_levels` from the lowest price up, and `cumulative_amount` adds up in
    that order.

    By default you get the levels within 20% of `mark_price`. Everything further away is summed in
    `amount_above_range` and `amount_below_range`. Change the range with `price_range_percent`, or pass
    `all` for every level.

    A coin or market without liquidation levels isn't an error: the lists are empty, the amounts are
    `0`, and `method` and `mark_price` are `null`.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds. `last_updated` shows the time of the snapshot.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** [coinmarketcap.com/charts/liquidation-
    map/](https://coinmarketcap.com/charts/liquidation-map/)

    Args:
        crypto_id (str | Unset):  Example: 1.
        crypto_slug (str | Unset):  Example: bitcoin.
        symbol (str | Unset):  Example: BTC.
        market_id (str | Unset):  Example: 1351165.
        method (GetV5DerivativesLiquidationsMapLatestMethod | Unset):  Example: exact.
        price_range_percent (str | Unset):  Default: '20'. Example: 20.
        amount_min (float | Unset):  Example: 100.
        convert (str | Unset):  Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel
     """


    return sync_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
market_id=market_id,
method=method,
price_range_percent=price_range_percent,
amount_min=amount_min,
convert=convert,
convert_id=convert_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    market_id: str | Unset = UNSET,
    method: GetV5DerivativesLiquidationsMapLatestMethod | Unset = UNSET,
    price_range_percent: str | Unset = '20',
    amount_min: float | Unset = UNSET,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel]:
    """ Liquidation Map Latest

     Returns the current liquidation levels of one cryptocurrency or one market: for each price band, the
    value of the long or short positions that would be liquidated if the price reached it. The levels
    cover Hyperliquid only, as on the [CoinMarketCap liquidation
    map](https://coinmarketcap.com/charts/liquidation-map/), and come from the open positions on-chain.
    For liquidations that already happened, use
    [/v5/derivatives/liquidations/cryptocurrency/list/latest](/pro-api-reference/derivatives#latest-
    liquidations-by-cryptocurrency).

    Choose one of two scopes:

    - **One coin:** pass `crypto_id`, `crypto_slug` or `symbol`, plus `method=exact`. All the coin's
    Hyperliquid markets are added together. [/v5/derivatives/liquidations-map/cryptocurrency/list](/pro-
    api-reference/derivatives#liquidation-map-cryptocurrency-list) lists the coins.
    - **One market:** pass `market_id` from [/v5/derivatives/liquidations-map/market-pairs/list](/pro-
    api-reference/derivatives#liquidation-map-market-pairs-list). `method` isn't needed.

    `long_levels` are the bands where long positions get liquidated, normally below the mark price.
    `short_levels` are the same for short positions, normally above it. `long_levels` run from the
    highest price down and `short_levels` from the lowest price up, and `cumulative_amount` adds up in
    that order.

    By default you get the levels within 20% of `mark_price`. Everything further away is summed in
    `amount_above_range` and `amount_below_range`. Change the range with `price_range_percent`, or pass
    `all` for every level.

    A coin or market without liquidation levels isn't an error: the lists are empty, the amounts are
    `0`, and `method` and `mark_price` are `null`.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds. `last_updated` shows the time of the snapshot.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** [coinmarketcap.com/charts/liquidation-
    map/](https://coinmarketcap.com/charts/liquidation-map/)

    Args:
        crypto_id (str | Unset):  Example: 1.
        crypto_slug (str | Unset):  Example: bitcoin.
        symbol (str | Unset):  Example: BTC.
        market_id (str | Unset):  Example: 1351165.
        method (GetV5DerivativesLiquidationsMapLatestMethod | Unset):  Example: exact.
        price_range_percent (str | Unset):  Default: '20'. Example: 20.
        amount_min (float | Unset):  Example: 100.
        convert (str | Unset):  Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
market_id=market_id,
method=method,
price_range_percent=price_range_percent,
amount_min=amount_min,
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
    market_id: str | Unset = UNSET,
    method: GetV5DerivativesLiquidationsMapLatestMethod | Unset = UNSET,
    price_range_percent: str | Unset = '20',
    amount_min: float | Unset = UNSET,
    convert: str | Unset = UNSET,
    convert_id: str | Unset = UNSET,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel | None:
    """ Liquidation Map Latest

     Returns the current liquidation levels of one cryptocurrency or one market: for each price band, the
    value of the long or short positions that would be liquidated if the price reached it. The levels
    cover Hyperliquid only, as on the [CoinMarketCap liquidation
    map](https://coinmarketcap.com/charts/liquidation-map/), and come from the open positions on-chain.
    For liquidations that already happened, use
    [/v5/derivatives/liquidations/cryptocurrency/list/latest](/pro-api-reference/derivatives#latest-
    liquidations-by-cryptocurrency).

    Choose one of two scopes:

    - **One coin:** pass `crypto_id`, `crypto_slug` or `symbol`, plus `method=exact`. All the coin's
    Hyperliquid markets are added together. [/v5/derivatives/liquidations-map/cryptocurrency/list](/pro-
    api-reference/derivatives#liquidation-map-cryptocurrency-list) lists the coins.
    - **One market:** pass `market_id` from [/v5/derivatives/liquidations-map/market-pairs/list](/pro-
    api-reference/derivatives#liquidation-map-market-pairs-list). `method` isn't needed.

    `long_levels` are the bands where long positions get liquidated, normally below the mark price.
    `short_levels` are the same for short positions, normally above it. `long_levels` run from the
    highest price down and `short_levels` from the lowest price up, and `cumulative_amount` adds up in
    that order.

    By default you get the levels within 20% of `mark_price`. Everything further away is summed in
    `amount_above_range` and `amount_below_range`. Change the range with `price_range_percent`, or pass
    `all` for every level.

    A coin or market without liquidation levels isn't an error: the lists are empty, the amounts are
    `0`, and `method` and `mark_price` are `null`.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Startup
      - Growth
      - Professional
      - Enterprise

    **Cache / Update frequency:** Every 60 seconds. `last_updated` shows the time of the snapshot.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** [coinmarketcap.com/charts/liquidation-
    map/](https://coinmarketcap.com/charts/liquidation-map/)

    Args:
        crypto_id (str | Unset):  Example: 1.
        crypto_slug (str | Unset):  Example: bitcoin.
        symbol (str | Unset):  Example: BTC.
        market_id (str | Unset):  Example: 1351165.
        method (GetV5DerivativesLiquidationsMapLatestMethod | Unset):  Example: exact.
        price_range_percent (str | Unset):  Default: '20'. Example: 20.
        amount_min (float | Unset):  Example: 100.
        convert (str | Unset):  Example: USD.
        convert_id (str | Unset):  Example: 2781.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapLatestResponseModel
     """


    return (await asyncio_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
market_id=market_id,
method=method,
price_range_percent=price_range_percent,
amount_min=amount_min,
convert=convert,
convert_id=convert_id,

    )).parsed
