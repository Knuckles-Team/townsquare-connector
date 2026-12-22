# townsquare-connector

![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/townsquare-connector)

> MCP connector for Townsquare.

## Overview

The connector serves the Townsquare API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `census_acs5_variables` | ACS 5-year variable metadata (keyless) |
| `census_acs5_data` | ACS 5-year data for a geography. The Census API now requires a free key; pass it as the key query parameter. UNVERIFIED end to end: the route is live and answer |
| `socrata_dataset_metadata` | Dataset metadata by four-by-four id |
| `socrata_dataset_rows` | Dataset rows with legacy pagination |
| `socrata_soda3_query` | SODA 3.0 SQL-style query over a community dataset |
| `socrata_catalog_catalog_search` | Search the national Socrata open-data catalog for community datasets |
| `crime_chicago_crime_incidents` | Recorded crime incidents of one city with block, coordinates and time; filter a date range with the where parameter |
| `school_urban_school_district_performance` | District assessment proficiency for one school year and grade, optionally for one state |
| `broadband_fcc_broadband_availability` | Fixed broadband availability by census block with provider, technology code and maximum speed tier |
| `school_tiger_school_districts` | Unified school district boundaries for a state (district code, name, state, land area), attributes and optional geometry |

## Data sources

Declared in `townsquare_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `census_census_data` | `census_acs5_variables` | `CensusData` |
| `socrata_socrata_dataset` | `socrata_dataset_metadata` | `SocrataDataset` |
| `socrata_catalog_socrata_catalog_hit` | `socrata_catalog_catalog_search` | `SocrataCatalogHit` |
| `crime_chicago_crime_incident` | `crime_chicago_crime_incidents` | `CrimeIncident` |
| `school_urban_school_district` | `school_urban_school_district_performance` | `SchoolDistrict` |
| `broadband_fcc_broadband_service_area` | `broadband_fcc_broadband_availability` | `BroadbandServiceArea` |
| `school_tiger_school_district` | `school_tiger_school_districts` | `SchoolDistrict` |

## Installation

The connector is not on a package index yet, so install it from the repository.

```bash
pip install "townsquare-connector @ git+https://github.com/Knuckles-Team/townsquare-connector"
townsquare-connector --transport stdio
```

For HTTP, `townsquare-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `TOWNSQUARE_CENSUS_BASE_URL` | Endpoint | The census API base URL. |
| `TOWNSQUARE_SOCRATA_BASE_URL` | Endpoint | The socrata API base URL. |
| `TOWNSQUARE_SOCRATA_CATALOG_BASE_URL` | Endpoint | The socrata_catalog API base URL. |
| `TOWNSQUARE_CHICAGO_BASE_URL` | Endpoint | The crime_chicago API base URL. |
| `TOWNSQUARE_URBAN_BASE_URL` | Endpoint | The school_urban API base URL. |
| `TOWNSQUARE_FCC_BASE_URL` | Endpoint | The broadband_fcc API base URL. |
| `TOWNSQUARE_TIGERWEB_BASE_URL` | Endpoint | The school_tiger API base URL. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/townsquare-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/townsquare-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
