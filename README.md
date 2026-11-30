<div align="center">

# Goldbach Research — Lean 4 Formalization Contributions

**Verified Lean 4 proofs and formal proof decompositions accepted into [`CGandGameEngineLearner/goldbach-proofs`](https://github.com/CGandGameEngineLearner/goldbach-proofs)**

[English](README.md) · [简体中文](README.zh-CN.md) · [Full Index (55 Commits)](CONTRIBUTIONS.md)

[![Lean 4](https://img.shields.io/badge/Lean%204-Formal%20Verification-2F6F4E?style=flat-square&logo=lean&logoColor=white)](https://lean-lang.org/)
[![Leaderboard](https://img.shields.io/badge/Goldbach%20Research-Top%2010%20%2F%20519-0A66C2?style=flat-square)](https://www.goldbach.tech/)
[![Points](https://img.shields.io/badge/Verified%20Points-%2B1%2C592%20pts-D97706?style=flat-square)](https://www.goldbach.tech/)
[![Upstream Commits](https://img.shields.io/badge/Upstream%20main-55%20Verified%20Commits-1F2937?style=flat-square&logo=github)](https://github.com/CGandGameEngineLearner/goldbach-proofs/commits/main/?author=wessell0)
[![License](https://img.shields.io/badge/License-Apache%202.0-4B5563?style=flat-square)](LICENSE)

</div>

---

## Overview

This repository archives my publicly verified Lean 4 contributions to **[Goldbach Research](https://www.goldbach.tech/)** (`CGandGameEngineLearner/goldbach-proofs`), an open collaborative formalization benchmark where every submission undergoes authoritative clean-room Lean 4 kernel checking (no `sorry`, no `admit`, no custom axioms) before being merged directly into `main`.

- **GitHub Identity**: [`@WESSELL0`](https://github.com/WESSELL0) (`wessell0`)
- **Leaderboard Standing**: **#10 / 519** contributors on the All-Time Goldbach Research leaderboard (**`+1,592` pts**, as of Nov 30, 2026)
- **Total Accepted Commits on Upstream `main`**: **55** (**17** verified proofs + **38** verified formal cut decompositions) across **all 7** mathematical research tracks
- **Upstream Commit Log**: [`commits/main/?author=wessell0`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commits/main/?author=wessell0)

---

## Featured Proofs

### 1. Power-Saving Two-Chen Exceptional Set on Sparse Square Targets (`+916` pts)

- **Task ID**: `L-goldbach-chen-square-targets`
- **Module**: `Conjectures.Goldbach.ChenSquareTargets`
- **Upstream Commit**: [`7d4ae00e`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/7d4ae00ed603b3530580ed94dd15b9010e2db22d)
- **Archived Source**: [`proofs/goldbach/proofs/ChenSquareTargets.lean`](proofs/goldbach/proofs/ChenSquareTargets.lean)

**Mathematical Statement**: Let $\text{chen}(p)$ denote that $p$ is prime and $p + 2$ has at most two prime factors counted with multiplicity. There exists $\delta \in (0, 1)$ and $T \in \mathbb{N}$ such that for all $X \ge T$, the number of $t \in [1, X]$ for which $6t^2 + 4$ fails to be a sum of two Chen primes is at most $X^{1 - \delta}$.

```mermaid
flowchart LR
    T1["Task763de5f8<br/>(Index & filter bridge)"] --> C["Cut7efff205<br/>(4-premise assembly)"]
    T2["Task499aafec<br/>(Admissible residue check)"] --> C
    T3["Task29b8bb2a<br/>(Dyadic cover bound)"] --> C
    T4["Taskbce67d4a<br/>(Analytic sieve input)"] --> C
    C --> R["ChenSquareTargets<br/>+916 pts · Verified in 149s"]
```

---

### 2. Explicit One-Sided Chebyshev $\psi$ Upper Bound on $[10^6, 10^{10}]$ (`+673` pts)

- **Task ID**: `L-goldbach-cut-a93f61f6c3eb4d1d76468480`
- **Module**: `Conjectures.Cuts.Taska93f61f6c3eb4d1d76468480`
- **Upstream Commit**: [`79a45b49`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/79a45b49d2cc05d553937886b5477a94cc3f3156)
- **Archived Source**: [`proofs/goldbach/proofs/Taska93f61f6c3eb4d1d76468480.lean`](proofs/goldbach/proofs/Taska93f61f6c3eb4d1d76468480.lean)

**Mathematical Statement**: For every real $x \in [10^6, 10^{10}]$,

$$\psi(x) - x \le 0.94 \sqrt{x}.$$

**Engineering Highlight**: Combining large kernel-decided sieve certificates across $[10^6, 10^{10}]$ easily hits the clean-room checker's strict 20-minute kernel replay ceiling. By pairing the compact 190 KB `[10^6, 10^8]` certificate (`Task72976370`) with the fast 1,072-line `(10^8, 10^10]` certificate (`Taskf4668fac`) using zero-overlap minimal imports (avoiding unnecessary `Mathlib` replay bloat), the combined theorem passed authoritative kernel verification cleanly on the first attempt.

```mermaid
flowchart LR
    L["Task72976370<br/>10^6 <= x <= 10^8 (190 KB)"] --> A["Taska93f61f6<br/>10^6 <= x <= 10^10<br/>+673 pts · Accepted"]
    H["Taskf4668fac<br/>10^8 < x <= 10^10 (1,072 lines)"] --> A
```

---

## Contributions Across All 7 Research Tracks

| Research Track | Verified Proofs | Verified Cuts | Total | Archived Folder |
|---|---:|---:|---:|---|
| **Goldbach Conjecture** | 2 | 3 | **5** | [`proofs/goldbach/`](proofs/goldbach/) |
| **Log-Rank Conjecture** | 5 | 11 | **16** | [`proofs/log-rank/`](proofs/log-rank/) |
| **Twin Primes** | 4 | 9 | **13** | [`proofs/twin-primes/`](proofs/twin-primes/) |
| **Square Packing** | 4 | 9 | **13** | [`proofs/square-packing/`](proofs/square-packing/) |
| **No-Three-In-Line** | 1 | 3 | **4** | [`proofs/no-three-in-line/`](proofs/no-three-in-line/) |
| **Quadratic Primes** | 1 | 2 | **3** | [`proofs/quadratic-primes/`](proofs/quadratic-primes/) |
| **Joshi ABC** | 0 | 1 | **1** | [`proofs/joshi-abc/`](proofs/joshi-abc/) |
| **Total** | **17** | **38** | **55** | See [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) |

---

## Repository Structure

```text
.
├── README.md               # Bilingual showcase overview (English)
├── README.zh-CN.md         # 中文完整成果说明
├── CONTRIBUTIONS.md        # Complete 55-commit index with upstream links
├── LICENSE                 # Apache License 2.0 (matching upstream)
└── proofs/
    ├── goldbach/           # Main Goldbach proofs (+916, +673) & cuts
    ├── log-rank/           # Boolean matrix rank & monochromatic rectangle lemmas
    ├── twin-primes/        # Sieve & prime-gap reductions
    ├── square-packing/     # 17-square packing exclusion lemmas & cuts
    ├── no-three-in-line/   # Grid collinearity reductions
    ├── quadratic-primes/   # Prime divisors of n^2 + 1 reductions
    └── joshi-abc/          # abc-height cut decomposition
```

---

## Verification & Provenance

- Every `.lean` file in `proofs/` is an exact snapshot extracted from an **already-accepted, publicly merged commit** on `CGandGameEngineLearner/goldbach-proofs` (`main`). No unverified drafts or confidential in-flight submissions are included.
- To independently replay or type-check any module against the full Mathlib and project dependency tree, clone the upstream repository [`CGandGameEngineLearner/goldbach-proofs`](https://github.com/CGandGameEngineLearner/goldbach-proofs) and build the corresponding module path listed in [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md).

## License

Licensed under the **Apache License, Version 2.0** — see [LICENSE](LICENSE), matching the upstream `CGandGameEngineLearner/goldbach-proofs` repository.
