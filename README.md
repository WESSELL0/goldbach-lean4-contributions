<div align="center">

# Machine-Verified Lean 4 Contributions to Collaborative Analytic Number Theory and Combinatorics

### *Proof Assembly, Kernel-Budget Optimization, and Formal Cut Decompositions*

**Author:** Yihan Wang (*School of Management, Xi'an Jiaotong University* · GitHub: [`@WESSELL0`](https://github.com/WESSELL0)) · **Date:** December 6, 2026 · **MSC 2020:** `11P32`, `11N32`, `68V20`, `11N05`, `11N36`, `15A03`, `05B40`

[English](README.md) · [简体中文导读](README.zh-CN.md) · [Project Page](https://wessell0.github.io/goldbach-lean4-contributions/) · [Main Paper (PDF)](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/paper.pdf) · [Red-A Report (PDF)](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/red-a-report.pdf) · [Engineering Playbook](PLAYBOOK.md) · [Audit Toolkit](toolkit/) · [Full 56-Commit Index](CONTRIBUTIONS.md)

[![Project Page](https://img.shields.io/badge/Project%20Page-Live%20Site-1D4ED8?style=flat-square&logo=githubpages&logoColor=white)](https://wessell0.github.io/goldbach-lean4-contributions/)
[![Paper PDF](https://img.shields.io/badge/Preprint-Download%20PDF-B91C1C?style=flat-square&logo=adobeacrobatreader&logoColor=white)](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/paper.pdf)
[![Red-A Report](https://img.shields.io/badge/Red--A%20Report-Standalone%20PDF-991B1B?style=flat-square&logo=adobeacrobatreader&logoColor=white)](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/red-a-report.pdf)
[![Build Paper](https://github.com/WESSELL0/goldbach-lean4-contributions/actions/workflows/build-paper.yml/badge.svg)](https://github.com/WESSELL0/goldbach-lean4-contributions/actions/workflows/build-paper.yml)
[![Lean 4](https://img.shields.io/badge/Lean%204-0%20sorry%20%7C%20Standard%20Axioms-2F6F4E?style=flat-square&logo=lean&logoColor=white)](provenance/metadata.json)
[![License](https://img.shields.io/badge/License-Apache%202.0-4B5563?style=flat-square)](LICENSE)

</div>

> **TL;DR** — 56 个通过官方内核核验的 Lean 4 提交（18 个完整证明 + 38 个形式化拆题），**Quadratic Primes 分站总榜 #6 / 66（1,126 pts）**，**Goldbach 分站 1,592 pts**（峰值 #10 / 519）。仓库同时提供：主论文 + `RedAForcedCompositeLargeFactor` 独立技术报告、可复现的源码快照，以及一套**让 AI 辅助 Lean 形式化少踩坑的工具与手册**。
>
> **Why star / 你能直接用到：**
> - 📘 [`PLAYBOOK.md`](PLAYBOOK.md)：AI 辅助 Lean 4 形式化实战手册（零违规检查清单、20 分钟内核预算优化）
> - 🛠 [`toolkit/`](toolkit/)：`guard_check.py` 提交前静态检查、`cut_scanner.py`、`overlap_audit.py`
> - 🔍 [`proofs/`](proofs/)：二次素数一致剩余类大素因子（15,857 行）、Chen 素数例外集、ψ(x) 显式上界、Log-Rank、孪生素数等 7 个专题的完整 Lean 源码
> - 📄 [主论文 PDF](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/paper.pdf) · [Red-A 独立技术报告 PDF](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/red-a-report.pdf)，可直接引用（右侧 *Cite this repository*）
>
> ⭐ 如果对你有帮助，欢迎 Star；发现问题或想合作，欢迎提 Issue。


---

## Abstract

Lean 4 sources and machine-readable provenance for **56 accepted commits** (**18 theorem proofs**, **38 formal cut decompositions**) merged into [`CGandGameEngineLearner/goldbach-proofs`](https://github.com/CGandGameEngineLearner/goldbach-proofs) across all seven tracks of [Goldbach Research](https://www.goldbach.tech/) (**Quadratic Primes #6 / 66**, `1,126` pts; **Goldbach** `1,592` pts, peak `#10 / 519`). Every file passed clean-room kernel checking: `0` `sorry`, `0` custom axioms, only `propext`, `Classical.choice`, `Quot.sound`. The accompanying `amsart` manuscripts are auto-built to [`paper.pdf`](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/paper.pdf) and [`red-a-report.pdf`](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/red-a-report.pdf).

---

## Main Results & Statement-to-Lean Anchor Map

### Flagship Verified Theorems

| Theorem | Mathematical Statement | Lean 4 Declaration | Points | Upstream Commit |
|---|---|---|---:|---|
| **Theorem 2.1** *(Quadratic Primes)* | $\exists X_0 \ge 3$ such that $\forall X \ge X_0$ and uniformly for $1 \le d \le \log(2+X)$, $r < d^2$, $d^2 \mid r^2+1$, $\exists$ odd $n \in (X, 2X]$ with $n \equiv r \pmod{d^2}$ and prime $p \mid n^2+1$ satisfying $n^{1323} < p^{1000}$ | `Conjectures.QuadraticPrimes.RedAForcedCompositeLargeFactor` *(15,857L)* | **`+1,114`** | [`ff25fed9`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/ff25fed9b65c0043b519e313b27b34270da892d4) |
| **Theorem 3.1** *(Goldbach)* | $\exists\,\delta\in(0,1),\, T\in\mathbb{N}$ such that $\forall X \ge T$, at most $X^{1-\delta}$ indices $t\in[1,X]$ fail to write $6t^2+4 = p+q$ with $p,q$ Chen primes | `Conjectures.Goldbach.ChenSquareTargets` | **`+916`** | [`7d4ae00e`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/7d4ae00ed603b3530580ed94dd15b9010e2db22d) |
| **Theorem 3.2** *(Goldbach)* | $\forall x\in\mathbb{R},\; 10^6 \le x \le 10^{10} \implies \psi(x) - x \le 0.94\sqrt{x}$ | `Conjectures.Cuts.Taska93f61f6c3eb4d1d76468480` | **`+673`** | [`79a45b49`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/79a45b49d2cc05d553937886b5477a94cc3f3156) |

#### Proof Architecture

```mermaid
flowchart LR
    B["LpfBaseline (upstream)<br/>Merikoski / DIF sieve + switching cert"] --> P1["Part1: Class roots mod 2d²"]
    P1 --> P2["Part2: Uniform Chebyshev lower"]
    P1 --> P3["Part3: AbsCountFamily sieve + short strip"]
    P1 --> P4["Part4: Uniform Type I (Möbius + Γ₀)"]
    P1 --> P5["Part5: Uniform Type II (CRT + Cauchy-Schwarz)"]
    P2 --> P6["Part6: Skolem diagonalization<br/>RedAForcedCompositeLargeFactor · +1,114 pts"]
    P3 --> P6
    P4 --> P6
    P5 --> P6
```

```mermaid
flowchart LR
    T1["Task763de5f8 (87L)"] --> C["Cut7efff205<br/>4-premise formal cut"]
    T2["Task499aafec (27L)"] --> C
    T3["Task29b8bb2a (26L)"] --> C
    T4["Taskbce67d4a (37,178L)"] --> C
    C --> R["ChenSquareTargets<br/>Theorem 2.1 · +916 pts (149s)"]
```

```mermaid
flowchart LR
    L["Task72976370<br/>10^6 <= x <= 10^8 (190 KB)"] --> A["Taska93f61f6<br/>Theorem 2.2 · +673 pts<br/>Minimal-import composition"]
    H["Taskf4668fac -> Task62a7d6af<br/>10^8 < x <= 10^10 (1,072L)"] --> A
```

### Cross-Track Standalone Proofs (15 Additional Proofs + 38 Formal Cuts)

| Research Track | Verified Proofs | Verified Cuts | Highlights | Archive |
|---|---:|---:|---|---|
| **Goldbach Conjecture** | 2 | 3 | `ChenSquareTargets` (`+916`), `[10⁶, 10¹⁰]` $\psi$ upper bound (`+673`) | [`proofs/goldbach/`](proofs/goldbach/) |
| **Log-Rank Conjecture** | 5 | 11 | Complement rank `rank(J-M) <= rank(M)+1`; bounded-rank (`<= 100`) & bounded-column (`<= 1000`) monochromatic rectangles/covers | [`proofs/log-rank/`](proofs/log-rank/) |
| **Twin Primes** | 4 | 9 | Four $o(X)$ higher prime-power contamination bounds for $\Lambda(n)\Lambda(n+2)$, $6n\pm 1$, and gap-2/4 correlations (219–254L each) | [`proofs/twin-primes/`](proofs/twin-primes/) |
| **Square Packing** | 4 | 9 | Canonical $90^\circ$ orientation ($a_i \ge |b_i|$), quadrant symmetry, and center separation $\|c_i - c_j\|^2 \ge 1$ for 17 unit squares | [`proofs/square-packing/`](proofs/square-packing/) |
| **No-Three-In-Line** | 1 | 3 | Greedy collinear-triple deletion: $|T| \le |S| + \tau(T)$ on $[0,n)^2$ | [`proofs/no-three-in-line/`](proofs/no-three-in-line/) |
| **Quadratic Primes** | 2 | 2 | `RedAForcedCompositeLargeFactor` (`+1,114`, 15,857L); restricted von Mangoldt divisor-sum bound for smooth $n^2+1$ | [`proofs/quadratic-primes/`](proofs/quadratic-primes/) |
| **Joshi ABC** | 0 | 1 | Balanced-range multiplicative $abc$ reduction | [`proofs/joshi-abc/`](proofs/joshi-abc/) |
| **Total** | **18** | **38** | **56 upstream verified commits** | [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) |

---

## Pre-Submission Audit Toolkit & Engineering Playbook

To make the verification engineering behind these 56 zero-strike commits reusable for other Lean 4 / Goldbach Research contributors, this repository includes a practical **[`PLAYBOOK.md`](PLAYBOOK.md)** and three zero-dependency Python 3 audit tools under [`toolkit/`](toolkit/):

| Script | Purpose | Quick Command |
|---|---|---|
| [`toolkit/guard_check.py`](toolkit/guard_check.py) | Rejects `sorry`/`admit`, custom `axiom`, `native_decide`, `maxHeartbeats` overrides, `import Mathlib`, and flags `a%b` notation traps | `python3 toolkit/guard_check.py path/to/Proof.lean` |
| [`toolkit/overlap_audit.py`](toolkit/overlap_audit.py) | Inspects transitive import closures for fully-qualified declaration collisions and counts `decide +kernel` calls against the 20-min clean-room replay budget | `python3 toolkit/overlap_audit.py --lean-root ../goldbach-proofs/lean ModA.lean ModB.lean` |
| [`toolkit/cut_scanner.py`](toolkit/cut_scanner.py) | Scans `research/gaps.json` and `lean/Conjectures/Cuts/` to surface near-closed formal cuts with 0–1 open premises | `python3 toolkit/cut_scanner.py ../goldbach-proofs --max-open 1` |

---

## Repository Structure

```text
.
├── docs/
│   └── index.html                # GitHub Pages academic project page
├── toolkit/
│   ├── guard_check.py            # Pre-submission Lean 4 hygiene & axiom guard
│   ├── overlap_audit.py          # Transitive collision & decide+kernel budget audit
│   └── cut_scanner.py            # Near-closed formal cut scanner
├── paper/
│   ├── main.tex                  # Standard AMS (amsart) manuscript source
│   ├── red-a-report.tex          # Standalone technical report on RedAForcedCompositeLargeFactor
│   └── references.bib            # BibTeX bibliography
├── provenance/
│   ├── metadata.json             # AI disclosure, axiom audit & verification metadata
│   └── formalization.yaml        # Machine-readable 56-commit statement-to-Lean map
├── proofs/                       # Exact archived .lean snapshots from upstream main
│   ├── goldbach/
│   ├── log-rank/
│   ├── twin-primes/
│   ├── square-packing/
│   ├── no-three-in-line/
│   ├── quadratic-primes/
│   └── joshi-abc/
├── .github/workflows/
│   └── build-paper.yml           # Auto-compiles paper/main.tex -> paper.pdf release
├── PLAYBOOK.md                   # Lean 4 kernel-budget & zero-strike engineering guide
├── CITATION.cff                  # GitHub native citation metadata
├── .zenodo.json                  # Zenodo DOI archival metadata
├── CONTRIBUTIONS.md              # Human-readable 56-commit index
├── README.md                     # Paper landing page (English)
├── README.zh-CN.md               # 中文论文导读主页
└── LICENSE                       # Apache License 2.0
```

---

## Verification, Axiom Audit & AI Provenance

- **Clean-Room Verification**: Every archived file is an unmodified snapshot from an already-merged commit on `CGandGameEngineLearner/goldbach-proofs` (`main`), checked by Goldbach Research's authoritative Lean 4 verifier (`0` `sorry`, `0` `admit`, `0` custom axioms; standard axioms `propext`, `Classical.choice`, `Quot.sound` only; `0` moderation strikes).
- **AI Disclosure & Upstream Attribution**: Developed via human-directed AI formalization workflows (Antigravity / Gemini and Codex) under `@wessell0`. The 15 cross-track proofs and 38 formal cuts are self-contained Mathlib developments; the Quadratic Primes flagship theorem (`RedAForcedCompositeLargeFactor`, 15,857L) builds on the Merikoski / Deshouillers–Iwaniec–Friedlander sieve and automorphic spectral-large-sieve framework in `Conjectures.QuadraticPrimes.LpfBaseline`; the two Goldbach flagship theorems compose previously verified upstream community certificates (`Cut7efff205`, `Taskbce67d4a`, `Task72976370`, `Task62a7d6af`, `Taskf4668fac`). Full credit for all imported upstream modules belongs to their respective authors. See [`provenance/metadata.json`](provenance/metadata.json) and [`provenance/formalization.yaml`](provenance/formalization.yaml).

---

## Citation

Use GitHub's **Cite this repository** button (`CITATION.cff`) or the BibTeX entry below:

```bibtex
@misc{wang2026goldbach,
  author       = {Wang, Yihan},
  title        = {Machine-Verified Lean 4 Contributions to Collaborative Analytic Number Theory and Combinatorics: Proof Assembly, Kernel-Budget Optimization, and Formal Reductions},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/WESSELL0/goldbach-lean4-contributions}},
  note         = {School of Management, Xi'an Jiaotong University. Preprints and 56-commit Lean 4 archive verified on CGandGameEngineLearner/goldbach-proofs (main)}
}
```

## License

Licensed under the **Apache License, Version 2.0** — see [LICENSE](LICENSE).
