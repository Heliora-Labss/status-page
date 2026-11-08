"""Telemetry-Backfill — introduced on this branch (HEL-138)."""
from __future__ import annotations


def apply_telemetry_backfill(payload: dict) -> dict:
    """Primary entrypoint for telemetry-backfill.

    Only exists on this branch; not yet merged to master.
    """
    result = dict(payload)
    result["processed_by"] = "telemetry-backfill"
    return result


class TelemetryBackfillPolicy:
    """Policy object deciding whether telemetry-backfill applies to a frame/record."""

    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold

    def applies(self, record: dict) -> bool:
        score = record.get("score", 0.0)
        return score >= self.threshold

# review follow-up: addressed naming nits
