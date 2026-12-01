#!/usr/bin/env python3
"""Pre-submission static guard checker for Goldbach Research Lean 4 files.

Checks a .lean file against the static file-guard and clean-room rules
documented in CGandGameEngineLearner/goldbach-proofs CONTRIBUTING.md:
  - File size <= 2 MiB
  - No string double quotes (") anywhere in the file (including comments)
  - No French guillemets (« or »)
  - No `a%b` modulo syntax without spaces (prefer `Nat.mod a b` or `a % b`)
  - No `sorry`, `admit`, `axiom`, `native_decide`, or `bv_decide`
  - Warns on non-`@[simp]` attributes and non-limit `set_option` directives
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

MAX_BYTES = 2 * 1024 * 1024

FORBIDDEN_WORDS = (
    "sorry",
    "admit",
    "native_decide",
    "bv_decide",
)

ALLOWED_SET_OPTIONS = {
    "maxHeartbeats",
    "maxRecDepth",
    "synthInstance.maxHeartbeats",
    "synthInstance.maxSize",
}


def check_file(path: Path) -> list[str]:
    issues: list[str] = []
    raw = path.read_bytes()
    if len(raw) > MAX_BYTES:
        issues.append(f"size {len(raw)} bytes exceeds 2 MiB limit ({MAX_BYTES})")

    text = raw.decode("utf-8")
    lines = text.splitlines()

    for lineno, line in enumerate(lines, start=1):
        if '"' in line:
            issues.append(f"L{lineno}: forbidden double-quote character '\"'")
        if "\u00ab" in line or "\u00bb" in line:
            issues.append(f"L{lineno}: forbidden guillemet character")
        if re.search(r"[A-Za-z0-9_)\]]%[A-Za-z0-9_(\[]", line):
            issues.append(
                f"L{lineno}: tight `a%b` modulo syntax detected; use `Nat.mod a b` or spaces around `%`"
            )
        for word in FORBIDDEN_WORDS:
            if re.search(rf"\b{re.escape(word)}\b", line):
                issues.append(f"L{lineno}: forbidden token `{word}`")
        if re.match(r"^\s*(?:private\s+)?axiom\b", line):
            issues.append(f"L{lineno}: custom `axiom` declaration is forbidden")
        for attr in re.findall(r"@\[([^\]]+)\]", line):
            if attr.strip() != "simp":
                issues.append(f"L{lineno}: non-`@[simp]` attribute `@[{attr.strip()}]`")
        m_opt = re.match(r"^\s*set_option\s+([A-Za-z0-9_.]+)", line)
        if m_opt and m_opt.group(1) not in ALLOWED_SET_OPTIONS:
            issues.append(
                f"L{lineno}: non-limit `set_option {m_opt.group(1)}` may be rejected by file guard"
            )

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Static file-guard audit for Goldbach Research Lean 4 submissions."
    )
    parser.add_argument("files", nargs="+", type=Path, help="One or more .lean files to check")
    args = parser.parse_args()

    failed = 0
    for fpath in args.files:
        if not fpath.is_file():
            print(f"[ERROR] File not found: {fpath}", file=sys.stderr)
            failed += 1
            continue
        issues = check_file(fpath)
        if issues:
            failed += 1
            print(f"[FAIL] {fpath} ({len(issues)} issue(s)):")
            for item in issues:
                print(f"  - {item}")
        else:
            size_kb = fpath.stat().st_size / 1024.0
            print(f"[PASS] {fpath} ({size_kb:.1f} KiB, 0 guard issues)")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
