from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.v1dex_token_pools_response_model import V1DEXTokenPoolsResponseModel
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    platform: str | Unset = UNSET,
    address: str | Unset = UNSET,
    size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["platform"] = platform

    params["address"] = address

    params["size"] = size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/dex/token/pools",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> V1DEXTokenPoolsResponseModel | None:
    if response.status_code == 200:
        response_200 = V1DEXTokenPoolsResponseModel.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[V1DEXTokenPoolsResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    platform: str | Unset = UNSET,
    address: str | Unset = UNSET,
    size: int | Unset = 20,

) -> Response[V1DEXTokenPoolsResponseModel]:
    r""" Get token pools

     Get all pools for a specific token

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/token/pools`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        platform (str | Unset):
        address (str | Unset):
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[V1DEXTokenPoolsResponseModel]
     """


    kwargs = _get_kwargs(
        platform=platform,
address=address,
size=size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    platform: str | Unset = UNSET,
    address: str | Unset = UNSET,
    size: int | Unset = 20,

) -> V1DEXTokenPoolsResponseModel | None:
    r""" Get token pools

     Get all pools for a specific token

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/token/pools`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        platform (str | Unset):
        address (str | Unset):
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        V1DEXTokenPoolsResponseModel
     """


    return sync_detailed(
        client=client,
platform=platform,
address=address,
size=size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    platform: str | Unset = UNSET,
    address: str | Unset = UNSET,
    size: int | Unset = 20,

) -> Response[V1DEXTokenPoolsResponseModel]:
    r""" Get token pools

     Get all pools for a specific token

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/token/pools`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        platform (str | Unset):
        address (str | Unset):
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[V1DEXTokenPoolsResponseModel]
     """


    kwargs = _get_kwargs(
        platform=platform,
address=address,
size=size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    platform: str | Unset = UNSET,
    address: str | Unset = UNSET,
    size: int | Unset = 20,

) -> V1DEXTokenPoolsResponseModel | None:
    r""" Get token pools

     Get all pools for a specific token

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/token/pools`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        platform (str | Unset):
        address (str | Unset):
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        V1DEXTokenPoolsResponseModel
     """


    return (await asyncio_detailed(
        client=client,
platform=platform,
address=address,
size=size,

    )).parsed
