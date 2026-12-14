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
    DataLocation(
        "crime_chicago_crime_incident",
        ("CrimeIncident",),
        "TOWNSQUARE_CHICAGO_BASE_URL",
        "crime_chicago_crime_incidents",
        federation_key="id",
    ),
    DataLocation(
        "school_urban_school_district",
        ("SchoolDistrict",),
        "TOWNSQUARE_URBAN_BASE_URL",
        "school_urban_school_district_performance",
        federation_key="id",
    ),
    DataLocation(
        "broadband_fcc_broadband_service_area",
        ("BroadbandServiceArea",),
        "TOWNSQUARE_FCC_BASE_URL",
        "broadband_fcc_broadband_availability",
        federation_key="id",
    ),
    DataLocation(
        "school_tiger_school_district",
        ("SchoolDistrict",),
        "TOWNSQUARE_TIGERWEB_BASE_URL",
        "school_tiger_school_districts",
        federation_key="id",
    ),
)
