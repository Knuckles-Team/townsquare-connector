"""Tests of the Townsquare client logic. SDK behavior is tested by the SDK plugin."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from townsquare_connector.api_client import (
    BroadbandFccApi,
    CensusApi,
    CrimeChicagoApi,
    SchoolTigerApi,
    SchoolUrbanApi,
    SocrataApi,
    SocrataCatalogApi,
)
from townsquare_connector.connector_contracts import CONTRACTS

BASE = "https://provider.invalid"


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


# (client class, method, HTTP verb, path as sent, arguments, query, body)
OPERATIONS = (
    (
        CensusApi,
        "acs5_variables",
        "get",
        "/1/acs/acs5/variables.json",
        {"year": "1"},
        {},
        None,
    ),
    (
        CensusApi,
        "acs5_data",
        "get",
        "/1/acs/acs5",
        {"year": "1", "get": "x", "arg_for": "x", "key": "x"},
        {"get": "x", "for": "x", "key": "x"},
        None,
    ),
    (
        SocrataApi,
        "dataset_metadata",
        "get",
        "/api/views/1.json",
        {"dataset_id": "1"},
        {},
        None,
    ),
    (
        SocrataApi,
        "dataset_rows",
        "get",
        "/api/views/1/rows.json",
        {"dataset_id": "1", "max_row": 1, "offset": 1},
        {"maxRow": "1", "offset": "1"},
        None,
    ),
    (
        SocrataApi,
        "soda3_query",
        "get",
        "/resource/1.json",
        {"dataset_id": "1", "limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        SocrataCatalogApi,
        "catalog_search",
        "get",
        "/api/catalog/v1",
        {"q": "x", "limit": 1, "cursor": "x"},
        {"q": "x", "limit": "1", "cursor": "x"},
        None,
    ),
    (
        CrimeChicagoApi,
        "crime_incidents",
        "get",
        "/resource/ijzp-q8t2.json",
        {"limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        SchoolUrbanApi,
        "school_district_performance",
        "get",
        "/api/v1/school-districts/edfacts/assessments/1/1/",
        {"year": "1", "grade": "1", "fips": 1, "page": 1},
        {"fips": "1", "page": "1"},
        None,
    ),
    (
        BroadbandFccApi,
        "broadband_availability",
        "get",
        "/resource/hicn-aujz.json",
        {"limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        SchoolTigerApi,
        "school_districts",
        "get",
        "/arcgis/rest/services/TIGERweb/School/MapServer/0/query",
        {
            "where": "x",
            "return_geometry": True,
            "result_offset": 1,
            "result_record_count": 1,
        },
        {
            "where": "x",
            "returnGeometry": "true",
            "resultOffset": "1",
            "resultRecordCount": "1",
            "f": "json",
            "outFields": "*",
        },
        None,
    ),
)

# (status, refusal code) an error reply maps to
MAPPED = (
    (429, "RATE_LIMITED"),
    (401, "AUTH_FAILED"),
    (403, "AUTH_FAILED"),
    (404, "NOT_FOUND"),
    (400, "INVALID_ARGUMENT"),
    (422, "INVALID_ARGUMENT"),
)

# (failure, refusal code) a transport failure maps to
TRANSPORT = (
    (httpx.TimeoutException, "TIMEOUT"),
    (httpx.ConnectError, "UPSTREAM_UNAVAILABLE"),
)


# spec: CONN-TOWNSQUARE-CONNECTOR-R001
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R001")
@pytest.mark.parametrize("case", OPERATIONS)
def test_each_operation_calls_its_endpoint(case):
    client, name, verb, path, args, query, body = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    getattr(client(_client(handler)), name)(**args)
    (request,) = calls
    assert request.method == verb.upper()
    assert request.url.path == path
    assert dict(request.url.params) == query
    if body is None:
        assert request.content == b""
    else:
        assert json.loads(request.content) == body


# spec: CONN-TOWNSQUARE-CONNECTOR-R002
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R002")
@pytest.mark.parametrize("status,code", MAPPED)
def test_an_error_reply_refuses_with_its_typed_code(status, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        return httpx.Response(status, json={"error": "the provider refused the call"})

    client = CensusApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-TOWNSQUARE-CONNECTOR-R002
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R002")
@pytest.mark.parametrize("failure,code", TRANSPORT)
def test_a_transport_failure_refuses_with_its_typed_code(failure, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        raise failure("the provider never answered")

    client = CensusApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-TOWNSQUARE-CONNECTOR-R002
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"


# (client class, method, arguments with one guarded argument out of bounds)
BREACHES = (
    (
        CrimeChicagoApi,
        "crime_incidents",
        {"limit": 50001, "offset": 1, "where": "x", "order": "x"},
    ),
    (
        SchoolTigerApi,
        "school_districts",
        {
            "where": "x",
            "return_geometry": True,
            "result_offset": 1,
            "result_record_count": 2001,
        },
    ),
)


# spec: CONN-TOWNSQUARE-CONNECTOR-R002
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R002")
@pytest.mark.parametrize("case", BREACHES)
def test_a_guarded_argument_out_of_bounds_refuses_before_any_request(case):
    client, name, args = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    with pytest.raises(RefusalError) as error:
        getattr(client(_client(handler)), name)(**args)
    assert error.value.reason == "INVALID_ARGUMENT"
    assert calls == []


# (client class, method, arguments with the path argument empty)
GUARDED = (
    (CensusApi, "acs5_variables", {"year": ""}),
    (CensusApi, "acs5_data", {"year": "", "get": "x", "arg_for": "x", "key": "x"}),
    (SocrataApi, "dataset_metadata", {"dataset_id": ""}),
    (SocrataApi, "dataset_rows", {"dataset_id": "", "max_row": 1, "offset": 1}),
    (
        SocrataApi,
        "soda3_query",
        {"dataset_id": "", "limit": 1, "offset": 1, "where": "x", "order": "x"},
    ),
    (
        SchoolUrbanApi,
        "school_district_performance",
        {"year": "", "grade": "", "fips": 1, "page": 1},
    ),
)


# spec: CONN-TOWNSQUARE-CONNECTOR-R002
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R002")
@pytest.mark.parametrize("case", GUARDED)
def test_an_empty_id_refuses_with_not_found(case):
    client, name, args = case
    declared = {
        refusal.code
        for contract in CONTRACTS
        for step in contract.steps
        for refusal in step.refusals
    }
    assert "NOT_FOUND" in declared
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    with pytest.raises(RefusalError) as error:
        getattr(client(_client(handler)), name)(**args)
    assert error.value.reason == "NOT_FOUND"
    assert calls == []
