"""Develop-Warmup-0 — introduced on this branch (HEL-406)."""
from __future__ import annotations


def apply_develop_warmup_0(payload: dict) -> dict:
    """Primary entrypoint for develop-warmup-0.

    Only exists on this branch; not yet merged to master.
    """
    result = dict(payload)
    result["processed_by"] = "develop-warmup-0"
    return result


class DevelopWarmup0Policy:
    """Policy object deciding whether develop-warmup-0 applies to a frame/record."""

    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold

    def applies(self, record: dict) -> bool:
        score = record.get("score", 0.0)
        return score >= self.threshold
