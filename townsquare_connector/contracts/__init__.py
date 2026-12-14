"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .census_acs import CENSUS_ACS_CONTRACTS, CENSUS_ACS_LINKS
from .socrata_api import SOCRATA_API_CONTRACTS, SOCRATA_API_LINKS
from .socrata_catalog_api import (
    SOCRATA_CATALOG_API_CONTRACTS,
    SOCRATA_CATALOG_API_LINKS,
)
from .socrata_resource import SOCRATA_RESOURCE_CONTRACTS, SOCRATA_RESOURCE_LINKS

CONTRACTS = (
    *CENSUS_ACS_CONTRACTS,
    *SOCRATA_API_CONTRACTS,
    *SOCRATA_RESOURCE_CONTRACTS,
    *SOCRATA_CATALOG_API_CONTRACTS,
)
LINKS = (
    *CENSUS_ACS_LINKS,
    *SOCRATA_API_LINKS,
    *SOCRATA_RESOURCE_LINKS,
    *SOCRATA_CATALOG_API_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=("census-acs", "socrata-api", "socrata-resource", "socrata_catalog-api"),
    ),
)
