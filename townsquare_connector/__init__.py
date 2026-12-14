"""MCP connector for Townsquare."""

from scion_sdk.connector import Connector

from .api_client import CensusApi, SocrataApi, SocrataCatalogApi
from .auth import get_census_client, get_socrata_catalog_client, get_socrata_client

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
    ),
    instructions="Operate Townsquare. Read before you change; confirm before you delete.",
)
