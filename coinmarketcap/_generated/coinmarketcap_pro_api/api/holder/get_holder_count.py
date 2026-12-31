from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.v1dex_holders_count_response_model import V1DEXHoldersCountResponseModel
from typing import cast



def _get_kwargs(
    *,
    platform: str,
    token_address: str,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["platform"] = platform

    params["tokenAddress"] = token_address


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/dex/holders/count",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> V1DEXHoldersCountResponseModel | None:
    if response.status_code == 200:
        response_200 = V1DEXHoldersCountResponseModel.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[V1DEXHoldersCountResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    platform: str,
    token_address: str,

) -> Response[V1DEXHoldersCountResponseModel]:
    r""" Get holder count

     Get detailed information for holders count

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/holders/count`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        platform (str):
        token_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[V1DEXHoldersCountResponseModel]
     """


    kwargs = _get_kwargs(
        platform=platform,
token_address=token_address,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    platform: str,
    token_address: str,

) -> V1DEXHoldersCountResponseModel | None:
    r""" Get holder count

     Get detailed information for holders count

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/holders/count`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        platform (str):
        token_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        V1DEXHoldersCountResponseModel
     """


    return sync_detailed(
        client=client,
platform=platform,
token_address=token_address,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    platform: str,
    token_address: str,

) -> Response[V1DEXHoldersCountResponseModel]:
    r""" Get holder count

     Get detailed information for holders count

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/holders/count`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        platform (str):
        token_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[V1DEXHoldersCountResponseModel]
     """


    kwargs = _get_kwargs(
        platform=platform,
token_address=token_address,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    platform: str,
    token_address: str,

) -> V1DEXHoldersCountResponseModel | None:
    r""" Get holder count

     Get detailed information for holders count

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/holders/count`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        platform (str):
        token_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        V1DEXHoldersCountResponseModel
     """


    return (await asyncio_detailed(
        client=client,
platform=platform,
token_address=token_address,

    )).parsed
