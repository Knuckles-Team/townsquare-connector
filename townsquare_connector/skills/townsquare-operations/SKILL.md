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
