"""The Townsquare API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _send(call: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return _result(response)


def _require_range(
    value: Any, name: str, minimum: float | None, maximum: float | None
) -> None:
    """Refuse a number outside its declared range before any request."""
    if value is None:
        return
    if minimum is not None and value < minimum:
        raise RefusalError(
            "INVALID_ARGUMENT", f"the argument {name} is below its minimum {minimum}"
        )
    if maximum is not None and value > maximum:
        raise RefusalError(
            "INVALID_ARGUMENT", f"the argument {name} is above its maximum {maximum}"
        )


def _require_id(value: Any, name: str = "id") -> None:
    """Refuse an empty path argument with the code `connector_contracts.py` declares, before any request."""
    if value is None or value == "":
        raise RefusalError("NOT_FOUND", f"the {name} is empty, so no record has it")


class CensusApi:
    """One method per Townsquare Census API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def acs5_variables(self, year: str) -> dict[str, Any]:
        """GET /{year}/acs/acs5/variables.json: ACS 5-year variable metadata (keyless)."""
        _require_id(year, "year")
        return _send(
            self._http.get,
            f"/{year}/acs/acs5/variables.json",
        )

    def acs5_data(
        self,
        year: str,
        get: str | None = None,
        arg_for: str | None = None,
        key: str | None = None,
    ) -> dict[str, Any]:
        """GET /{year}/acs/acs5: ACS 5-year data for a geography. The Census API now requires a free key; pass it as the key query parameter. UNVERIFIED end to end: the route is live and answer."""
        _require_id(year, "year")
        return _send(
            self._http.get,
            f"/{year}/acs/acs5",
            params=_compact({"get": get, "for": arg_for, "key": key}),
        )


class SocrataApi:
    """One method per Townsquare Socrata API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def dataset_metadata(self, dataset_id: str) -> dict[str, Any]:
        """GET /api/views/{dataset_id}.json: Dataset metadata by four-by-four id."""
        _require_id(dataset_id, "dataset_id")
        return _send(
            self._http.get,
            f"/api/views/{dataset_id}.json",
        )

    def dataset_rows(
        self, dataset_id: str, max_row: int | None = None, offset: int | None = None
    ) -> dict[str, Any]:
        """GET /api/views/{dataset_id}/rows.json: Dataset rows with legacy pagination."""
        _require_id(dataset_id, "dataset_id")
        return _send(
            self._http.get,
            f"/api/views/{dataset_id}/rows.json",
            params=_compact({"maxRow": max_row, "offset": offset}),
        )

    def soda3_query(
        self,
        dataset_id: str,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/{dataset_id}.json: SODA 3.0 SQL-style query over a community dataset."""
        _require_id(dataset_id, "dataset_id")
        return _send(
            self._http.get,
            f"/resource/{dataset_id}.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )


class SocrataCatalogApi:
    """One method per Townsquare Socrata Catalog API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def catalog_search(
        self, q: str | None = None, limit: int | None = None, cursor: str | None = None
    ) -> dict[str, Any]:
        """GET /api/catalog/v1: Search the national Socrata open-data catalog for community datasets."""
        return _send(
            self._http.get,
            "/api/catalog/v1",
            params=_compact({"q": q, "limit": limit, "cursor": cursor}),
        )


class CrimeChicagoApi:
    """One method per Townsquare Crime Chicago API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def crime_incidents(
        self,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/ijzp-q8t2.json: Recorded crime incidents of one city with block, coordinates and time; filter a date range with the where parameter."""
        _require_range(limit, "limit", 1, 50000)
        return _send(
            self._http.get,
            "/resource/ijzp-q8t2.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )


class SchoolUrbanApi:
    """One method per Townsquare School Urban API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def school_district_performance(
        self, year: str, grade: str, fips: int | None = None, page: int | None = None
    ) -> dict[str, Any]:
        """GET /api/v1/school-districts/edfacts/assessments/{year}/{grade}/: District assessment proficiency for one school year and grade, optionally for one state."""
        _require_id(year, "year")
        _require_id(grade, "grade")
        return _send(
            self._http.get,
            f"/api/v1/school-districts/edfacts/assessments/{year}/{grade}/",
            params=_compact({"fips": fips, "page": page}),
        )


class BroadbandFccApi:
    """One method per Townsquare Broadband Fcc API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def broadband_availability(
        self,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/hicn-aujz.json: Fixed broadband availability by census block with provider, technology code and maximum speed tier."""
        return _send(
            self._http.get,
            "/resource/hicn-aujz.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )


class SchoolTigerApi:
    """One method per Townsquare School Tiger API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def school_districts(
        self,
        where: str | None = None,
        return_geometry: bool | None = None,
        result_offset: int | None = None,
        result_record_count: int | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/TIGERweb/School/MapServer/0/query: Unified school district boundaries for a state (district code, name, state, land area), attributes and optional geometry."""
        _require_range(result_record_count, "result_record_count", 1, 2000)
        return _send(
            self._http.get,
            "/arcgis/rest/services/TIGERweb/School/MapServer/0/query",
            params=_compact(
                {
                    "f": "json",
                    "outFields": "*",
                    "where": where,
                    "returnGeometry": return_geometry,
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                }
            ),
        )
