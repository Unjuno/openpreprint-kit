# OpenPreprint Kit — Technical Acceptance

**Readback date:** 2026-11-29 JST.
**Fixed main / published source:** `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`.
**Release:** [`v1.0.0`](https://github.com/Unjuno/openpreprint-kit/releases/tag/v1.0.0), ID `462307265`, published and immutable.
**Criteria:** [`TECHNICAL_RELEASE_POLICY_2026-11-29.md`](TECHNICAL_RELEASE_POLICY_2026-11-29.md). G0–G7 remain separate and are not altered here.

**Current decision:** **NO-GO for technical completion.** A medium-severity concurrent key-creation cleanup defect was found in the exact published source. A fix and targeted regressions are being prepared on this follow-up branch; they are not part of the immutable `v1.0.0` source. The immutable release has not been rewritten or replaced.

## T1–T7 verdict

| Criterion | Status | Evidence / limitation |
|---|---|---|
| T1 Required features operate | **FAIL on published source** | A concurrency race in `scripts/private_seal.py:359-379` can delete a key file created by another invocation when exclusive creation fails. A branch fix now tracks which files this invocation actually created. Windows and Linux focused regression runs pass; full candidate CI is pending. |
| T2 Python/OS matrix | **PASS on published source** | The exact release ZIP was extracted on WSL2 Ubuntu 24.04.4 ext4 and tested on CPython 3.10.19: **464 total, 449 passed, 15 skipped, 0 failed/errors**. Combined with the fixed-main Windows/macOS 3.10/3.12 and Ubuntu 3.12 matrix, all required OS/interpreter combinations are measured for the released source. The follow-up patch still needs its complete CI matrix. WSL2 is on the same physical PC as Windows and is not an independent audit/custody environment. |
| T3 No known unresolved CRITICAL/HIGH defect | **UNKNOWN** | Current evidence includes successful fixed-main CodeQL and Windows ACL checks. The targeted review has found a medium-severity race; the full security review is not complete, so this report does not assert that all CRITICAL/HIGH defects have been ruled out. |
| T4 Integrity, RFC 3161, immutable release, attestation, anonymous retrieval and restore | **PASS with documented note-asset defect** | Live manifest timestamp verified; signed release attestation verifies; six `gh release verify-asset` checks pass; `verify-public` confirms exact source tag, immutable metadata and six anonymous byte-for-byte downloads; fresh runner restored and verified offline. The attached `RELEASE_NOTES_v1.0.0.md` asset has stale pre-publication wording; the mutable Release Notes field was corrected and the asset was preserved. This is listed as a residual documentation defect. |
| T5 Lean and differential vectors | **PASS** | Lean workflow passed on fixed main. Existing Lean/Python proof scope only; this is not a proof of the entire production Python implementation. |
| T6 Locks, Actions, publication, assets and versions | **PARTIAL** | Hash locks, action pins, version/tag/source SHA, manifest, checksums and attested assets are consistent. The immutable uploaded release-notes Markdown asset still contains pre-publication template text, even though the GitHub Release Notes field was corrected. The asset cannot be replaced without violating immutability. The first publish workflow also ended in failure because the attestation was not yet available at its first read; a bounded retry fix exists in the post-release work branch but is not part of the immutable release SHA. |
| T7 Required CI and distribution on fixed main | **PARTIAL** | Exact-main CI and release candidate passed on SHA `ed0d79c…`; the immutable release is read back with verified attestation, asset digests and anonymous downloads. The publish workflow's original run concluded failure because the attestation was not yet available at the first read; post-propagation read-only checks all passed. A bounded retry fix exists only on the follow-up branch and has not yet passed hosted CI. |

## Fixed-main matrix

The successful main quality run is [46257654866](https://github.com/Unjuno/openpreprint-kit/actions/runs/46257654866):

| Runner / Python | Total | Pass | Skip | Fail | Error | Job / evidence |
|---|---:|---:|---:|---:|---:|---|
| Windows 2025 / 3.10 | 464 | 448 | 16 | 0 | 0 | 141329862980 |
| Windows 2025 / 3.12 | 464 | 455 | 9 | 0 | 0 | 141329862514 |
| macOS 15 / 3.10 | 464 | 449 | 15 | 0 | 0 | 141329862526 |
| macOS 15 / 3.12 | 464 | 456 | 8 | 0 | 0 | 141329862264 |
| Ubuntu 24.04 / 3.12 | 464 | 456 | 8 | 0 | 0 | 141329862513 |
| WSL2 Ubuntu 24.04.4 / 3.10.19 | 464 | 449 | 15 | 0 | 0 | Local WSL2 run; raw log SHA-256 `1510f9f07128525f65d2fbef8f1283a602896f20619cf434fd4cf5780f87255d` |

Windows skips POSIX-only launcher and mode tests. Python 3.10 additionally skips seven Hypothesis property tests because that optional test dependency is not installed for Python 3.10 under the lock policy; Python 3.12 runs them. macOS/Linux skip the Windows-specific DACL, Win32 and junction tests; the Windows matrix runs them. The WSL2 3.10 run skips those eight Windows-only tests and the seven Python 3.10 Hypothesis tests. No skip is counted as a pass. The raw logs list all names and reasons. Full evidence and file hashes: [`software-release-v1.0.0-2026-11-29`](../evidence/acceptance/software-release-v1.0.0-2026-11-29/README.md).

## Follow-up race-fix regression (not part of v1.0.0)

The current working tree adds ownership-tracked key/receipt cleanup and deterministic collision regressions. These are candidate results only; they do not change the immutable release evidence above.

| Environment | Total | Pass | Skip | Fail | Error | Log SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| Windows 11 / CPython 3.12.10 / OpenSSL 3.5.6 | 466 | 446 | 20 | 0 | 0 | `b0972fe0a557185853f658dc9a20f20fa607437d82d4f7b716a928dd61b48b92` |
| WSL2 Ubuntu 24.04.4 / CPython 3.10.19 | 466 | 450 | 16 | 0 | 0 | `2bf6211a72030ba5ae21e93e9abe2b86a6fd47dabc52ff18ba5ce05ef692adea` |

Windows skips: 10 POSIX-only tests (one POSIX launcher case, five POSIX shell launcher cases, and four POSIX private-key mode/directory/race cases), plus 10 symlink privilege tests unavailable to this Windows token. The Linux run executes the POSIX cases and all portable symlink checks; it skips seven optional Hypothesis property tests because the dependency is unavailable on Python 3.10, six Windows DACL tests, and three Windows junction/Win32-specific tests. The safe DACL and SID regressions run in the Windows 3.12 suite. These are local runs on one physical PC; WSL is not independent from Windows.

Focused collision regressions also ran separately: Windows `test_private_seal.py` 15 total / 11 passed / 4 skipped / 0 failed or errors; WSL2 `test_private_seal.py` 15 / 9 / 6 / 0 / 0. Logs are `windows-current-race-fix-suite.log`, `linux-current-race-fix-suite.log`, and `linux-3.10-private-seal-race-regression.log` in the evidence directory. These results do not replace the required full hosted PR/final-main CI.

## Release and incident record

- Candidate-only run `46258270825`: tests, CA pin/CRL signature validation, RFC 3161 stamp/verify, checksums and fresh offline restore passed.
- Publishing run `46258497091`: built the exact SHA, re-ran tests/TSA/offline restore, then published immutable Release ID `462307265`.
- GitHub created the release attestation asynchronously. The first `gh release verify` ran about one second after publication and returned `no attestations for tag`; the workflow therefore ended `failure` before its own anonymous readback step. No second publication was attempted. After propagation, `gh release verify` returned exit 0, every `gh release verify-asset` passed, and `scripts/software_release.py verify-public` confirmed six anonymous downloads and digests. A bounded read-only retry was added to the publishing workflow in a follow-up PR.
- The uploaded `RELEASE_NOTES_v1.0.0.md` contains pre-publication placeholder wording. The Release page's Notes field now carries a correction while preserving the immutable six assets and tag. The original asset and SHA-256 remain in the evidence archive; the inconsistency cannot be removed from the immutable v1.0.0 assets.

## Newly found source defect and follow-up

The public `v1.0.0` source checks `key_path.exists()` before exclusive creation, then unconditionally unlinks both output paths on any exception. A competing invocation may create the key between those steps; when this invocation's POSIX `O_EXCL` or Windows `CREATE_NEW` fails, its cleanup deletes the other invocation's key. This is an integrity/availability race, assessed MEDIUM because it does not disclose the key. The follow-up branch sets ownership flags only after exclusive creation succeeds and adds simulated collision regressions for POSIX and Windows. Focused regression runs: Windows 11 / CPython 3.12.10 **15 tests, 11 passed, 4 platform skips**; WSL2 Ubuntu / CPython 3.10.19 **15 tests, 9 passed, 6 Windows-only skips**. These targeted runs do not substitute for hosted full-suite CI on the patched source.

## FACT / FAIL / UNKNOWN / BLOCKED

- **FACT:** Kit `v1.0.0` exists and is immutable. Fixed-main CI, live TSA/CRL checks, bundle verification, GitHub release attestation, six asset-attestation checks, anonymous byte comparison and separate-runner offline restore passed. Windows 3.10 ACL failures seen on an older candidate were corrected and the current matrix passes. A follow-up branch fix for the newly found key cleanup race passes targeted Windows and WSL regressions.
- **FAIL:** The exact published source has a reproducible-by-control-flow medium-severity race in private key cleanup. The first publish workflow invocation also reports failure because attestation verification raced GitHub's asynchronous attestation creation. The Release was nevertheless published and immutable. Read-only verification passed after propagation. The uploaded notes asset has stale pre-publication text; the Release Notes field contains an erratum.
- **UNKNOWN:** Full security review of the repository is incomplete. TSA accuracy is unspecified. A timestamp does not prove authorship or historical public availability. No independent scholarly/security audit or independent custody was performed.
- **BLOCKED / residual:** The immutable `v1.0.0` source and notes asset cannot be corrected in place. The branch fix is not part of the release. No replacement version is authorized by this task. Do not treat the release workflow's initial failed conclusion as a passing workflow run.

## Decision

**Technical release acceptance is NO-GO.** T1 fails on the immutable published source because of the key cleanup race; T3 is unknown pending the complete review; T6 and T7 remain partial. The patch is not part of `v1.0.0`, and that immutable release cannot be silently represented as corrected. No G0–G7 status is changed by this report. The formal operational and scholarly acceptance states remain in [`V1_ACCEPTANCE.md`](V1_ACCEPTANCE.md) and Issue #5.
