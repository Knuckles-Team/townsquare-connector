"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .broadband_fcc_resource import (
    BROADBAND_FCC_RESOURCE_CONTRACTS,
    BROADBAND_FCC_RESOURCE_LINKS,
)
from .census_acs import CENSUS_ACS_CONTRACTS, CENSUS_ACS_LINKS
from .crime_chicago_resource import (
    CRIME_CHICAGO_RESOURCE_CONTRACTS,
    CRIME_CHICAGO_RESOURCE_LINKS,
)
from .school_tiger_arcgis import (
    SCHOOL_TIGER_ARCGIS_CONTRACTS,
    SCHOOL_TIGER_ARCGIS_LINKS,
)
from .school_urban_api import SCHOOL_URBAN_API_CONTRACTS, SCHOOL_URBAN_API_LINKS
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
    *CRIME_CHICAGO_RESOURCE_CONTRACTS,
    *SCHOOL_URBAN_API_CONTRACTS,
    *BROADBAND_FCC_RESOURCE_CONTRACTS,
    *SCHOOL_TIGER_ARCGIS_CONTRACTS,
)
LINKS = (
    *CENSUS_ACS_LINKS,
    *SOCRATA_API_LINKS,
    *SOCRATA_RESOURCE_LINKS,
    *SOCRATA_CATALOG_API_LINKS,
    *CRIME_CHICAGO_RESOURCE_LINKS,
    *SCHOOL_URBAN_API_LINKS,
    *BROADBAND_FCC_RESOURCE_LINKS,
    *SCHOOL_TIGER_ARCGIS_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=(
            "census-acs",
            "socrata-api",
            "socrata-resource",
            "socrata_catalog-api",
            "crime_chicago-resource",
            "school_urban-api",
            "broadband_fcc-resource",
            "school_tiger-arcgis",
        ),
    ),
)
