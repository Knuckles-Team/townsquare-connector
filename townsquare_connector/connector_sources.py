"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="census_acs5_variables",
        source_id="census_census_data",
        record_type="CensusData",
        id_field="id",
        ontology_class="CensusData",
        fields={"id": "id"},
    ),
    source_meta(
        tool="socrata_dataset_metadata",
        source_id="socrata_socrata_dataset",
        record_type="SocrataDataset",
        id_field="id",
        ontology_class="SocrataDataset",
        fields={"id": "id"},
    ),
    source_meta(
        tool="socrata_catalog_catalog_search",
        source_id="socrata_catalog_socrata_catalog_hit",
        record_type="SocrataCatalogHit",
        id_field="id",
        ontology_class="SocrataCatalogHit",
        fields={"id": "id"},
    ),
    source_meta(
        tool="crime_chicago_crime_incidents",
        source_id="crime_chicago_crime_incident",
        record_type="CrimeIncident",
        id_field="id",
        ontology_class="CrimeIncident",
        fields={
            "id": "id",
            "case_number": "case_number",
            "date": "date",
            "block": "block",
            "primary_type": "primary_type",
            "latitude": "latitude",
            "longitude": "longitude",
        },
    ),
    source_meta(
        tool="school_urban_school_district_performance",
        source_id="school_urban_school_district",
        record_type="SchoolDistrict",
        id_field="leaid",
        ontology_class="SchoolDistrict",
        fields={
            "leaid": "leaid",
            "lea_name": "lea_name",
            "fips": "fips",
            "year": "year",
            "math_test_pct_prof_midpt": "math_test_pct_prof_midpt",
            "read_test_pct_prof_midpt": "read_test_pct_prof_midpt",
        },
        records_path="results",
    ),
    source_meta(
        tool="broadband_fcc_broadband_availability",
        source_id="broadband_fcc_broadband_service_area",
        record_type="BroadbandServiceArea",
        id_field="logrecno",
        ontology_class="BroadbandServiceArea",
        fields={
            "logrecno": "logrecno",
            "providername": "providername",
            "techcode": "techcode",
            "maxaddown": "maxaddown",
            "maxadup": "maxadup",
            "blockcode": "blockcode",
            "stateabbr": "stateabbr",
        },
    ),
    source_meta(
        tool="school_tiger_school_districts",
        source_id="school_tiger_school_district",
        record_type="SchoolDistrict",
        id_field="attributes.GEOID",
        ontology_class="SchoolDistrict",
        fields={
            "leaid": "attributes.GEOID",
            "lea_name": "attributes.NAME",
            "state_fips": "attributes.STATE",
            "land_area": "attributes.AREALAND",
        },
        records_path="features",
    ),
)
