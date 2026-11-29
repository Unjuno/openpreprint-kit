# OpenPreprint Kit — Technical Acceptance Final

**Readback:** 2026-11-30 JST
**Fixed Kit main:** `5f58457d4f2e058d740b5a1c05a535d08ab78441`
**Existing immutable software Release:** `v1.0.0`, Release ID `462307265`, source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`

This is a current technical acceptance snapshot. It does not revise the formal G0–G7 criteria in [`V1_ACCEPTANCE.md`](V1_ACCEPTANCE.md) or change the existing Release.

## Decision

**NO-GO for a new current-source Release.** The existing immutable `v1.0.0` points to older source and cannot be reused. Main has passing CI, but T3 is UNKNOWN and current-main Kit distribution evidence is incomplete. A version-aware workflow fix is locally tested, unmerged and without GitHub CI. Do not publish until T1–T7 are all supported on the exact final SHA and the owner approves the exact version.

## T1–T7

| ID | Verdict | Evidence and limitation |
|---|---|---|
| T1 Required features | **PASS on current main** | Required GitHub checks and platform matrix pass. Windows ACL/DACL/SID and private-key collision regressions run on Windows. Existing immutable `v1.0.0` source is older and has a MEDIUM cleanup defect. |
| T2 Python / OS matrix | **PASS on current main** | Required 9/9 checks pass for Python 3.10/3.12 across Windows, macOS, Ubuntu. Local Windows supplemental suite: 473 total, 453 pass, 20 skip, 0 fail, 0 errors on the patch snapshot before final workflow ordering assertion; final targeted workflow suite 14/14 passed. |
| T3 No unresolved CRITICAL/HIGH defect | **UNKNOWN** | The full security scan did not complete; no claim of zero findings. The old immutable Release has the confirmed MEDIUM issue. |
| T4 Integrity, TSA, attestation, anonymous retrieval and restore | **PARTIAL** | Paper self-application and RFC 3161 + fresh-runner offline restore pass on paper main `ecfc84d…`. Current Kit main has no corresponding timestamped versioned Release or anonymous asset readback. |
| T5 Lean and differential vectors | **PASS on current main** | Lean job succeeded and 33/33 differential vectors matched. The proof scope is limited to the stated model and vectors. |
| T6 Locks, Actions and release version consistency | **FAIL for `v1.0.0`; candidate fix pending** | The immutable version is occupied. Local patch makes the workflow version-aware and renders versioned notes; 14 targeted tests pass. No PR, GitHub CI or main integration exists yet. |
| T7 Exact final-main CI and distribution | **PARTIAL / NO-GO** | Main exact-SHA CI is green. Candidate build, RFC3161 package evidence, attestation, anonymous retrieval and exact-source restore remain absent for current Kit main. |

## Measured hosted main matrix

All rows refer to Kit main `5f58457d4f2e058d740b5a1c05a535d08ab78441`. Each test row ran 471 tests; zero failures and errors:

| Runner | Python | Total | Passed | Skipped | Failed | Errors |
|---|---:|---:|---:|---:|---:|---:|
| Windows Server 2025 | 3.10 | 471 | 454 | 17 | 0 | 0 |
| Windows Server 2025 | 3.12 | 471 | 461 | 10 | 0 | 0 |
| macOS 15 | 3.10 | 471 | 455 | 16 | 0 | 0 |
| macOS 15 | 3.12 | 471 | 462 | 9 | 0 | 0 |
| Ubuntu 24.04 hosted audit | 3.12 | 471 | 462 | 9 | 0 | 0 |
| Validate | 3.10 | 471 | 455 | 16 | 0 | 0 |
| Validate | 3.12 | 471 | 462 | 9 | 0 | 0 |

Required contexts: Validate 3.10/3.12, audit, Lean, Windows regression 3.10/3.12, macOS regression 3.10/3.12, CodeQL Python — **9/9 success**. Python 3.10 skips seven optional Hypothesis properties. Windows skips POSIX-only shell/key permission cases; macOS and Linux skip Windows-only DACL, junction and Win32 API cases. The applicable counterpart cases are exercised on Windows. The detailed local Windows skip names and reasons are in [`technical-windows-local-2026-11-30`](../evidence/acceptance/technical-windows-local-2026-11-30/README.md); skips are not counted as passes.

## Linked repositories and immutable state

- Kit main `5f58457…`; no open Kit PRs at readback.
- First paper main `ecfc84d56b7fd0714b7850fb797630999faa896f`; PR #10 merged, required post-merge CI passed. Open dependency PR #6 is conflicting; PR #3 is behind with prior failures.
- Robustness-eval main `56ca4713d98b270975b7e790d2701b1f8a74e294`; PR #12 key-collision fix has successful checks but remains blocked on required review. Same-owner accounts are not independent reviewers.
- Kit immutable `v1.0.0` Release ID `462307265` points to source `ed0d79c…`, not current main. Do not edit/delete/retag it. Its source ZIP digest is `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f`.

Paper workflows on exact paper main: self-application run [46286052049](https://github.com/Unjuno/openpreprint-kit-paper/actions/runs/46286052049) passed, including four negative controls. RFC 3161 and fresh-runner restore run [46286073465](https://github.com/Unjuno/openpreprint-kit-paper/actions/runs/46286073465) passed. The preservation archive SHA-256 is `cb5b5c023c8871899bb037507c647fad8f0c4fc54f94f63a91f6b5961ecf7221`. These Actions artifacts have a 14-day retention period and do not establish independent custody or long-term retention. PDF byte reproducibility is UNKNOWN: two builds had equal page count, extracted text and metadata but different byte hashes.

## G0–G7 status separation

Last formal ledger status Issue #5 R202: **G0–G5 PARTIAL; G6–G7 BLOCKED; independence UNPROVEN.** The technical reruns above are evidence only and do not upgrade any gate. Independent review, external audit, separate custody and long-term preservation remain distinct assurance work; their incomplete state is not hidden or converted to PASS.

## Release prerequisite

The requested `v1.0.0` cannot be issued again. A new version must be explicitly chosen and approved by the owner. After the local version-aware workflow patch is reviewed, merged, and passes exact-main CI, run candidate-only generation on that selected version, complete T3, verify the resulting assets and restore, and reassess T1–T7 on that exact source. No Release was published during this readback.
