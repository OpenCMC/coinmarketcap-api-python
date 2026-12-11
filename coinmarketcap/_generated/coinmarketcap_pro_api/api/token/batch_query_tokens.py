from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.dquery_batch_token_request_dto import DqueryBatchTokenRequestDTO
from ...models.v1dex_tokens_batch_query_response_model import V1DEXTokensBatchQueryResponseModel
from typing import cast



def _get_kwargs(
    *,
    body: DqueryBatchTokenRequestDTO,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/dex/tokens/batch-query",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> V1DEXTokensBatchQueryResponseModel | None:
    if response.status_code == 200:
        response_200 = V1DEXTokensBatchQueryResponseModel.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[V1DEXTokensBatchQueryResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DqueryBatchTokenRequestDTO,

) -> Response[V1DEXTokensBatchQueryResponseModel]:
    """ Batch query tokens

     Query multiple tokens in one request

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Builder
      - Startup
      - Growth
      - Professional
      - Enterprise

    Args:
        body (DqueryBatchTokenRequestDTO): Batch token query request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[V1DEXTokensBatchQueryResponseModel]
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
    body: DqueryBatchTokenRequestDTO,

) -> V1DEXTokensBatchQueryResponseModel | None:
    """ Batch query tokens

     Query multiple tokens in one request

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Builder
      - Startup
      - Growth
      - Professional
      - Enterprise

    Args:
        body (DqueryBatchTokenRequestDTO): Batch token query request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        V1DEXTokensBatchQueryResponseModel
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DqueryBatchTokenRequestDTO,

) -> Response[V1DEXTokensBatchQueryResponseModel]:
    """ Batch query tokens

     Query multiple tokens in one request

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Builder
      - Startup
      - Growth
      - Professional
      - Enterprise

    Args:
        body (DqueryBatchTokenRequestDTO): Batch token query request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[V1DEXTokensBatchQueryResponseModel]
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
    body: DqueryBatchTokenRequestDTO,

) -> V1DEXTokensBatchQueryResponseModel | None:
    """ Batch query tokens

     Query multiple tokens in one request

      **This endpoint is available on the following [API
    plans](https://coinmarketcap.com/api/pricing/):**
      - Builder
      - Startup
      - Growth
      - Professional
      - Enterprise

    Args:
        body (DqueryBatchTokenRequestDTO): Batch token query request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        V1DEXTokensBatchQueryResponseModel
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
