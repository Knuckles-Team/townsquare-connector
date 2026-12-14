"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "census_census_data",
        ("CensusData",),
        "TOWNSQUARE_CENSUS_BASE_URL",
        "census_acs5_variables",
        federation_key="id",
    ),
    DataLocation(
        "socrata_socrata_dataset",
        ("SocrataDataset",),
        "TOWNSQUARE_SOCRATA_BASE_URL",
        "socrata_dataset_metadata",
        federation_key="id",
    ),
    DataLocation(
        "socrata_catalog_socrata_catalog_hit",
        ("SocrataCatalogHit",),
        "TOWNSQUARE_SOCRATA_CATALOG_BASE_URL",
        "socrata_catalog_catalog_search",
        federation_key="id",
    ),
)
