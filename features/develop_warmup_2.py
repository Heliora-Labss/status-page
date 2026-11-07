"""Develop-Warmup-2 — introduced on this branch (HEL-316)."""
from __future__ import annotations


def apply_develop_warmup_2(payload: dict) -> dict:
    """Primary entrypoint for develop-warmup-2.

    Only exists on this branch; not yet merged to master.
    """
    result = dict(payload)
    result["processed_by"] = "develop-warmup-2"
    return result


class DevelopWarmup2Policy:
    """Policy object deciding whether develop-warmup-2 applies to a frame/record."""

    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold

    def applies(self, record: dict) -> bool:
        score = record.get("score", 0.0)
        return score >= self.threshold
