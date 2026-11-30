# OpenPreprint Kit — Release Readiness

**Readback:** 2026-11-30 JST
**Kit main:** `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`
**Local repair branch:** `codex/technical-audit-evidence-2026-11-30` (not pushed; based on the main SHA above)
**Existing immutable Kit Release:** `v1.0.0`, ID `462307265`, source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`

## Decision

**NO-GO for a new technical Release.** The requested `v1.0.0` tag is already public and immutable at an older source SHA. It cannot be reused for the current main or the local repairs. Keep that Release unchanged. A different unoccupied SemVer requires explicit owner approval of that exact version.

No new Release was created, and no existing immutable Release was modified.

## Live repository readback

- Kit main is `d709a38…`; no Kit pull requests were open at the readback. The required checks on this older main had 9/9 success: Python 3.10/3.12 validation, audit, Lean, Windows Server 2025 and macOS 15 regression, and CodeQL Python.
- Kit Release inventory contains immutable `v1.0.0` only. Its source is `ed0d79c…`, not current main.
- Candidate-only run [46296817234](https://github.com/Unjuno/openpreprint-kit/actions/runs/46296817234) built `v1.0.1` from `d709a38…`, verified RFC 3161 plus fresh-runner offline restore, and skipped the publish job (`publish=false`). The six-asset candidate was not a Release and is stale for the local repair branch. Actions artifacts expire 2026-12-13.
- First-paper repository main is `ecfc84d…`; immutable `v1` and `v2` remain. Open PR #6 (`e446b8c…`) reports seven checks successful but GitHub reports it not mergeable; PR #3 (`1af2f86…`) has six failed checks. Neither PR has a submitted review.
- Robustness-eval main is `56ca471…`; immutable `v1.0.0`, `v2.0.0`, and `v2.0.1` remain. PR #12 (`9f5e0ac…`), #11 (`aa564e4…`), and #1 (`8d52a10…`) are open; their latest observed check-runs were all successful (17, 18, and 18 runs respectively), with zero submitted reviews. These repository findings are not treated as Kit acceptance evidence.
- Issue #5 latest readback records G0–G5 PARTIAL; G6–G7 BLOCKED; independence UNPROVEN. No formal G0–G7 criteria were changed by this repair.

## Local repair and test evidence

The local change set hardens Windows private observation signing ACL checks, uses safe bounded reads for manuscript staging and Git blob creation, rejects metadata changes between validation and staging, and binds PDF parsing/hashing/bundling to the same byte snapshot. Regression tests exercise Windows junction races and broad ACL rejection. The tested source commit is `2923c554e4d456da9828cf3de11fd859a2710de6`, local-only and not a GitHub PR head.

- Final local Windows 11 build 26300 / CPython 3.12.10 / OpenSSL 3.5.6 full suite: 482 run, 461 passed, 21 skipped, 0 failed, 0 errors. Log SHA-256: `c7f51e6bbf289b36758b4e52aaaac71c9a1473a52f1d7ce4c2a8a182ae378884`. The exact 21 skips and reasons are in the raw log and JSON evidence ledger.
- Focused PDF/publisher/hardening tests passed 28/28; first-paper publisher subset: 17 run, 16 passed, 1 Windows symlink-privilege skip. Prior full-run failures and corrected reruns are retained. Windows 11 is one local environment; no cross-OS claim follows.
- `compileall`, `git diff --check`, draft metadata validation, and `research_package.py --check` pass on the current worktree. Draft metadata validation reports six expected root-template placeholders and missing `paper/paper.pdf`; the approved manuscript is under `manuscripts/openpreprint-kit` and has its separate self-application workflow.
- The managed Codex Security diff scan did not complete because its service could not resolve this worktree as a non-bare Git repository with a resolvable HEAD. This is not reported as a clean security scan. Current main CodeQL success is pre-patch evidence only.

## Exact-source local verification added (2026-11-30, R204)

A clean Git clone of exact source `ea327f0e03f0482a12e2c88dc4199c8cb9ced143` was tested under Ubuntu 24.04.4 LTS on WSL2 (same physical PC; not independent host evidence). Python 3.12.3 full suite: 482 total, 470 PASS, 12 SKIP, 0 FAIL, 0 ERROR; the 12 skips are 2 optional external citation-validator tests and 10 Windows-only ACL/Win32/junction tests. Raw exact-clone log SHA-256 `7a4db4d12eb16c724a444641e8835ac1a207532a079345b764bf4d65c2b9d0e3`. A separate archive-derived diagnostic log had 2 CRLF-related failures and remains preserved, but is not the exact-clone run.

Python 3.10.19: 482 total, 463 PASS, 19 SKIP, 0 FAIL, 0 ERROR (2 optional citation validator + 7 optional Hypothesis property tests + 10 Windows-only tests). Its original exact-clone log was recovered from WSL temporary storage and retained with SHA-256 `d6015df958b2fc3196f083182f45b1b54fc5cae899bc57c674578037ff8227d0`. The diagnostic Windows-archive copy had 2 failures due CRLF conversion of the shell launcher; an exact Git clone passed. Candidate evidence and hashes are under [R204 evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-ea327f0/linux-wsl2-exact-ea327f0-r204/).

Lean 4.35.0 build and evaluation passed; vector regeneration had no diff; differential checks matched 33/33. These are local candidate results only. No macOS or hosted candidate-SHA CI was run.
## T-gate assessment

| Gate | State | Evidence boundary |
|---|---|---|
| T1 — required features | **PARTIAL** | Windows full suite on code-equivalent `2923c55…` (no `scripts/` or `tests/` changes through `ea327f0…`) and exact-source WSL Python 3.12 suite pass; hosted final-SHA review/CI remains absent. |
| T2 — Python/OS matrix | **PARTIAL** | Local Windows full suite and WSL Python 3.10/3.12 exact-clone suites pass with retained logs. macOS and hosted final-SHA matrix remain unverified. WSL is same physical PC. |
| T3 — no unresolved CRITICAL/HIGH defect | **UNKNOWN** | Several boundary findings were repaired and regression-tested. The managed security scan did not run, and the unpushed patch has not received exact-head review/CI. |
| T4 — integrity, RFC 3161, attestations, anonymous retrieval and restore | **PARTIAL** | Local candidate from `3ccf5ef…` passed bundle verification, RFC 3161/CA/CRL checks and offline ZIP restore (566 members). Its archive SHA-256 is `532da8e1…00803e`, manifest SHA-256 `9cc4937a…adddcc5`. No exact-final-main GitHub attestation, immutable Release or anonymous readback exists. The hosted run `46296817234` targets old `d709a38…`. |
| T5 — Lean and differential vectors | **PASS (local scope only)** | Exact local source `ea327f0…` built under Lean 4.35.0; generated vectors had no diff; differential check matched 33/33. Hosted final-SHA Lean CI remains unverified. |
| T6 — release/version consistency | **FAIL for `v1.0.0`** | The requested tag is occupied by an immutable older source. It cannot be reused. |
| T7 — exact final main and distribution | **BLOCKED** | The local repair has no PR head or final main SHA. |

See [TECHNICAL_AUDIT_FINAL.md](TECHNICAL_AUDIT_FINAL.md) and [TECHNICAL_ACCEPTANCE_FINAL.md](TECHNICAL_ACCEPTANCE_FINAL.md). G0–G7 remain unchanged and are not implied to PASS by a technical release.

## External-action constraint

The in-app GitHub sidebar is signed in as `TAKAYASHIKIJUNYA`. The current worktree's GitHub CLI is authenticated as `Unjuno`. The user previously prohibited actions as Unjuno, so this work did not push the branch, create a PR, post an Issue comment, change settings, or start a release. The local evidence package is ready for a PR through the authorized account. No second account is counted as an independent human reviewer, auditor, or custodian.
