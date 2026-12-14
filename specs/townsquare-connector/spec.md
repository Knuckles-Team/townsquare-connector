# CONN-TOWNSQUARE-CONNECTOR — Townsquare connector

Owner: townsquare-connector.

## Outcome

The Townsquare connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Townsquare.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Townsquare operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Townsquare tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Townsquare upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Townsquare record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which townsquare communities and census geographies fall inside the flood hazard zones and storm tracks that breakwater maps?

- Join keys: census geography geographies to NFHL zones and gauge geography
- OWL: CensusData communityGeography core:Region; SocrataDataset serviceRequestDataset core:Dataset
- SHACL: every community dataset names its geography
- UQL: SELECT ?c ?r WHERE { ?c a ts:CensusData ; ts:communityGeography ?r }

The join properties the ontology declares for this question:

- `:communityGeography` joins `:CensusData` onto the declared core class `core:Region`.
- `:serviceRequestDataset` joins `:SocrataDataset` onto the declared core class `core:Dataset`.

### CQ-2 Which townsquare communities correspond to the parcels, permits and appraisal records that deedline holds for the same addresses?

- Join keys: addresses and census block geographies to parcel ids and permit records
- OWL: SocrataDataset communityDataset core:Dataset
- SHACL: every community dataset names the jurisdiction it serves
- UQL: SELECT ?s ?d WHERE { ?s a ts:SocrataDataset ; ts:communityDataset ?d }

The join properties the ontology declares for this question:

- `:communityDataset` joins `:SocrataDataset` onto the declared core class `core:Dataset`.

### CQ-3 Which townsquare communities carry the identities and place facts that concordance resolves for the same names?

- Join keys: county, place and census tract names and FIPS codes to QIDs
- OWL: CensusData placeIdentity core:GeopoliticalEntity; SocrataCatalogHit catalogHitIdentity core:GeopoliticalEntity
- SHACL: every community geography names its geopolitical identity
- UQL: SELECT ?c ?g WHERE { ?c a ts:CensusData ; ts:placeIdentity ?g }

The join properties the ontology declares for this question:

- `:placeIdentity` joins `:CensusData` onto the declared core class `core:GeopoliticalEntity`.
- `:catalogHitIdentity` joins `:SocrataCatalogHit` onto the declared core class `core:GeopoliticalEntity`.

### CQ-4 Where do townsquare communities overlap the protected species ranges and wetlands that fieldguide and stratigraph map?

- Join keys: community geography to species range and wetland polygons
- OWL: CensusData settlementRegion core:Region
- SHACL: every settlement geography names its region
- UQL: SELECT ?c ?r WHERE { ?c a ts:CensusData ; ts:settlementRegion ?r }

The join properties the ontology declares for this question:

- `:settlementRegion` joins `:CensusData` onto the declared core class `core:Region`.

### CQ-5 Which townsquare crime incidents fall on the parcels and permit addresses that deedline holds?

- Join keys: incident block address and coordinates to parcel and permit addresses
- OWL: CrimeIncident incidentRegion core:Region
- SHACL: every incident names its place and time
- UQL: SELECT ?i ?r WHERE { ?i a ts:CrimeIncident ; ts:incidentRegion ?r }

The join properties the ontology declares for this question:

- `:incidentRegion` joins `:CrimeIncident` onto the declared core class `core:Region`.

### CQ-6 Which townsquare school districts resolve to the place identities that concordance catalogs?

- Join keys: district id and state code to place identities
- OWL: SchoolDistrict districtIdentity core:GeopoliticalEntity
- SHACL: every school district record names its state
- UQL: SELECT ?d ?g WHERE { ?d a ts:SchoolDistrict ; ts:districtIdentity ?g }

The join properties the ontology declares for this question:

- `:districtIdentity` joins `:SchoolDistrict` onto the declared core class `core:GeopoliticalEntity`.

### CQ-7 Which townsquare broadband service areas cover the census blocks of the parcels that deedline holds?

- Join keys: census block code to parcel geography
- OWL: BroadbandServiceArea serviceAreaRegion core:Region
- SHACL: every broadband record names its census block and provider
- UQL: SELECT ?b ?r WHERE { ?b a ts:BroadbandServiceArea ; ts:serviceAreaRegion ?r }

The join properties the ontology declares for this question:

- `:serviceAreaRegion` joins `:BroadbandServiceArea` onto the declared core class `core:Region`.
