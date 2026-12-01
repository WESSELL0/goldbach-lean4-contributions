#!/usr/bin/env python3
"""Scan Cut*.lean files against verified Task*.lean certificates in a Goldbach checkout.

Identifies root targets whose formal cut decompositions have 0 or 1 remaining
unproved premises, along with the line counts of already-verified sibling
modules so contributors can assess assembly readiness and replay cost.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
from pathlib import Path


def normalize(expr: str) -> str:
    s = re.sub(r"\s+", " ", expr).strip()
    while s.startswith("(") and s.endswith(")"):
        depth = 0
        wraps = True
        for i, ch in enumerate(s):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            if depth == 0 and i < len(s) - 1:
                wraps = False
                break
        if wraps:
            s = s[1:-1].strip()
        else:
            break
    return s


def split_cut_signature(text: str, cid: str) -> tuple[list[str], str]:
    m = re.search(rf"theorem\s+Conjectures\.Cuts\.Cut{cid}\b([\s\S]*?):=\s*by", text)
    if not m:
        m = re.search(rf"theorem\s+Conjectures\.Cuts\.Cut{cid}\b([\s\S]*?):=", text)
    if not m:
        return [], ""
    sig = m.group(1)
    hyps: list[str] = []
    i, n = 0, len(sig)
    while i < n:
        while i < n and sig[i].isspace():
            i += 1
        if i >= n:
            break
        if sig[i] == "(":
            depth = 0
            start = i
            while i < n:
                if sig[i] == "(":
                    depth += 1
                elif sig[i] == ")":
                    depth -= 1
                    if depth == 0:
                        i += 1
                        break
                i += 1
            block = sig[start + 1 : i - 1]
            colon = block.find(":")
            if colon != -1:
                hyps.append(block[colon + 1 :].strip())
        elif sig[i] == ":":
            return hyps, sig[i + 1 :].strip()
        elif sig[i] in "{[":
            op, cl = sig[i], ("}" if sig[i] == "{" else "]")
            depth = 0
            while i < n:
                if sig[i] == op:
                    depth += 1
                elif sig[i] == cl:
                    depth -= 1
                    if depth == 0:
                        i += 1
                        break
                i += 1
        else:
            i += 1
    return hyps, ""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scan Goldbach Research Cut*.lean files for 0-open or 1-open premise assemblies."
    )
    parser.add_argument(
        "repo",
        type=Path,
        help="Path to a local clone of CGandGameEngineLearner/goldbach-proofs",
    )
    parser.add_argument(
        "--max-open",
        type=int,
        default=1,
        help="Report cuts with at most this many open premises (default: 1)",
    )
    args = parser.parse_args()

    cuts_dir = args.repo / "lean" / "Conjectures" / "Cuts"
    gaps_path = args.repo / "research" / "gaps.json"
    if not cuts_dir.is_dir() or not gaps_path.is_file():
        raise SystemExit(f"Invalid goldbach-proofs checkout: {args.repo}")

    root_by_norm: dict[str, tuple[str, bool]] = {}
    for g in json.loads(gaps_path.read_text(encoding="utf-8"))["gaps"]:
        st = g.get("statement", "")
        if st:
            proved = (args.repo / g.get("file", "")).is_file()
            root_by_norm[normalize(st)] = (g["id"], proved)

    task_by_norm: dict[str, tuple[str, int]] = {}
    for path in glob.glob(str(cuts_dir / "Task*.lean")):
        m = re.match(r"Task([0-9a-f]{24})\.lean$", os.path.basename(path))
        if not m:
            continue
        tid = m.group(1)
        txt = Path(path).read_text(encoding="utf-8", errors="replace")
        tm = re.search(rf"theorem\s+Conjectures\.Cuts\.Task{tid}\s*:\s*([\s\S]*?)\s*:=", txt)
        if tm:
            task_by_norm[normalize(tm.group(1))] = (tid, len(txt.splitlines()))

    print(f"Indexed {len(task_by_norm)} verified Task modules and {len(root_by_norm)} root gaps.")

    matches = []
    for path in glob.glob(str(cuts_dir / "Cut*.lean")):
        m = re.match(r"Cut([0-9a-f]{24})\.lean$", os.path.basename(path))
        if not m:
            continue
        cid = m.group(1)
        txt = Path(path).read_text(encoding="utf-8", errors="replace")
        hyps, concl = split_cut_signature(txt, cid)
        if not hyps or not concl:
            continue
        root_info = root_by_norm.get(normalize(concl))
        if not root_info:
            continue
        root_id, already_proved = root_info
        if already_proved:
            continue
        proved = []
        missing = []
        for idx, h in enumerate(hyps, start=1):
            hit = task_by_norm.get(normalize(h))
            if hit:
                proved.append((idx, hit[0], hit[1]))
            else:
                missing.append(idx)
        if len(missing) <= args.max_open:
            matches.append((len(missing), root_id, cid, len(hyps), proved, missing))

    matches.sort()
    print(f"\nFound {len(matches)} open root cut(s) with <= {args.max_open} open premise(s):")
    for n_open, root_id, cid, total, proved, missing in matches:
        p_str = ", ".join(f"h{i}=Task{t[:8]}({ln}L)" for i, t, ln in proved)
        print(f"  [open={n_open}/{total}] {root_id} via Cut{cid[:10]} | proved: [{p_str}] | open: {missing}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
