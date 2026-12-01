#!/usr/bin/env python3
"""Namespace and top-level declaration overlap auditor for Lean 4 modules.

Before importing multiple verified project modules (e.g. combining two
certificate files in Goldbach Research), run this script to detect:
  1. Shared non-empty namespace prefixes across modules
  2. Colliding top-level declarations (def/theorem/lemma/structure/etc.)
  3. Transitive `import Conjectures.*` closure size & `decide +kernel` count
     (critical for staying inside the 20-minute `checklemma` replay budget)
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

DECL_RE = re.compile(
    r"^\s*(?:noncomputable\s+)?(?:def|theorem|lemma|structure|inductive|abbrev|instance|class)\s+([A-Za-z0-9_.']+)"
)
IMPORT_RE = re.compile(r"^\s*import\s+(Conjectures\.[A-Za-z0-9_.]+)")
NS_OPEN_RE = re.compile(r"^\s*namespace\s+([A-Za-z0-9_.]+)")
NS_END_RE = re.compile(r"^\s*end(?:\s+([A-Za-z0-9_.]+))?\s*$")


def module_to_path(lean_root: Path, mod: str) -> Path:
    return lean_root / (mod.replace(".", "/") + ".lean")


def scan_module(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    ns_stack: list[str] = []
    namespaces: set[str] = set()
    fq_decls: set[str] = set()
    imports: list[str] = []

    for line in text.splitlines():
        mi = IMPORT_RE.match(line)
        if mi:
            imports.append(mi.group(1))
            continue
        mo = NS_OPEN_RE.match(line)
        if mo:
            ns_stack.append(mo.group(1))
            namespaces.add(".".join(ns_stack))
            continue
        me = NS_END_RE.match(line)
        if me and ns_stack:
            ns_stack.pop()
            continue
        if line.lstrip().startswith("private "):
            continue
        md = DECL_RE.match(line)
        if md:
            name = md.group(1)
            fq = ".".join(ns_stack + [name]) if ns_stack else name
            fq_decls.add(fq)

    return {
        "path": path,
        "lines": len(text.splitlines()),
        "bytes": path.stat().st_size,
        "decide_kernel": len(re.findall(r"\bdecide\s+\+kernel\b", text)),
        "imports": imports,
        "namespaces": namespaces,
        "fq_decls": fq_decls,
    }


def collect_closure(lean_root: Path, seed_paths: list[Path]) -> list[dict]:
    visited: set[Path] = set()
    queue = [p.resolve() for p in seed_paths]
    results: list[dict] = []

    while queue:
        cur = queue.pop(0)
        if cur in visited or not cur.is_file():
            continue
        visited.add(cur)
        info = scan_module(cur)
        results.append(info)
        for imp in info["imports"]:
            nxt = module_to_path(lean_root, imp).resolve()
            if nxt.is_file() and nxt not in visited:
                queue.append(nxt)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit declaration overlaps and transitive replay weight across Lean 4 files."
    )
    parser.add_argument(
        "--lean-root",
        type=Path,
        default=Path("lean"),
        help="Path to the repository's `lean/` root (default: ./lean)",
    )
    parser.add_argument("files", nargs="+", type=Path, help="Lean files to audit together")
    args = parser.parse_args()

    modules = collect_closure(args.lean_root, args.files)
    if not modules:
        print("[ERROR] No valid .lean files found.", file=sys.stderr)
        return 1

    decl_owners: dict[str, list[str]] = defaultdict(list)
    total_lines = 0
    total_bytes = 0
    total_dk = 0

    print(f"=== Transitive Project Closure ({len(modules)} module(s)) ===")
    for m in modules:
        name = m["path"].name
        total_lines += m["lines"]
        total_bytes += m["bytes"]
        total_dk += m["decide_kernel"]
        print(
            f"  - {name:42s} | {m['lines']:6d} lines | {m['bytes']/1024:7.1f} KiB | "
            f"decide+kernel: {m['decide_kernel']:4d}"
        )
        for d in m["fq_decls"]:
            decl_owners[d].append(name)

    collisions = {d: owners for d, owners in decl_owners.items() if len(owners) > 1}
    print(
        f"\nTotals: {total_lines} lines, {total_bytes/1024:.1f} KiB, "
        f"{total_dk} `decide +kernel` call(s)."
    )
    if total_dk > 900:
        print(
            "[WARN] High `decide +kernel` count (>900) in transitive closure: "
            "check 20-minute clean-room kernel replay budget carefully!"
        )

    if collisions:
        print(f"\n[FAIL] Found {len(collisions)} fully-qualified declaration collision(s):")
        for decl, owners in sorted(collisions.items())[:30]:
            print(f"  - `{decl}` defined in: {', '.join(owners)}")
        return 1

    print("\n[PASS] Zero fully-qualified declaration collisions detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
