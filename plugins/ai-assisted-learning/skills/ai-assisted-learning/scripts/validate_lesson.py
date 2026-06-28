#!/usr/bin/env python3
"""Validate the structure of a Markdown chapter learning package.

This validator checks presence, not factual correctness. The agent must still
compare lesson content against the source.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_HEADINGS = [
    "chapter orientation",
    "complete chapter summary",
    "concept map",
    "key concepts",
    "visual explanations",
    "worked examples",
    "common misconceptions",
    "knowledge checks",
    "application",
    "retention plan",
    "source trail",
    "coverage report",
]

PROVENANCE_TERMS = (
    "source-derived",
    "source visual",
    "ai explanation",
    "ai-generated explanatory diagram",
    "external supplement",
    "external supplemental visual",
)


def headings(markdown: str) -> set[str]:
    found: set[str] = set()
    for line in markdown.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if match:
            text = re.sub(r"[*_`]+", "", match.group(1)).strip().lower()
            found.add(text)
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("lesson", type=Path, help="Markdown lesson file")
    args = parser.parse_args()

    if not args.lesson.exists() or not args.lesson.is_file():
        print(f"ERROR: File not found: {args.lesson}")
        return 2

    text = args.lesson.read_text(encoding="utf-8")
    lower = text.lower()
    found = headings(text)

    errors: list[str] = []
    warnings: list[str] = []

    for required in REQUIRED_HEADINGS:
        if required not in found:
            errors.append(f"Missing required heading: {required.title()}")

    if not any(term in lower for term in PROVENANCE_TERMS):
        warnings.append("No explicit source/AI/external provenance labels found.")

    if "| source section/item | represented where | status |" not in lower:
        warnings.append("Coverage report table header was not detected.")

    if not re.search(r"\b(page|section|timestamp|source location)\b", lower):
        warnings.append("No page, section, timestamp, or source-location language detected.")

    if len(text.split()) < 400:
        warnings.append("Lesson is under 400 words; verify it is not over-compressed.")

    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")

    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1

    print(f"PASS: 0 errors, {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
