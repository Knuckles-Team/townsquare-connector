"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

SCHOOL_TIGER_ARCGIS_CONTRACTS = (
    ToolUseContract(
        "school_tiger-arcgis",
        (
            ToolStep(
                "school_tiger_school_districts",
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
SCHOOL_TIGER_ARCGIS_LINKS = (
    SurfaceLink(
        "school_tiger-arcgis",
        tools=("school_tiger_school_districts",),
        prompts=("townsquare-operator", "townsquare-steward"),
        skills=("townsquare-operations",),
    ),
)
