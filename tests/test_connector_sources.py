"""Tests of the typed record sources: each declared field map reads a recorded page.

The pages are trimmed copies of the documented reply shapes of the public datasets; no test
opens a socket.
"""

import pytest
from scion_sdk.ingest.source_metadata import META_KEY

from townsquare_connector.connector_sources import SOURCES

INCIDENTS = [
    {
        "id": "14410693",
        "case_number": "JK514555",
        "date": "2026-12-06T00:00:00.000",
        "block": "043XX S SAWYER AVE",
        "primary_type": "MOTOR VEHICLE THEFT",
        "latitude": "41.814402666",
        "longitude": "-87.705446736",
    }
]
DISTRICT_PAGE = {
    "count": 844,
    "results": [
        {
            "leaid": "1700001",
            "lea_name": "River Ridge CUSD 210",
            "fips": 17,
            "year": 2018,
            "math_test_pct_prof_midpt": 44.5,
            "read_test_pct_prof_midpt": 34.5,
        }
    ],
}
BROADBAND = [
    {
        "logrecno": "59394258",
        "providername": "HNS License Sub, LLC",
        "techcode": "60",
        "maxaddown": "25",
        "maxadup": "3",
        "blockcode": "292198202021198",
        "stateabbr": "MO",
    }
]


def _declared(source_id):
    entries = [entry for meta in SOURCES for entry in meta[META_KEY]]
    return next(entry for entry in entries if entry["source_id"] == source_id)


def _records(source_id, page):
    """One declared record per row: the id from the declared id field, every mapped field read."""
    spec = _declared(source_id)
    rows = page[spec["records_path"]] if spec.get("records_path") else page
    out = []
    for row in rows:
        identifier = row.get(spec["id_field"])
        assert identifier, (
            f"{source_id}: the declared id field {spec['id_field']!r} is absent from the row"
        )
        out.append(
            (
                str(identifier),
                {name: row[path] for name, path in spec["mapping"]["fields"].items()},
            )
        )
    return spec, out


# spec: CONN-TOWNSQUARE-CONNECTOR-R004
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R004")
def test_incident_source_maps_place_and_time():
    spec, rows = _records("crime_chicago_crime_incident", INCIDENTS)
    assert spec["record_type"] == "CrimeIncident"
    ((identifier, record),) = rows
    assert identifier == "14410693"
    assert record["date"].startswith("2026-12-06")
    assert (record["latitude"], record["longitude"]) == (
        "41.814402666",
        "-87.705446736",
    )
    assert record["block"] == "043XX S SAWYER AVE"


# spec: CONN-TOWNSQUARE-CONNECTOR-R005
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R005")
def test_school_district_source_maps_performance_records():
    spec, rows = _records("school_urban_school_district", DISTRICT_PAGE)
    assert spec["record_type"] == "SchoolDistrict"
    assert spec["records_path"] == "results"
    ((identifier, record),) = rows
    assert identifier == "1700001"
    assert record["math_test_pct_prof_midpt"] == 44.5
    assert record["lea_name"] == "River Ridge CUSD 210"


# spec: CONN-TOWNSQUARE-CONNECTOR-R006
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R006")
def test_broadband_source_maps_provider_technology_and_speed_tier():
    spec, rows = _records("broadband_fcc_broadband_service_area", BROADBAND)
    assert spec["record_type"] == "BroadbandServiceArea"
    ((identifier, record),) = rows
    assert identifier == "59394258"
    assert record["providername"] == "HNS License Sub, LLC"
    assert (record["techcode"], record["maxaddown"], record["maxadup"]) == (
        "60",
        "25",
        "3",
    )
