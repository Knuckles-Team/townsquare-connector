# CONN-TOWNSQUARE-CONNECTOR data model

The ontology pack `townsquare_connector/ontology/townsquare.ttl` declares each record class under a core class. The declared sources in `townsquare_connector/connector_sources.py` map each response field onto the record.

## CrimeIncident

Under `core:Event`. One record per recorded incident: `id` (the id), `case_number`, `date`, `block`, `primary_type`, `latitude`, `longitude`.

## SchoolDistrict

Under `core:Region`. One record per district and school year: `leaid` (the id; the Census school-district code), `lea_name`, `fips` (state), `year`, `math_test_pct_prof_midpt`, `read_test_pct_prof_midpt`.

## BroadbandServiceArea

Under `core:Region`. One record per provider and census block: `logrecno` (the id), `providername`, `techcode`, `maxaddown`, `maxadup`, `blockcode`, `stateabbr`.
