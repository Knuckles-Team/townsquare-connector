"""The place each Townsquare upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import (
    BroadbandFccApi,
    CensusApi,
    CrimeChicagoApi,
    SchoolTigerApi,
    SchoolUrbanApi,
    SocrataApi,
    SocrataCatalogApi,
)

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

_crime_chicago_http = client_factory(
    url_env="TOWNSQUARE_CHICAGO_BASE_URL",
    auth=NoAuth(),
    tls="crime_chicago",
    delegation=True,
)

_school_urban_http = client_factory(
    url_env="TOWNSQUARE_URBAN_BASE_URL",
    auth=NoAuth(),
    tls="school_urban",
    delegation=True,
)

_broadband_fcc_http = client_factory(
    url_env="TOWNSQUARE_FCC_BASE_URL",
    auth=NoAuth(),
    tls="broadband_fcc",
    delegation=True,
)

_school_tiger_http = client_factory(
    url_env="TOWNSQUARE_TIGERWEB_BASE_URL",
    auth=NoAuth(),
    tls="school_tiger",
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


def get_crime_chicago_client() -> CrimeChicagoApi:
    """Return the crime_chicago client over the SDK-governed HTTP client."""
    return CrimeChicagoApi(_crime_chicago_http())


def get_school_urban_client() -> SchoolUrbanApi:
    """Return the school_urban client over the SDK-governed HTTP client."""
    return SchoolUrbanApi(_school_urban_http())


def get_broadband_fcc_client() -> BroadbandFccApi:
    """Return the broadband_fcc client over the SDK-governed HTTP client."""
    return BroadbandFccApi(_broadband_fcc_http())


def get_school_tiger_client() -> SchoolTigerApi:
    """Return the school_tiger client over the SDK-governed HTTP client."""
    return SchoolTigerApi(_school_tiger_http())
