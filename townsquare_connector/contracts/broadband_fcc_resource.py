"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

BROADBAND_FCC_RESOURCE_CONTRACTS = (
    ToolUseContract(
        "broadband_fcc-resource",
        (
            ToolStep(
                "broadband_fcc_broadband_availability",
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
BROADBAND_FCC_RESOURCE_LINKS = (
    SurfaceLink(
        "broadband_fcc-resource",
        tools=("broadband_fcc_broadband_availability",),
        prompts=("townsquare-operator", "townsquare-steward"),
        skills=("townsquare-operations",),
    ),
)
