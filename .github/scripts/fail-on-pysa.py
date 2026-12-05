#!/usr/bin/env python3
"""Fail a workflow when Pysa reports one or more taint findings."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} PYSA_OUTPUT", file=sys.stderr)
        return 2

    output_path = Path(sys.argv[1])
    if not output_path.is_file():
        print(f"Pysa output not found: {output_path}", file=sys.stderr)
        return 1

    findings: list[dict[str, object]] = []
    try:
        with output_path.open(encoding="utf-8") as stream:
            for line in stream:
                line = line.strip()
                if not line:
                    continue
                record = json.loads(line)
                if record.get("kind") == "issue":
                    findings.append(record.get("data", {}))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Unable to read Pysa output {output_path}: {error}", file=sys.stderr)
        return 1

    if findings:
        print(f"Pysa reported {len(findings)} finding(s):", file=sys.stderr)
        for finding in findings:
            filename = finding.get("filename", "unknown")
            line = finding.get("line", "unknown")
            message = finding.get("message", "Pysa finding")
            print(f"- {filename}:{line}: {message}", file=sys.stderr)
        return 1

    print(f"Pysa gate passed: no findings in {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
