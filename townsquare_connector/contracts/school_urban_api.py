"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

SCHOOL_URBAN_API_CONTRACTS = (
    ToolUseContract(
        "school_urban-api",
        (
            ToolStep(
                "school_urban_school_district_performance",
                params=("year", "grade"),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
SCHOOL_URBAN_API_LINKS = (
    SurfaceLink(
        "school_urban-api",
        tools=("school_urban_school_district_performance",),
        prompts=("townsquare-operator", "townsquare-steward"),
        skills=("townsquare-operations",),
    ),
)
