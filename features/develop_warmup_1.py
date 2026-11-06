"""Develop-Warmup-1 — introduced on this branch (HEL-151)."""
from __future__ import annotations


def apply_develop_warmup_1(payload: dict) -> dict:
    """Primary entrypoint for develop-warmup-1.

    Only exists on this branch; not yet merged to master.
    """
    result = dict(payload)
    result["processed_by"] = "develop-warmup-1"
    return result


class DevelopWarmup1Policy:
    """Policy object deciding whether develop-warmup-1 applies to a frame/record."""

    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold

    def applies(self, record: dict) -> bool:
        score = record.get("score", 0.0)
        return score >= self.threshold
