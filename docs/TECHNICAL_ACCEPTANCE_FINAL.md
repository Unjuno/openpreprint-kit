# OpenPreprint Kit — technical acceptance (2026-11-30)

> **Current acceptance readback (2026-12-01, after PR #97):** exact main is `790bf5800a249ffa3ff7cb5df90a9b4e0b00093f`. Required CI passed 9/9 jobs; all Python 3.10/3.12 Linux, Windows and macOS suites, Lean/CodeQL, candidate RFC 3161 verification and fresh-runner offline restore succeeded. Candidate run [46492271244](https://github.com/Unjuno/openpreprint-kit/actions/runs/46492271244) used `publish=false`; no current-source public Release exists. Full test/SKIP and hash accounting is in [the exact-main evidence record](../evidence/acceptance/technical-release-candidate-v1.0.1-790bf580-2026-12-01/README.md). Existing immutable `v1.0.0` identifies older source `ed0d79c…` and remains unchanged.

The current assessment follows the unchanged T1–T7 policy in [TECHNICAL_RELEASE_POLICY_2026-11-29.md](TECHNICAL_RELEASE_POLICY_2026-11-29.md). It does not bypass branch protection or authorize mutation of an existing immutable Release.

The sections marked historical below preserve the 2026-11-30 baseline. The current T1–T7 assessment and exact-main evidence are in the post-PR #97 follow-up linked above.

## Historical target and result (2026-11-30; superseded by post-PR #96 follow-up)

- Live Kit `main` at readback: `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`.
- Local change set: product fixes are commits `885820d` and `2923c55`; Windows portability test correction is `260dc98`; deterministic source archive fix is exact local commit `df04ae23f01ffa5b622997bd43ade50daf8caa70` on branch `codex/technical-audit-evidence-2026-11-30`, based on Kit main `d709a38…`. It contains Windows ACL/signature hardening, race-safe file staging, bounded PDF validation, and the `core.autocrlf` regression/fix. This is not an accepted GitHub head.
- Existing immutable Kit Release: `v1.0.0`, ID `462307265`, source SHA `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. Do not edit, delete, or reuse it.
- Previous candidate-only `v1.0.1` run `46296817234` is based on pre-fix SHA `d709a38`; it is not evidence for this change set. It did not publish a Release.
- The already-published `v1.0.0` was freshly checked read-only: GitHub attestation verification passed; six assets downloaded without GitHub token variables matched all published digests; local source-bundle and RFC 3161/CA/CRL verification passed. Evidence: [anonymous readback](../evidence/acceptance/software-release-v1.0.0-2026-11-29/anonymous-readback-2026-11-30.json). This verifies the immutable release at `ed0d79c…`, not the post-release patch.

## Historical exact-source local evidence (R204, 2026-11-30)

Source base `ea327f0e03f0482a12e2c88dc4199c8cb9ced143`; clean Git clone in Ubuntu 24.04.4 under WSL2 (same physical PC as Windows). Original exact-clone runs are retained. R211/R212 repeated full suites on that clone with the POSIX launcher test skip correction: Python 3.10.19, 482 total / 463 PASS / 19 SKIP / 0 FAIL / 0 ERROR (log SHA-256 `4cbc29a1eb2a9fc92bbeac7337a0b85808e8b13d1aa935436fed5ef4bc9a1ba0`); Python 3.12.3, 482 / 470 / 12 / 0 / 0 (log SHA-256 `c048c26f4090dc6bd2bf825a8ec1dffd39dea73d1251623d729aa1433745d72e`). Skip reasons are in raw logs and the evidence README. Lean 4.35.0 local build/evaluation passed, generated vectors had no diff, and differential checks matched 33/33. Evidence: [R204 package](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-ea327f0/linux-wsl2-exact-ea327f0-r204/).
## Latest Windows and release-bundle evidence (R213–R220)

On exact local commit `df04ae23f01ffa5b622997bd43ade50daf8caa70`, Windows 11 Home build 26300 / repository `.venv` CPython 3.12.10 / OpenSSL 3.5.6 R219 ran 482 tests: 462 PASS, 20 SKIP, 0 FAIL, 0 ERROR. The 20 skips are 10 POSIX-only methods, 8 Windows symlink tests skipped for unavailable privilege, and 2 opt-in Windows symlink tests requiring `OPK_WINDOWS_SYMLINK_TESTS` plus privilege. R219 log SHA-256 `4b396ccfab46d67e29820029aef8117557468b37c8a89f207672a323802410af`; environment record is in the R219 evidence manifest. The software-release module R220 passed 14/14, including forced `core.autocrlf=true` and byte-equality regression. R216 had 11 setup errors because OpenSSL was missing from PATH; R214 used incompatible global `bibtexparser 1.4.3`. Both are preserved diagnostics and excluded from acceptance.

A local candidate-only `v1.0.1` bundle from source `df04ae2…` passed build, finalize, and verification; RFC 3161 signature, pinned CA, current signed CRL/full chain, six-asset manifest, and proxy-disabled clean-directory restore passed. Source ZIP SHA-256 is `2ce9b20499bf7480c843b7eca291bc812c27414696ea1cc105b68e93adfeb0b2`; manifest SHA-256 `fe67db48dec1caeb12e541dd5bb84044172c1c4775767e950d4aeafee0fdd0de`. The release-note asset matched the archived file exactly; 524 regular source files were restored. This was one local machine; no GitHub Release, attestation, fresh runner, or anonymous public retrieval was performed. `v1.0.1` remains an unapproved local candidate label.

## Historical T-gate assessment (2026-11-30; superseded by the current follow-up)

| Gate | Result | Evidence and remaining proof |
|---|---|---|
| T1 — required features | **PARTIAL** | Full local Windows R219 and WSL R211/R212 suites and targeted security regressions pass on the repair candidate. Hosted final-patch SHA review/CI is still absent. |
| T2 — Python/OS test matrix | **PARTIAL** | Windows Python 3.12 R219 and WSL Python 3.10/3.12 full suites pass. WSL is the same physical PC as Windows. Windows Python 3.10, macOS and hosted exact-SHA matrix are missing. |
| T3 — no unresolved CRITICAL/HIGH defects | **UNKNOWN** | A separate read-only AI adversarial code review reported no confirmed HIGH/CRITICAL in its stated scope. The managed Deep Scan did not start because the parent environment lacks a managed filesystem permission profile. Windows NTFS hardlink alias behavior is not dynamically resolved; no hardlink leak was confirmed. |
| T4 — integrity, timestamp, attestation, anonymous download and restore | **PARTIAL** | Existing immutable `v1.0.0` was freshly verified for older source `ed0d79c…`. New local candidate `df04ae2…` passed six-asset SHA/manifest, RFC 3161/CA/CRL and proxy-disabled local restore, with byte-identical release notes. It has no exact-SHA GitHub attestation, immutable Release, fresh runner, or anonymous public readback; its version label is not owner-approved. The immutable `v1.0.0` notes asset retains pre-publication wording. |
| T5 — Lean and differential vectors | **PASS (local scope only)** | Exact candidate local Lean 4.35.0 build/evaluation passed; vectors had no diff and 33/33 differential cases matched. Hosted final-SHA Lean check remains pending. |
| T6 — dependency, workflow, asset and version consistency | **FAIL for publishing this repair as `v1.0.0`** | The existing immutable `v1.0.0` targets older code, cannot be reused, and has stale wording in its attached notes asset. Local `v1.0.1` is a candidate label only, not owner approval. Dependency/workflow and successor version consistency still need exact-SHA CI and an owner version decision. |
| T7 — final fixed-main SHA and distribution | **BLOCKED** | No PR has been created for this patch, no final main SHA exists, and no exact-final-SHA candidate assets have been produced. |

## Gate boundary

The [G0–G7 acceptance ledger](V1_ACCEPTANCE.md) is unchanged. Issue #5 latest body (updated 2026-11-30 00:17 UTC) records G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence remains UNPROVEN. Its P4 checkbox remains the G0–G7 track. This technical report does not convert those results to PASS. Academic review, external audit, independent custody and long-term preservation remain separate assurance statements.

## Historical H / T / D / C / U record (2026-11-30)

- **H:** exact release source and assets pass required tests, cryptographic verification, offline restore, and rejection regressions without unresolved critical/high defects.
- **T:** Windows local focused/full test logs; exact PR head hosted Python 3.10/3.12 and Windows/Linux/macOS checks; CodeQL/Lean checks; candidate RFC 3161 and fresh offline verification; anonymous asset/hash readback.
- **D:** Existing `v1.0.0` is published and its immutable assets reverified. The repair has passing local Windows R219, WSL suites, and candidate cryptographic/offline checks; T1/T2/T3/T4/T7 remain PARTIAL, UNKNOWN or BLOCKED. The repair cannot be published by reusing `v1.0.0`.
- **C:** test pass on old SHA substituted for new SHA; candidate artifact mismatch; public tag collision; incomplete scan described as clean; unsupported skip counted as PASS.
- **U:** currently limited by absent hosted evidence for this patch, managed security scan startup failure, unresolved Windows hardlink behavior, finite 14-day workflow artifact retention, and lack of independent custody. No numerical TSA accuracy is asserted.

## Historical release decision (2026-11-30; superseded by the current follow-up)

**NO-GO.** Keep `v1.0.0` immutable. Do not publish another version until T1–T7 are evidenced on one exact final main SHA and the owner approves the exact unoccupied SemVer and release operation.
