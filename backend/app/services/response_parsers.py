"""Deterministic parsing helpers for election education provider output."""
import re


def parse_timeline(response: str) -> list[str]:
    steps = []
    for line in response.splitlines():
        text = re.sub(r"^\s*(?:[-*•]+|\d+[.)])(?:\s+|$)", "", line).strip()
        if text:
            steps.append(text)
    return steps
