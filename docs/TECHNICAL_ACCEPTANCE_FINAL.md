# OpenPreprint Kit — technical acceptance (2026-11-30)

This decision applies the unchanged T1–T7 policy in [TECHNICAL_RELEASE_POLICY_2026-11-29.md](TECHNICAL_RELEASE_POLICY_2026-11-29.md). It is a current evidence assessment, not permission to override branch protection or mutate an existing immutable Release.

## Target and result

- Live Kit `main` at readback: `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`.
- Local change set: tested source commit `2923c554e4d456da9828cf3de11fd859a2710de6` (no `scripts/` or `tests/` diff through exact candidate `ea327f0e03f0482a12e2c88dc4199c8cb9ced143`) on branch `codex/technical-audit-evidence-2026-11-30`, based on that SHA; it contains Windows ACL/signature hardening, race-safe file staging, bounded PDF validation, and regressions. It is not yet an accepted GitHub head.
- Existing immutable Kit Release: `v1.0.0`, ID `462307265`, source SHA `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. Do not edit, delete, or reuse it.
- Previous candidate-only `v1.0.1` run `46296817234` is based on pre-fix SHA `d709a38`; it is not evidence for this change set. It did not publish a Release.

## New exact-source local evidence (R204)

Source `ea327f0e03f0482a12e2c88dc4199c8cb9ced143`; exact Git clone in Ubuntu 24.04.4 under WSL2 (same physical PC as Windows). Python 3.12.3: 482 total, 470 PASS, 12 SKIP, 0 FAIL, 0 ERROR (2 optional citation validator + 10 Windows-only). Exact-clone log SHA-256 `7a4db4d12eb16c724a444641e8835ac1a207532a079345b764bf4d65c2b9d0e3`. Python 3.10.19: 482 total, 463 PASS, 19 SKIP, 0 FAIL, 0 ERROR (2 citation validator + 7 optional Hypothesis + 10 Windows-only); exact-clone log SHA-256 `d6015df958b2fc3196f083182f45b1b54fc5cae899bc57c674578037ff8227d0`. Lean 4.35.0 local build/evaluation passed, generated vectors had no diff, and differential checks matched 33/33. Evidence: [R204 package](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-ea327f0/linux-wsl2-exact-ea327f0-r204/).
## T-gate assessment

| Gate | Result | Evidence and remaining proof |
|---|---|---|
| T1 — required features | **PARTIAL** | Code-equivalent commit `2923c55…` passed the full local Windows suite: 482 run, 461 passed, 21 skipped, 0 fail/error. Exact candidate `ea327f0…` passed WSL Python 3.12: 482 run, 470 passed, 12 skipped, 0 fail/error. The two code paths have no `scripts/` or `tests/` diff. Hosted final-SHA review/CI remains absent. |
| T2 — Python/OS test matrix | **PARTIAL** | Old main `d709a38` had 9/9 required checks, 473 tests per row, no failures/errors. The repair passed on Windows locally and on exact-source WSL Python 3.12 and 3.10 exact-clone logs are retained. macOS and hosted exact-SHA matrix remain missing. WSL is not an independent physical host. |
| T3 — no unresolved CRITICAL/HIGH defects | **UNKNOWN** | Four boundary findings were repaired with regressions. The managed Codex Security diff scan did not execute because the service rejected the worktree's resolvable-HEAD state. Manual review is not an independent scan. Resolve remaining review and run repository CI/security checks on the exact patched SHA. |
| T4 — integrity, timestamp, attestation, anonymous download and restore | **PARTIAL** | A local candidate from source `3ccf5ef…` was built, timestamped, verified against the pinned CA/current signed CRL, and restored offline (566 ZIP members; CRC and required files passed). Archive SHA-256 `532da8e1…00803e`; manifest SHA-256 `9cc4937a…adddcc5`. It has no GitHub attestation, immutable public release, anonymous readback, or final-main identity. The prior hosted candidate `46296817234` covers old source `d709a38`. |
| T5 — Lean and differential vectors | **PASS (local scope only)** | Exact candidate local Lean 4.35.0 build/evaluation passed; vectors had no diff and 33/33 differential cases matched. Hosted final-SHA Lean check remains pending. |
| T6 — dependency, workflow, asset and version consistency | **FAIL for requested `v1.0.0`** | The requested immutable tag already exists and targets older code. It cannot be reused. A different exact SemVer must be selected and approved before publication. Dependency and workflow checks on this patch remain pending. |
| T7 — final fixed-main SHA and distribution | **BLOCKED** | No PR has been created for this patch, no final main SHA exists, and no exact-final-SHA candidate assets have been produced. |

## Gate boundary

The [G0–G7 acceptance ledger](V1_ACCEPTANCE.md) is unchanged. Current Issue #5 readback records G0–G5 PARTIAL, G6–G7 BLOCKED, independence UNPROVEN. This technical report does not convert those results to PASS. Academic review, external audit, independent custody and long-term preservation remain separate assurance statements.

## H / T / D / C / U

- **H:** exact release source and assets pass required tests, cryptographic verification, offline restore, and rejection regressions without unresolved critical/high defects.
- **T:** Windows local focused/full test logs; exact PR head hosted Python 3.10/3.12 and Windows/Linux/macOS checks; CodeQL/Lean checks; candidate RFC 3161 and fresh offline verification; anonymous asset/hash readback.
- **D:** Local functional tests and scoped Lean/vector checks pass; T1/T2/T3/T4/T7 remain PARTIAL, UNKNOWN or BLOCKED and T6 FAILS for requested `v1.0.0`. Not eligible for Release. The existing tag remains untouched.
- **C:** test pass on old SHA substituted for new SHA; candidate artifact mismatch; public tag collision; incomplete scan described as clean; unsupported skip counted as PASS.
- **U:** currently limited by absent hosted evidence for this patch, managed security scan startup failure, finite 14-day workflow artifact retention, and lack of independent custody. No numerical TSA accuracy is asserted.

## Release decision

**NO-GO.** Keep `v1.0.0` immutable. Do not publish another version until T1–T7 are evidenced on one exact final main SHA and the owner approves the exact unoccupied SemVer and release operation.
