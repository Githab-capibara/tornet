#!/usr/bin/env python3
"""Fail a workflow when a SARIF file contains one or more results."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} SARIF_FILE", file=sys.stderr)
        return 2

    sarif_path = Path(sys.argv[1])
    if not sarif_path.is_file():
        print(f"SARIF file not found: {sarif_path}", file=sys.stderr)
        return 1

    try:
        document = json.loads(sarif_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Unable to read SARIF file {sarif_path}: {error}", file=sys.stderr)
        return 1

    results = [
        result
        for run in document.get("runs", [])
        for result in run.get("results", [])
    ]
    if results:
        print(f"SARIF gate found {len(results)} result(s):", file=sys.stderr)
        for result in results:
            rule = result.get("ruleId", "unknown-rule")
            message = result.get("message", {})
            text = message.get("text", "") if isinstance(message, dict) else str(message)
            locations = result.get("locations", [])
            location = ""
            if locations:
                physical = locations[0].get("physicalLocation", {})
                artifact = physical.get("artifactLocation", {}).get("uri", "")
                region = physical.get("region", {})
                line = region.get("startLine", "")
                location = f" ({artifact}:{line})" if artifact else ""
            print(f"- {rule}{location}: {text}", file=sys.stderr)
        return 1

    print(f"SARIF gate passed: no results in {sarif_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
