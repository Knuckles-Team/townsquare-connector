"""MCP connector for Townsquare."""

from scion_sdk.connector import Connector

from .api_client import (
    BroadbandFccApi,
    CensusApi,
    CrimeChicagoApi,
    SchoolTigerApi,
    SchoolUrbanApi,
    SocrataApi,
    SocrataCatalogApi,
)
from .auth import (
    get_broadband_fcc_client,
    get_census_client,
    get_crime_chicago_client,
    get_school_tiger_client,
    get_school_urban_client,
    get_socrata_catalog_client,
    get_socrata_client,
)

connector = Connector(
    api=CensusApi,
    get_client=get_census_client,
    tool_prefix="census",
    verbose_targets=(
        {
            "client_cls": SocrataApi,
            "get_client": get_socrata_client,
            "prefix": "socrata",
        },
        {
            "client_cls": SocrataCatalogApi,
            "get_client": get_socrata_catalog_client,
            "prefix": "socrata_catalog",
        },
        {
            "client_cls": CrimeChicagoApi,
            "get_client": get_crime_chicago_client,
            "prefix": "crime_chicago",
        },
        {
            "client_cls": SchoolUrbanApi,
            "get_client": get_school_urban_client,
            "prefix": "school_urban",
        },
        {
            "client_cls": BroadbandFccApi,
            "get_client": get_broadband_fcc_client,
            "prefix": "broadband_fcc",
        },
        {
            "client_cls": SchoolTigerApi,
            "get_client": get_school_tiger_client,
            "prefix": "school_tiger",
        },
    ),
    instructions="Operate Townsquare. Read before you change; confirm before you delete.",
)
