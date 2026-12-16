from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.azure_federation_response import AzureFederationResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/providers/azure/federation",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | AzureFederationResponse | None:
    if response.status_code == 200:
        response_200 = AzureFederationResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = ApiError.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ApiError.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ApiError.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | AzureFederationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ApiError | AzureFederationResponse]:
    """Provision the Azure federated credential values

     Returns the issuer, subject and audience of the federated identity credential an Azure app
    registration adds to trust Costfluent for this organization, so the connection needs no client
    secret. Creates the organization's signing identity on the first call. Idempotent.

    Needs an organization token with `manageProviders`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | AzureFederationResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ApiError | AzureFederationResponse | None:
    """Provision the Azure federated credential values

     Returns the issuer, subject and audience of the federated identity credential an Azure app
    registration adds to trust Costfluent for this organization, so the connection needs no client
    secret. Creates the organization's signing identity on the first call. Idempotent.

    Needs an organization token with `manageProviders`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | AzureFederationResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ApiError | AzureFederationResponse]:
    """Provision the Azure federated credential values

     Returns the issuer, subject and audience of the federated identity credential an Azure app
    registration adds to trust Costfluent for this organization, so the connection needs no client
    secret. Creates the organization's signing identity on the first call. Idempotent.

    Needs an organization token with `manageProviders`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | AzureFederationResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ApiError | AzureFederationResponse | None:
    """Provision the Azure federated credential values

     Returns the issuer, subject and audience of the federated identity credential an Azure app
    registration adds to trust Costfluent for this organization, so the connection needs no client
    secret. Creates the organization's signing identity on the first call. Idempotent.

    Needs an organization token with `manageProviders`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | AzureFederationResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
