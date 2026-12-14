"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

SOCRATA_CATALOG_API_CONTRACTS = (
    ToolUseContract(
        "socrata_catalog-api",
        (
            ToolStep(
                "socrata_catalog_catalog_search",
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
SOCRATA_CATALOG_API_LINKS = (
    SurfaceLink(
        "socrata_catalog-api",
        tools=("socrata_catalog_catalog_search",),
        prompts=("townsquare-operator", "townsquare-steward"),
        skills=("townsquare-operations",),
    ),
)
