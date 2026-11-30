# OpenPreprint Kit — technical acceptance (2026-11-30)

This decision applies the unchanged T1–T7 policy in [TECHNICAL_RELEASE_POLICY_2026-11-29.md](TECHNICAL_RELEASE_POLICY_2026-11-29.md). It is a current evidence assessment, not permission to override branch protection or mutate an existing immutable Release.

## Target and result

- Live Kit `main` at readback: `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`.
- Local change set: product fixes are commits `885820d` and `2923c55`; test-only Windows portability correction is `260dc98a319f0c68e65ce8e5f2f3f8be8d694619` on branch `codex/technical-audit-evidence-2026-11-30`, based on Kit main `d709a38…`. It contains Windows ACL/signature hardening, race-safe file staging, bounded PDF validation, and regressions. This is not an accepted GitHub head.
- Existing immutable Kit Release: `v1.0.0`, ID `462307265`, source SHA `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. Do not edit, delete, or reuse it.
- Previous candidate-only `v1.0.1` run `46296817234` is based on pre-fix SHA `d709a38`; it is not evidence for this change set. It did not publish a Release.
- The already-published `v1.0.0` was freshly checked read-only: GitHub attestation verification passed; six assets downloaded without GitHub token variables matched all published digests; local source-bundle and RFC 3161/CA/CRL verification passed. Evidence: [anonymous readback](../evidence/acceptance/software-release-v1.0.0-2026-11-29/anonymous-readback-2026-11-30.json). This verifies the immutable release at `ed0d79c…`, not the post-release patch.

## New exact-source local evidence (R204)

Source base `ea327f0e03f0482a12e2c88dc4199c8cb9ced143`; clean Git clone in Ubuntu 24.04.4 under WSL2 (same physical PC as Windows). Original exact-clone runs are retained. R211/R212 repeated full suites on that clone with the POSIX launcher test skip correction: Python 3.10.19, 482 total / 463 PASS / 19 SKIP / 0 FAIL / 0 ERROR (log SHA-256 `4cbc29a1eb2a9fc92bbeac7337a0b85808e8b13d1aa935436fed5ef4bc9a1ba0`); Python 3.12.3, 482 / 470 / 12 / 0 / 0 (log SHA-256 `c048c26f4090dc6bd2bf825a8ec1dffd39dea73d1251623d729aa1433745d72e`). Skip reasons are in raw logs and the evidence README. Lean 4.35.0 local build/evaluation passed, generated vectors had no diff, and differential checks matched 33/33. Evidence: [R204 package](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-ea327f0/linux-wsl2-exact-ea327f0-r204/).
## Latest Windows and launcher-test evidence (R213–R218)

On exact local commit `260dc98a319f0c68e65ce8e5f2f3f8be8d694619`, Windows 11 Home build 26300 / repository `.venv` CPython 3.12.10 / OpenSSL 3.5.6 R217 ran 482 tests: 462 PASS, 20 SKIP, 0 FAIL, 0 ERROR. Ten skips are POSIX-only methods and ten are Windows symlink tests requiring privileges or opt-in. R217 log SHA-256 `7086b5c19af944ff99640706875918b39f2f1055d20fb5a7a6df8150c35d1347`; environment record SHA-256 `9687a544e1391b6df8a9a0ac608e3dc7872790addc84815e236e91c59baea0f0`. R216, after 308 tests, had 11 setup errors because OpenSSL was missing from PATH; the process PATH was corrected for R217. R214's separate 8 failures/8 errors came from global `bibtexparser 1.4.3` rather than locked 2.1.0. Both diagnostics are preserved and excluded from acceptance. Focused Windows launcher R218: 5 total, 1 PASS, 4 POSIX-only SKIP.

## T-gate assessment

| Gate | Result | Evidence and remaining proof |
|---|---|---|
| T1 — required features | **PARTIAL** | Full local Windows R217 and WSL R211/R212 suites and targeted security regressions pass on the repair candidate. Hosted final-patch SHA review/CI is still absent. |
| T2 — Python/OS test matrix | **PARTIAL** | Windows Python 3.12 R217 and WSL Python 3.10/3.12 full suites pass. WSL is the same physical PC as Windows. Windows Python 3.10, macOS and hosted exact-SHA matrix are missing. |
| T3 — no unresolved CRITICAL/HIGH defects | **UNKNOWN** | A separate read-only AI adversarial code review reported no confirmed HIGH/CRITICAL in its stated scope. The managed Deep Scan did not start because the parent environment lacks a managed filesystem permission profile. Windows NTFS hardlink alias behavior is not dynamically resolved; no hardlink leak was confirmed. |
| T4 — integrity, timestamp, attestation, anonymous download and restore | **PARTIAL** | The existing immutable `v1.0.0` was freshly verified (six anonymous asset hashes, GitHub attestation, local manifest and RFC 3161/CA/CRL checks) and prior offline restore evidence remains. It applies to older source `ed0d79c…`; the repair candidate has no exact-SHA GitHub attestation, immutable Release, or anonymous readback. Its immutable attached notes asset retains pre-publication wording. |
| T5 — Lean and differential vectors | **PASS (local scope only)** | Exact candidate local Lean 4.35.0 build/evaluation passed; vectors had no diff and 33/33 differential cases matched. Hosted final-SHA Lean check remains pending. |
| T6 — dependency, workflow, asset and version consistency | **FAIL for publishing this repair as `v1.0.0`** | The existing immutable `v1.0.0` targets older code, cannot be reused, and has stale wording in its attached notes asset. Dependency/workflow and version consistency for a successor release need exact-SHA CI; selecting a new SemVer is an owner decision. |
| T7 — final fixed-main SHA and distribution | **BLOCKED** | No PR has been created for this patch, no final main SHA exists, and no exact-final-SHA candidate assets have been produced. |

## Gate boundary

The [G0–G7 acceptance ledger](V1_ACCEPTANCE.md) is unchanged. Issue #5 latest body (updated 2026-11-30 00:17 UTC) records G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence remains UNPROVEN. Its P4 checkbox remains the G0–G7 track. This technical report does not convert those results to PASS. Academic review, external audit, independent custody and long-term preservation remain separate assurance statements.

## H / T / D / C / U

- **H:** exact release source and assets pass required tests, cryptographic verification, offline restore, and rejection regressions without unresolved critical/high defects.
- **T:** Windows local focused/full test logs; exact PR head hosted Python 3.10/3.12 and Windows/Linux/macOS checks; CodeQL/Lean checks; candidate RFC 3161 and fresh offline verification; anonymous asset/hash readback.
- **D:** Existing `v1.0.0` is published and its immutable assets reverified. The post-release repair candidate has passing local Windows R217 and WSL runs; T1/T2/T3/T4/T7 remain PARTIAL, UNKNOWN or BLOCKED and cannot be published by reusing `v1.0.0`.
- **C:** test pass on old SHA substituted for new SHA; candidate artifact mismatch; public tag collision; incomplete scan described as clean; unsupported skip counted as PASS.
- **U:** currently limited by absent hosted evidence for this patch, managed security scan startup failure, unresolved Windows hardlink behavior, finite 14-day workflow artifact retention, and lack of independent custody. No numerical TSA accuracy is asserted.

## Release decision

**NO-GO.** Keep `v1.0.0` immutable. Do not publish another version until T1–T7 are evidenced on one exact final main SHA and the owner approves the exact unoccupied SemVer and release operation.
