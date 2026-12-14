"""The place each Townsquare upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import CensusApi, SocrataApi, SocrataCatalogApi

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_census_http = client_factory(
    url_env="TOWNSQUARE_CENSUS_BASE_URL",
    auth=NoAuth(),
    tls="census",
    delegation=True,
)

_socrata_http = client_factory(
    url_env="TOWNSQUARE_SOCRATA_BASE_URL",
    auth=NoAuth(),
    tls="socrata",
    delegation=True,
)

_socrata_catalog_http = client_factory(
    url_env="TOWNSQUARE_SOCRATA_CATALOG_BASE_URL",
    auth=NoAuth(),
    tls="socrata_catalog",
    delegation=True,
)


def get_census_client() -> CensusApi:
    """Return the census client over the SDK-governed HTTP client."""
    return CensusApi(_census_http())


def get_socrata_client() -> SocrataApi:
    """Return the socrata client over the SDK-governed HTTP client."""
    return SocrataApi(_socrata_http())


def get_socrata_catalog_client() -> SocrataCatalogApi:
    """Return the socrata_catalog client over the SDK-governed HTTP client."""
    return SocrataCatalogApi(_socrata_catalog_http())
