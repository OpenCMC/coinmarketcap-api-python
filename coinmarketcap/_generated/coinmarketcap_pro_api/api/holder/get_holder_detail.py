from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.dquery_holders_detail_request_dto import DqueryHoldersDetailRequestDTO
from ...models.v1dex_holders_detail_response_model import V1DEXHoldersDetailResponseModel
from typing import cast



def _get_kwargs(
    *,
    body: DqueryHoldersDetailRequestDTO,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/dex/holders/detail",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> V1DEXHoldersDetailResponseModel | None:
    if response.status_code == 200:
        response_200 = V1DEXHoldersDetailResponseModel.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[V1DEXHoldersDetailResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DqueryHoldersDetailRequestDTO,

) -> Response[V1DEXHoldersDetailResponseModel]:
    r""" Get holder detail

     Get detailed information for holders detail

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/holders/detail`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        body (DqueryHoldersDetailRequestDTO): holders detail request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[V1DEXHoldersDetailResponseModel]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: DqueryHoldersDetailRequestDTO,

) -> V1DEXHoldersDetailResponseModel | None:
    r""" Get holder detail

     Get detailed information for holders detail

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/holders/detail`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        body (DqueryHoldersDetailRequestDTO): holders detail request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        V1DEXHoldersDetailResponseModel
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DqueryHoldersDetailRequestDTO,

) -> Response[V1DEXHoldersDetailResponseModel]:
    r""" Get holder detail

     Get detailed information for holders detail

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/holders/detail`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        body (DqueryHoldersDetailRequestDTO): holders detail request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[V1DEXHoldersDetailResponseModel]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DqueryHoldersDetailRequestDTO,

) -> V1DEXHoldersDetailResponseModel | None:
    r""" Get holder detail

     Get detailed information for holders detail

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
    `https://pro-api.coinmarketcap.com/public-api/v1/dex/holders/detail`. See the [Keyless Public
    API](https://coinmarketcap.com/api/documentation/pro-api-reference/keyless-public-api) for the full
    list, rate limits, and examples.

    </Callout>

    Args:
        body (DqueryHoldersDetailRequestDTO): holders detail request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        V1DEXHoldersDetailResponseModel
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
