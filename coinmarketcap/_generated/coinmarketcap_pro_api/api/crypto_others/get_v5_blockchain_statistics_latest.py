from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.blockchain_statistics_latest_v5_response_model import BlockchainStatisticsLatestV5ResponseModel
from ...models.http_status_400_error_object import HTTPStatus400ErrorObject
from ...models.http_status_401_error_object import HTTPStatus401ErrorObject
from ...models.http_status_403_error_object import HTTPStatus403ErrorObject
from ...models.http_status_429_error_object import HTTPStatus429ErrorObject
from ...models.http_status_500_error_object import HTTPStatus500ErrorObject
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    crypto_id: str | Unset = UNSET,
    slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["crypto_id"] = crypto_id

    params["slug"] = slug

    params["symbol"] = symbol

    params["skip_invalid"] = skip_invalid


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v5/blockchain/statistics/latest",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | None:
    if response.status_code == 200:
        response_200 = BlockchainStatisticsLatestV5ResponseModel.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject]:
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
    slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> Response[BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject]:
    """ Blockchain Statistics Latest

     Returns the latest network statistics of Bitcoin, Litecoin and Ethereum: the newest block,
    transaction counts, and for proof-of-work chains the mining difficulty, hashrate, block reward and
    next halving. Pass one or more of the three by `crypto_id`, `slug` or `symbol`.

    `latest_block_height` counts from 0, the genesis block. `latest_block_timestamp` is the time written
    in the block itself. On proof-of-work chains the miner sets it, so it can be up to 2 hours ahead of
    the real time and doesn't always increase from one block to the next.

    Ethereum is proof-of-stake, so its mining fields are `null`. Its `first_block_timestamp` is the time
    of block 1, because the genesis block has no timestamp.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Enterprise

    **Cache / Update frequency:** Every 10 minutes for Bitcoin and Litecoin, and every 30 seconds for
    Ethereum.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** No equivalent, this data is only available via API.

    Args:
        crypto_id (str | Unset):  Example: 1,2,1027.
        slug (str | Unset):  Example: bitcoin,litecoin,ethereum.
        symbol (str | Unset):  Example: BTC,LTC,ETH.
        skip_invalid (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
slug=slug,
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
    slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | None:
    """ Blockchain Statistics Latest

     Returns the latest network statistics of Bitcoin, Litecoin and Ethereum: the newest block,
    transaction counts, and for proof-of-work chains the mining difficulty, hashrate, block reward and
    next halving. Pass one or more of the three by `crypto_id`, `slug` or `symbol`.

    `latest_block_height` counts from 0, the genesis block. `latest_block_timestamp` is the time written
    in the block itself. On proof-of-work chains the miner sets it, so it can be up to 2 hours ahead of
    the real time and doesn't always increase from one block to the next.

    Ethereum is proof-of-stake, so its mining fields are `null`. Its `first_block_timestamp` is the time
    of block 1, because the genesis block has no timestamp.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Enterprise

    **Cache / Update frequency:** Every 10 minutes for Bitcoin and Litecoin, and every 30 seconds for
    Ethereum.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** No equivalent, this data is only available via API.

    Args:
        crypto_id (str | Unset):  Example: 1,2,1027.
        slug (str | Unset):  Example: bitcoin,litecoin,ethereum.
        symbol (str | Unset):  Example: BTC,LTC,ETH.
        skip_invalid (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject
     """


    return sync_detailed(
        client=client,
crypto_id=crypto_id,
slug=slug,
symbol=symbol,
skip_invalid=skip_invalid,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    crypto_id: str | Unset = UNSET,
    slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> Response[BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject]:
    """ Blockchain Statistics Latest

     Returns the latest network statistics of Bitcoin, Litecoin and Ethereum: the newest block,
    transaction counts, and for proof-of-work chains the mining difficulty, hashrate, block reward and
    next halving. Pass one or more of the three by `crypto_id`, `slug` or `symbol`.

    `latest_block_height` counts from 0, the genesis block. `latest_block_timestamp` is the time written
    in the block itself. On proof-of-work chains the miner sets it, so it can be up to 2 hours ahead of
    the real time and doesn't always increase from one block to the next.

    Ethereum is proof-of-stake, so its mining fields are `null`. Its `first_block_timestamp` is the time
    of block 1, because the genesis block has no timestamp.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Enterprise

    **Cache / Update frequency:** Every 10 minutes for Bitcoin and Litecoin, and every 30 seconds for
    Ethereum.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** No equivalent, this data is only available via API.

    Args:
        crypto_id (str | Unset):  Example: 1,2,1027.
        slug (str | Unset):  Example: bitcoin,litecoin,ethereum.
        symbol (str | Unset):  Example: BTC,LTC,ETH.
        skip_invalid (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject]
     """


    kwargs = _get_kwargs(
        crypto_id=crypto_id,
slug=slug,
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
    slug: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    skip_invalid: bool | Unset = False,

) -> BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject | None:
    """ Blockchain Statistics Latest

     Returns the latest network statistics of Bitcoin, Litecoin and Ethereum: the newest block,
    transaction counts, and for proof-of-work chains the mining difficulty, hashrate, block reward and
    next halving. Pass one or more of the three by `crypto_id`, `slug` or `symbol`.

    `latest_block_height` counts from 0, the genesis block. `latest_block_timestamp` is the time written
    in the block itself. On proof-of-work chains the miner sets it, so it can be up to 2 hours ahead of
    the real time and doesn't always increase from one block to the next.

    Ethereum is proof-of-stake, so its mining fields are `null`. Its `first_block_timestamp` is the time
    of block 1, because the genesis block has no timestamp.

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Enterprise

    **Cache / Update frequency:** Every 10 minutes for Bitcoin and Litecoin, and every 30 seconds for
    Ethereum.
    **Plan credit use:** 1 call credit per request.
    **CMC equivalent page:** No equivalent, this data is only available via API.

    Args:
        crypto_id (str | Unset):  Example: 1,2,1027.
        slug (str | Unset):  Example: bitcoin,litecoin,ethereum.
        symbol (str | Unset):  Example: BTC,LTC,ETH.
        skip_invalid (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlockchainStatisticsLatestV5ResponseModel | HTTPStatus400ErrorObject | HTTPStatus401ErrorObject | HTTPStatus403ErrorObject | HTTPStatus429ErrorObject | HTTPStatus500ErrorObject
     """


    return (await asyncio_detailed(
        client=client,
crypto_id=crypto_id,
slug=slug,
symbol=symbol,
skip_invalid=skip_invalid,

    )).parsed
