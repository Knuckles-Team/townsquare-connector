"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

CRIME_CHICAGO_RESOURCE_CONTRACTS = (
    ToolUseContract(
        "crime_chicago-resource",
        (
            ToolStep(
                "crime_chicago_crime_incidents",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
CRIME_CHICAGO_RESOURCE_LINKS = (
    SurfaceLink(
        "crime_chicago-resource",
        tools=("crime_chicago_crime_incidents",),
        prompts=("townsquare-operator", "townsquare-steward"),
        skills=("townsquare-operations",),
    ),
)
