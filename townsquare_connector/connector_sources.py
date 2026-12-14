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
)
