"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

SOCRATA_API_CONTRACTS = (
    ToolUseContract(
        "socrata-api",
        (
            ToolStep(
                "socrata_dataset_metadata",
                params=("dataset_id",),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "socrata_dataset_rows",
                params=("dataset_id",),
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
SOCRATA_API_LINKS = (
    SurfaceLink(
        "socrata-api",
        tools=("socrata_dataset_metadata", "socrata_dataset_rows"),
        prompts=("townsquare-operator", "townsquare-steward"),
        skills=("townsquare-operations",),
    ),
)
