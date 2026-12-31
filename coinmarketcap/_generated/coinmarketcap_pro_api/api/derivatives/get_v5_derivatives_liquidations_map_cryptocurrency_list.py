from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_v5_derivatives_liquidations_map_cryptocurrency_list_method import check_get_v5_derivatives_liquidations_map_cryptocurrency_list_method
from ...models.get_v5_derivatives_liquidations_map_cryptocurrency_list_method import GetV5DerivativesLiquidationsMapCryptocurrencyListMethod
from ...models.http_status_400_error_object import HTTPStatus400ErrorObject
from ...models.http_status_401_error_object import HTTPStatus401ErrorObject
from ...models.http_status_403_error_object import HTTPStatus403ErrorObject
from ...models.http_status_429_error_object import HTTPStatus429ErrorObject
from ...models.http_status_500_error_object import HTTPStatus500ErrorObject
from ...models.liquidation_map_cryptocurrency_list_response_model import LiquidationMapCryptocurrencyListResponseModel
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    method: GetV5DerivativesLiquidationsMapCryptocurrencyListMethod | Unset = 'all',
    skip_invalid: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["crypto_id"] = crypto_id

    params["crypto_slug"] = crypto_slug

    params["symbol"] = symbol

    json_method: str | Unset = UNSET
    if not isinstance(method, Unset):
        json_method = method

    params["method"] = json_method

    params["skip_invalid"] = skip_invalid

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v5/derivatives/liquidations-map/cryptocurrency/list",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel | None:
    if response.status_code == 200:
        response_200 = LiquidationMapCryptocurrencyListResponseModel.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel]:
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
    method: GetV5DerivativesLiquidationsMapCryptocurrencyListMethod | Unset = 'all',
    skip_invalid: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel]:
    r""" Liquidation Map Cryptocurrency List

     Returns the cryptocurrencies that have a liquidation map, with the number of markets behind each one
    and the date its history starts. Start here to see which coins you can pass to
    [/v5/derivatives/liquidations-map/latest](/pro-api-reference/derivatives#liquidation-map-latest).
    The list is sorted by CoinMarketCap rank.

    A liquidation map shows the prices at which open leveraged positions would be liquidated. The levels
    cover Hyperliquid only, and come from the open positions on-chain (`method` is `exact`).

    For the single markets of a coin, use [/v5/derivatives/liquidations-map/market-pairs/list](/pro-api-
    reference/derivatives#liquidation-map-market-pairs-list).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Basic
      - Builder
      - Startup
      - Growth
      - Professional
      - Enterprise

    <Callout type=\"tip\" title=\"Available with no API key\">

    Call this endpoint keyless - no API key, no signup. Prefix the path with `/public-api`:
    `https://pro-api.coinmarketcap.com/public-api/v5/derivatives/liquidations-map/cryptocurrency/list`.
    See the [Keyless Public API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-
    public-api) for the full list, rate limits, and examples.

    </Callout>

    **Cache / Update frequency:** Every 10 minutes.
    **Plan credit use:** No credit is used.
    **CMC equivalent page:** the coin selector on [coinmarketcap.com/charts/liquidation-
    map/](https://coinmarketcap.com/charts/liquidation-map/)

    Args:
        crypto_id (str | Unset):  Example: 1,1027.
        crypto_slug (str | Unset):  Example: bitcoin,ethereum.
        symbol (str | Unset):  Example: BTC,ETH.
        method (GetV5DerivativesLiquidationsMapCryptocurrencyListMethod | Unset):  Default: 'all'.
        skip_invalid (bool | Unset):  Default: False.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
method=method,
skip_invalid=skip_invalid,
start=start,
limit=limit,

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
    method: GetV5DerivativesLiquidationsMapCryptocurrencyListMethod | Unset = 'all',
    skip_invalid: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel | None:
    r""" Liquidation Map Cryptocurrency List

     Returns the cryptocurrencies that have a liquidation map, with the number of markets behind each one
    and the date its history starts. Start here to see which coins you can pass to
    [/v5/derivatives/liquidations-map/latest](/pro-api-reference/derivatives#liquidation-map-latest).
    The list is sorted by CoinMarketCap rank.

    A liquidation map shows the prices at which open leveraged positions would be liquidated. The levels
    cover Hyperliquid only, and come from the open positions on-chain (`method` is `exact`).

    For the single markets of a coin, use [/v5/derivatives/liquidations-map/market-pairs/list](/pro-api-
    reference/derivatives#liquidation-map-market-pairs-list).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Basic
      - Builder
      - Startup
      - Growth
      - Professional
      - Enterprise

    <Callout type=\"tip\" title=\"Available with no API key\">

    Call this endpoint keyless - no API key, no signup. Prefix the path with `/public-api`:
    `https://pro-api.coinmarketcap.com/public-api/v5/derivatives/liquidations-map/cryptocurrency/list`.
    See the [Keyless Public API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-
    public-api) for the full list, rate limits, and examples.

    </Callout>

    **Cache / Update frequency:** Every 10 minutes.
    **Plan credit use:** No credit is used.
    **CMC equivalent page:** the coin selector on [coinmarketcap.com/charts/liquidation-
    map/](https://coinmarketcap.com/charts/liquidation-map/)

    Args:
        crypto_id (str | Unset):  Example: 1,1027.
        crypto_slug (str | Unset):  Example: bitcoin,ethereum.
        symbol (str | Unset):  Example: BTC,ETH.
        method (GetV5DerivativesLiquidationsMapCryptocurrencyListMethod | Unset):  Default: 'all'.
        skip_invalid (bool | Unset):  Default: False.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel
     """


    return sync_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
method=method,
skip_invalid=skip_invalid,
start=start,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    crypto_id: str | Unset = UNSET,
    crypto_slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    method: GetV5DerivativesLiquidationsMapCryptocurrencyListMethod | Unset = 'all',
    skip_invalid: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,

) -> Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel]:
    r""" Liquidation Map Cryptocurrency List

     Returns the cryptocurrencies that have a liquidation map, with the number of markets behind each one
    and the date its history starts. Start here to see which coins you can pass to
    [/v5/derivatives/liquidations-map/latest](/pro-api-reference/derivatives#liquidation-map-latest).
    The list is sorted by CoinMarketCap rank.

    A liquidation map shows the prices at which open leveraged positions would be liquidated. The levels
    cover Hyperliquid only, and come from the open positions on-chain (`method` is `exact`).

    For the single markets of a coin, use [/v5/derivatives/liquidations-map/market-pairs/list](/pro-api-
    reference/derivatives#liquidation-map-market-pairs-list).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Basic
      - Builder
      - Startup
      - Growth
      - Professional
      - Enterprise

    <Callout type=\"tip\" title=\"Available with no API key\">

    Call this endpoint keyless - no API key, no signup. Prefix the path with `/public-api`:
    `https://pro-api.coinmarketcap.com/public-api/v5/derivatives/liquidations-map/cryptocurrency/list`.
    See the [Keyless Public API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-
    public-api) for the full list, rate limits, and examples.

    </Callout>

    **Cache / Update frequency:** Every 10 minutes.
    **Plan credit use:** No credit is used.
    **CMC equivalent page:** the coin selector on [coinmarketcap.com/charts/liquidation-
    map/](https://coinmarketcap.com/charts/liquidation-map/)

    Args:
        crypto_id (str | Unset):  Example: 1,1027.
        crypto_slug (str | Unset):  Example: bitcoin,ethereum.
        symbol (str | Unset):  Example: BTC,ETH.
        method (GetV5DerivativesLiquidationsMapCryptocurrencyListMethod | Unset):  Default: 'all'.
        skip_invalid (bool | Unset):  Default: False.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
method=method,
skip_invalid=skip_invalid,
start=start,
limit=limit,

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
    method: GetV5DerivativesLiquidationsMapCryptocurrencyListMethod | Unset = 'all',
    skip_invalid: bool | Unset = False,
    start: int | Unset = 1,
    limit: int | Unset = 100,

) -> HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel | None:
    r""" Liquidation Map Cryptocurrency List

     Returns the cryptocurrencies that have a liquidation map, with the number of markets behind each one
    and the date its history starts. Start here to see which coins you can pass to
    [/v5/derivatives/liquidations-map/latest](/pro-api-reference/derivatives#liquidation-map-latest).
    The list is sorted by CoinMarketCap rank.

    A liquidation map shows the prices at which open leveraged positions would be liquidated. The levels
    cover Hyperliquid only, and come from the open positions on-chain (`method` is `exact`).

    For the single markets of a coin, use [/v5/derivatives/liquidations-map/market-pairs/list](/pro-api-
    reference/derivatives#liquidation-map-market-pairs-list).

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Basic
      - Builder
      - Startup
      - Growth
      - Professional
      - Enterprise

    <Callout type=\"tip\" title=\"Available with no API key\">

    Call this endpoint keyless - no API key, no signup. Prefix the path with `/public-api`:
    `https://pro-api.coinmarketcap.com/public-api/v5/derivatives/liquidations-map/cryptocurrency/list`.
    See the [Keyless Public API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-
    public-api) for the full list, rate limits, and examples.

    </Callout>

    **Cache / Update frequency:** Every 10 minutes.
    **Plan credit use:** No credit is used.
    **CMC equivalent page:** the coin selector on [coinmarketcap.com/charts/liquidation-
    map/](https://coinmarketcap.com/charts/liquidation-map/)

    Args:
        crypto_id (str | Unset):  Example: 1,1027.
        crypto_slug (str | Unset):  Example: bitcoin,ethereum.
        symbol (str | Unset):  Example: BTC,ETH.
        method (GetV5DerivativesLiquidationsMapCryptocurrencyListMethod | Unset):  Default: 'all'.
        skip_invalid (bool | Unset):  Default: False.
        start (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | LiquidationMapCryptocurrencyListResponseModel
     """


    return (await asyncio_detailed(
        client=client,
crypto_id=crypto_id,
crypto_slug=crypto_slug,
symbol=symbol,
method=method,
skip_invalid=skip_invalid,
start=start,
limit=limit,

    )).parsed
