# CONN-TOWNSQUARE-CONNECTOR — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `townsquare_connector/__init__.py:24` declares the SDK `Connector` over the brief's clients, one prefix per upstream.
- Caller: each served tool calls `townsquare_connector/api_client.py:67` (the brief's operations).
- Guard: `townsquare_connector/api_client.py:61` refuses an empty id before any request.
- Client: `townsquare_connector/auth.py:19` builds the SDK-governed HTTP client of each upstream.
- Contract: `townsquare_connector/connector_contracts.py:9` re-exports the served tuples; the declarations live one module per resource in `townsquare_connector/contracts/`, each step declaring the refusals its call can produce.
- Source declaration: `townsquare_connector/connector_sources.py:7` holds the declared sources.
- Ontology: `townsquare_connector/ontology/townsquare.ttl:10` declares the record classes with their catalog parents and the join properties.
- Tests: `tests/test_api_client.py:154` binds row `CONN-TOWNSQUARE-CONNECTOR-R001`.
- Existing rows: `CONN-TOWNSQUARE-CONNECTOR-R001`, `CONN-TOWNSQUARE-CONNECTOR-R002`, `CONN-TOWNSQUARE-CONNECTOR-R003` in [requirements.md](requirements.md).
- Test of the guard: `tests/test_api_client.py:270` binds row `CONN-TOWNSQUARE-CONNECTOR-R002`.
- Refusals: `tests/test_api_client.py:205` binds row `CONN-TOWNSQUARE-CONNECTOR-R002` over every contract step.
- Join test: `tests/test_ontology.py:29` binds row `CONN-TOWNSQUARE-CONNECTOR-R003`.
- Cross-repo row: `SCION-CONNECTOR-CONTROL-R019.1` (the SDK components the connector builds on).

## Assumptions

- A-1: The upstreams, their auth and their operations come from the connector brief. Status: decided D-1. Decision: the SDK client factory owns transport, authentication and TLS of each upstream.
- A-2: The operations are the brief's real ones. Status: decided D-2. Decision: extend the operations and the rows in the same change.
- A-3: An empty id is the one input the connector guards. Status: resolved-by-fact `townsquare_connector/api_client.py:61`. Decision: guard that one input and let the provider refuse the rest.

## Gap sweep

- crud: `CONN-TOWNSQUARE-CONNECTOR-R001`
- consumers: `CONN-TOWNSQUARE-CONNECTOR-R001`
- config: n/a: each upstream owns its base-URL and credential variables through the SDK client factory
- docs: n/a: README and packaged skills describe the tools; no row owns prose
- observability: n/a: the SDK serve path owns trace events and metrics for every tool
- security-privacy: `CONN-TOWNSQUARE-CONNECTOR-R002`
- performance: n/a: one provider request per call, bounded by the SDK client
- deploy: n/a: the SDK and pipelines own images and rendering
- non-goals: `CONN-TOWNSQUARE-CONNECTOR-R001`

## Contradictions

- same-repo: none found against the rows of this repository
- cross-repo-index: none found with `pipelines-hook spec-id-index`; re-run it once the index is available
- constitution: none found
- ecosystem-boundaries: none found; the connector owns calls and mappings only

## Decisions

- D-1: The brief names the upstreams and their auth; the SDK client factory owns the wire.
- D-2: The generated operations are the brief's; the connector author extends the rows in the same change.
- D-3: The fleet joins are stated in the spec and the join properties are declared in the ontology.

## Alternatives

- One generic tool with an action argument. Rejected: each operation is its own tool so risk classes and approvals attach to one operation.
- A hand-written HTTP client. Rejected: the SDK client factory owns authentication, TLS, retries and rotation.
- Declare the join classes in another connector's pack. Rejected: the fleet joins classes through the catalog parents and the join properties this pack declares.

## Review

- Author: the scaffold, from the sample operations; the authoring agent replaces this line with its own name
- Reviewer: pending. A different agent must run `spec-red-team`, replace this line with its own name and close every finding it records; the scaffold never claims a review happened

## Surface verification of R004, R005 and R006

- R004 incidents: served over one city's keyless open-data portal. `crime_agency_summary` stays refused: the national agency summary API answers HTTP 403 with `API_KEY_MISSING` without a registered key, so the call refuses `UPSTREAM_UNAVAILABLE`.
- R005 districts: boundaries from the national map service (dotted id `attributes.GEOID`) and performance from the public education data portal are both served.
- R006 availability: served over the regulator's legacy fixed-broadband deployment dataset on its open-data portal (a past reporting vintage, by census block). `broadband_service_areas` stays refused: the current national broadband map API answers HTTP 401 Unauthorized (`listAsOfDates`) and its published-filing path answers HTTP 403, so the call refuses `UPSTREAM_UNAVAILABLE`.

## Surface verification and open parts of R004, R005 and R006

- R004 incidents: delivered over one city's keyless open-data portal (incident id, time, block and coordinates). There is no national keyless incident API. `crime_agency_summary` stays open: the national agency summary API answers `API_KEY_MISSING` (403) without a registered key, so the surface is unavailable to a keyless connector and the row's `UPSTREAM_UNAVAILABLE` refusal applies.
- R005 performance: delivered over the public education data portal (district proficiency by school year and grade, keyed by the 7-digit district code). `school_districts` boundaries stay open: the national map service serves boundary polygons (verified), but the record id sits at `attributes.GEOID` and a typed source reads its id by a flat key, so a boundary source cannot declare a usable id. This is a builder gap (`id_field` accepts no dotted path); the row stays open until it closes.
- R006 availability: delivered over the regulator's legacy fixed-broadband deployment dataset on its open-data portal (provider, technology code, speed tier by census block). That dataset is a past reporting vintage, not the current national map. `broadband_service_areas` stays open: the current national broadband map API answers 401 Unauthorized without credentials and its web path answers 403, so the surface is unavailable and the row's refusal applies.
