# CONN-TOWNSQUARE-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-TOWNSQUARE-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `townsquare_connector/ontology/townsquare.ttl`.

## Record classes

- `CensusData` (Census Data) rolls up onto `core:Dataset`, `core:Concept`.
  - Source `census_census_data` read by `census_acs5_variables`; the id is `id`; fields: `id` from `id`.
- `SocrataDataset` (Socrata Dataset) rolls up onto `core:Dataset`, `core:Concept`.
  - Source `socrata_socrata_dataset` read by `socrata_dataset_metadata`; the id is `id`; fields: `id` from `id`.
- `SocrataCatalogHit` (Socrata Catalog Hit) rolls up onto `core:SearchHit`, `core:Concept`.
  - Source `socrata_catalog_socrata_catalog_hit` read by `socrata_catalog_catalog_search`; the id is `id`; fields: `id` from `id`.
- `CrimeIncident` (Crime Incident) rolls up onto `core:Event`, `core:Concept`.
  - Source `crime_chicago_crime_incident` read by `crime_chicago_crime_incidents`; the id is `id`; fields: `id` from `id`, `case_number` from `case_number`, `date` from `date`, `block` from `block`, `primary_type` from `primary_type`, `latitude` from `latitude`, `longitude` from `longitude`.
- `SchoolDistrict` (School District) rolls up onto `core:Region`, `core:Concept`.
  - Source `school_urban_school_district` read by `school_urban_school_district_performance`; the id is `leaid`; fields: `leaid` from `leaid`, `lea_name` from `lea_name`, `fips` from `fips`, `year` from `year`, `math_test_pct_prof_midpt` from `math_test_pct_prof_midpt`, `read_test_pct_prof_midpt` from `read_test_pct_prof_midpt`.
  - Source `school_tiger_school_district` read by `school_tiger_school_districts`; the id is `attributes.GEOID`; fields: `leaid` from `attributes.GEOID`, `lea_name` from `attributes.NAME`, `state_fips` from `attributes.STATE`, `land_area` from `attributes.AREALAND`.
- `BroadbandServiceArea` (Broadband Service Area) rolls up onto `core:Region`, `core:Concept`.
  - Source `broadband_fcc_broadband_service_area` read by `broadband_fcc_broadband_availability`; the id is `logrecno`; fields: `logrecno` from `logrecno`, `providername` from `providername`, `techcode` from `techcode`, `maxaddown` from `maxaddown`, `maxadup` from `maxadup`, `blockcode` from `blockcode`, `stateabbr` from `stateabbr`.

## Ontology

Join properties the ontology declares:

- `communityGeography` joins `CensusData` onto the core class `Region`.
- `serviceRequestDataset` joins `SocrataDataset` onto the core class `Dataset`.
- `communityDataset` joins `SocrataDataset` onto the core class `Dataset`.
- `placeIdentity` joins `CensusData` onto the core class `GeopoliticalEntity`.
- `catalogHitIdentity` joins `SocrataCatalogHit` onto the core class `GeopoliticalEntity`.
- `settlementRegion` joins `CensusData` onto the core class `Region`.
- `incidentRegion` joins `CrimeIncident` onto the core class `Region`.
- `districtIdentity` joins `SchoolDistrict` onto the core class `GeopoliticalEntity`.
- `serviceAreaRegion` joins `BroadbandServiceArea` onto the core class `Region`.

## Identity and key fields

### CrimeIncident

Under `core:Event`. One record per recorded incident: `id` (the id), `case_number`, `date`, `block`, `primary_type`, `latitude`, `longitude`.

### SchoolDistrict

Under `core:Region`. One record per district and school year: `leaid` (the id; the Census school-district code), `lea_name`, `fips` (state), `year`, `math_test_pct_prof_midpt`, `read_test_pct_prof_midpt`.

### BroadbandServiceArea

Under `core:Region`. One record per provider and census block: `logrecno` (the id), `providername`, `techcode`, `maxaddown`, `maxadup`, `blockcode`, `stateabbr`.
