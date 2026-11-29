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

The local change set hardens Windows private observation signing ACL checks, uses safe bounded reads for manuscript staging and Git blob creation, rejects metadata changes between validation and staging, and binds PDF parsing/hashing/bundling to the same byte snapshot. Regression tests exercise Windows junction races and broad ACL rejection.

- Local Windows 11 build 26300 / CPython 3.12.10 / OpenSSL 3.5.6 full work-in-progress suite: 480 run, 459 passed, 21 skipped, 0 failed, 0 errors. Its raw log is `evidence/acceptance/technical-final-d709a38-2026-11-30/windows-full-suite-final-attempt.log`, SHA-256 `be4c606cf89441605cc65d29569d93006b24f6df5d330cc15a542db54244e8cb`. This snapshot preceded the final aggregate copy-size cap, bounded generic metadata read and one staged-metadata regression.
- Current-tree affected suites were rerun after those edits: first-paper publisher 17 total / 16 passed / 1 Windows symlink-privilege skip / 0 fail / 0 error; generic manuscript preflight 4/4 passed. Exact logs and hashes are in [local repair evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/LOCAL_REPAIR_README.md) and its JSON ledger.
- `compileall`, `git diff --check`, draft metadata validation, and `research_package.py --check` pass on the current worktree. Draft metadata validation reports six expected root-template placeholders and missing `paper/paper.pdf`; the approved manuscript is under `manuscripts/openpreprint-kit` and has its separate self-application workflow.
- The managed Codex Security diff scan did not complete because its service could not resolve this worktree as a non-bare Git repository with a resolvable HEAD. This is not reported as a clean security scan. Current main CodeQL success is pre-patch evidence only.

## T-gate assessment

| Gate | State | Evidence boundary |
|---|---|---|
| T1 — required features | **UNKNOWN** | Existing features and local regressions are exercised, but the complete repaired source lacks hosted acceptance. |
| T2 — Python/OS matrix | **UNKNOWN** | Old main had 9/9 checks; current repair has only local Windows tests. Exact patched SHA must pass Python 3.10/3.12 on applicable Linux, Windows and macOS CI, with skips enumerated. |
| T3 — no unresolved CRITICAL/HIGH defect | **UNKNOWN** | Several boundary findings were repaired and regression-tested. The managed security scan did not run, and the unpushed patch has not received exact-head review/CI. |
| T4 — integrity, RFC 3161, attestations, anonymous retrieval and restore | **UNKNOWN** | Candidate run 46296817234 passed only for old main `d709a38…`; rebuild and fresh offline verification are required for the repair SHA. |
| T5 — Lean and differential vectors | **UNKNOWN** | Old main succeeded; no exact repaired-source CI result exists. |
| T6 — release/version consistency | **FAIL for `v1.0.0`** | The requested tag is occupied by an immutable older source. It cannot be reused. |
| T7 — exact final main and distribution | **BLOCKED** | The local repair has no PR head or final main SHA. |

See [TECHNICAL_AUDIT_FINAL.md](TECHNICAL_AUDIT_FINAL.md) and [TECHNICAL_ACCEPTANCE_FINAL.md](TECHNICAL_ACCEPTANCE_FINAL.md). G0–G7 remain unchanged and are not implied to PASS by a technical release.

## External-action constraint

The in-app GitHub sidebar is signed in as `TAKAYASHIKIJUNYA`. The current worktree's GitHub CLI is authenticated as `Unjuno`. The user previously prohibited actions as Unjuno, so this work did not push the branch, create a PR, post an Issue comment, change settings, or start a release. The local evidence package is ready for a PR through the authorized account. No second account is counted as an independent human reviewer, auditor, or custodian.
