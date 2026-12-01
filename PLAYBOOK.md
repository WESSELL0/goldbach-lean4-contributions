# AI-Assisted Lean 4 Formalization Playbook (Goldbach Research)

A concise engineering handbook distilled from 55 officially verified upstream commits (`0` moderation strikes, `#10 / 519` All-Time) on [`CGandGameEngineLearner/goldbach-proofs`](https://github.com/CGandGameEngineLearner/goldbach-proofs).

---

## 1. Zero-Strike Hygiene Checklist

Every submission on Goldbach Research is statically scanned before Lean compilation. Run [`toolkit/guard_check.py`](toolkit/guard_check.py) locally before every commit:

```bash
python3 toolkit/guard_check.py path/to/YourProof.lean
```

Key pitfalls that cause instant rejections or strikes if overlooked:
- **No double quotes (`"`) or guillemets (`«»`)** anywhere in the file—even inside comments or docstrings.
- **Avoid tight `a%b` modulo syntax**; write `Nat.mod a b` or leave spaces (`a % b`).
- **Never use `native_decide`, `bv_decide`, `sorry`, `admit`, or custom `axiom`s**.
- **Never push unverified branches or open public PRs** while working on confidential desk leases; wait until `ACCEPTED` merges to `main`.

---

## 2. Managing the 20-Minute Clean-Room Kernel Replay Budget

In Goldbach Research's clean-room verifier (`CheckLemma.lean`), **every constant across the transitive import closure of all imported project modules** is replayed by the Lean kernel within a single 20-minute (`1200s`) wall-clock limit.

### Lessons from `[10^6, 10^10]` Explicit Chebyshev $\psi$ Composition (`Taska93f61f6`)

| Candidate Composition | Transitive Weight | Outcome | Why |
|---|---:|---|---|
| `Taskd0712c4c` + `Task62a7d6af` | ~15.1K lines (`>900` `decide +kernel`) | Timeout (`>20m`) | `Task62a7d6af` alone consumes ~18–19 min; adding a full `[10^8, 10^9]` sieve pushes replay over 20 min |
| `Task8f8c825b` + `Task16e69cc9` + `Task62a7d6af` | ~18.9K lines | Timeout (`>20m`) | Same additive replay ceiling |
| **`Task72976370` + `Taskf4668fac`** | **190 KB (`[10^6, 10^8]`) + 1,072L (`Fast1e8`) + `Task62a7d6af`** | **ACCEPTED (`+673` pts)** | Compact 190 KB lower certificate + minimal imports (no `import Mathlib` bloat) + zero namespace overlap |

### Pre-Composition Audit Command

Before importing two or more verified project certificates together, always run [`toolkit/overlap_audit.py`](toolkit/overlap_audit.py):

```bash
python3 toolkit/overlap_audit.py --lean-root /path/to/goldbach-proofs/lean \
  /path/to/goldbach-proofs/lean/Conjectures/Cuts/Task7297637066adea8289a754b2.lean \
  /path/to/goldbach-proofs/lean/Conjectures/Cuts/Taskf4668fac2076ce0c1029ce04.lean
```

It prints the exact transitive module closure, total line/byte weight, total `decide +kernel` count, and checks for any fully-qualified declaration collisions.

---

## 3. Minimal-Import Proof Pattern (Zero `DecidablePred` Mismatches)

When combining two verified certificates or assembling a cut:

1. **Omit `import Mathlib` when transitive imports suffice.** For `Taska93f61f6`, importing *only* `Task7297637066adea8289a754b2` and `Taskf4668fac2076ce0c1029ce04` already brought `Chebyshev.psi`, `Real.sqrt`, `abs_le`, and `lt_of_not_ge` into scope while avoiding extra library replay.
2. **Avoid `DecidablePred` mismatches across `by classical` statements.** When one theorem uses `Classical.propDecidable` and another uses computable `Decidable` instances inside `Finset.filter`, pass the hypotheses into a small polymorphic helper lemma parameterized by `{E S1 S2 : Finset ℕ}` so Lean unifies the exact `Finset` instances automatically without rewriting the predicate.
3. **Always `dsimp only [localDef]` before `omega`.** Local `let` definitions are opaque to `omega` unless unfolded first.

---

## 4. Scanning Formal Cut Completion Progress

Use [`toolkit/cut_scanner.py`](toolkit/cut_scanner.py) on any up-to-date local clone of `CGandGameEngineLearner/goldbach-proofs` to inspect open root targets with 0 or 1 remaining open premises:

```bash
python3 toolkit/cut_scanner.py /path/to/goldbach-proofs --max-open 1
```
