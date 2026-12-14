---
name: townsquare-operations
skill_type: skill
domain: connector
description: Operate Townsquare through its MCP tools. Use when reading or changing Townsquare records.
---

# Townsquare operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Census
- `census_acs5_variables`: read. ACS 5-year variable metadata (keyless).
- `census_acs5_data`: read. ACS 5-year data for a geography. The Census API now requires a free key; pass it as the key query parameter. UNVERIFIED end to end: the route is live and answer.

## Socrata
- `socrata_dataset_metadata`: read. Dataset metadata by four-by-four id.
- `socrata_dataset_rows`: read. Dataset rows with legacy pagination.
- `socrata_soda3_query`: read. SODA 3.0 SQL-style query over a community dataset.

## Socrata Catalog
- `socrata_catalog_catalog_search`: read. Search the national Socrata open-data catalog for community datasets.

## Crime Chicago
- `crime_chicago_crime_incidents`: read. Recorded crime incidents of one city with block, coordinates and time; filter a date range with the where parameter.

## School Urban
- `school_urban_school_district_performance`: read. District assessment proficiency for one school year and grade, optionally for one state.

## Broadband Fcc
- `broadband_fcc_broadband_availability`: read. Fixed broadband availability by census block with provider, technology code and maximum speed tier.

## School Tiger
- `school_tiger_school_districts`: read. Unified school district boundaries for a state (district code, name, state, land area), attributes and optional geometry.
