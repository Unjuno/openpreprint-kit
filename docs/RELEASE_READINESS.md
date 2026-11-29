# OpenPreprint Kit — Release Readiness (current readback)

**Readback:** 2026-11-29 JST. **Fixed Kit main:** `4442d403fcc00a72c08534ca1b69451cd28cea71`. **Existing software Release:** immutable `v1.0.0`, Release ID `462307265`, source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`.

## Current decision

**NO-GO for technical acceptance and issuance of a current-source `v1.0.0`.** The name `v1.0.0` is already occupied by an immutable release of older source. That release contains a confirmed MEDIUM private-key cleanup race and a stale attached Release Notes asset. The race is fixed in current main and required CI passes 9/9, but the current main has not been packaged as a versioned/timestamped software Release. The workflow hard-codes the occupied version. T3 remains UNKNOWN pending completion of the security review. Do not alter or reuse the immutable tag.

The G0–G7 acceptance criteria are unchanged. Last formal status remains **G0–G5 PARTIAL; G6–G7 BLOCKED; independence UNPROVEN**. The new technical readbacks below are evidence only; they do not make a gate PASS by themselves. Historical records are preserved in [`RELEASE_READINESS_PRE-2026-11-29-POSTRELEASE.md`](RELEASE_READINESS_PRE-2026-11-29-POSTRELEASE.md) and Git history.

## T1–T7 technical status

| ID | Status | Basis |
|---|---|---|
| T1 | PASS on current source candidate | 466-test hosted matrix jobs and fixed main race correction; not the existing v1.0.0 source. |
| T2 | PASS on current source candidate | 9/9 required CI; all per-OS/Python skips named and applicable combinations exercised. Same-PC WSL is not independent physical evidence. |
| T3 | UNKNOWN | CodeQL + zero open alert readbacks + targeted review; complete security review/Deep Scan not available. |
| T4 | PARTIAL | All six existing releases and 61 assets were verified; five papers were TSA/CRL checked and freshly restored. The Kit v1.0.0 is older source; no current-main software release exists. |
| T5 | PASS on current source candidate | Lean passed, 33/33 differential vectors match; formal proof scope remains limited. |
| T6 | FAIL for v1.0.0 | Workflow pins version to occupied immutable tag; attached notes asset is stale. |
| T7 | PARTIAL / NO-GO | Fixed-main required CI passes, but no distribution of fixed main has been created and independently reverified. |

## Current source, PRs and immutable releases

- Kit main `4442d403fcc00a72c08534ca1b69451cd28cea71`; no open Kit PRs. PR #85 fixed key cleanup and release-attestation retry. PR #86 aligned CodeQL action SHAs to allowlist. Post-merge checks passed.
- First paper main `213bb9541c9f0b50383a758e5d24ff6dbaa260cb`; four open dependency PRs: #7 CodeQL init update (7 failures/1 neutral), #6 PyYAML (conflicting merge state, 7 successes), #3 bibtexparser (6 failures), #1 CodeQL analyze update (6 failures/2 successes). No PR was changed in this work.
- Robustness-eval main `56ca4713d98b270975b7e790d2701b1f8a74e294`; #12 private-seal race fix has 17 successful checks but required review is absent; #11 and #1 dependency PRs each have 18 successful checks and remain `REVIEW_REQUIRED`. No review was fabricated, and no PR was merged.
- Immutable releases currently resolve: Kit v1.0.0; paper v1/v2; robustness-eval v1.0.0/v2.0.0/v2.0.1. Six `gh release verify` calls passed sequentially. 61 anonymous downloads matched their GitHub SHA-256 digests. The Kit v1.0.0 source SHA is `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f`.

## Verification evidence added

- Fixed-main CI run IDs: Quality `46268957233`, Validate `46268957384`, Lean `46268957237`, CodeQL Python `46268957259`; all success.
- Read-only paper verification: [run 46272231071](https://github.com/Unjuno/openpreprint-kit/actions/runs/46272231071), dispatched on fixed main `4442d403…`; anonymous retrieval, pinned-CA/current-CRL timestamp validation, release attestation, payload/citation checks and five fresh-runner offline restores all passed.
- 61/61 local anonymous asset digests matched; six checksum sets matched; five research TAR packages and two Kit source ZIPs were restored offline with path and CRC checks. Detailed hashes and raw results: [`main evidence`](../evidence/acceptance/technical-main-4442d40-2026-11-29/README.md), [`release readback`](../evidence/acceptance/anonymous-release-readback-2026-11-29/README.md).
- Existing Kit immutable asset notes retain a false pre-publication sentence. The repo correction document is not a replacement asset and cannot change the signed Release.

## Release path and owner decision

The exact requested version cannot be issued again because GitHub confirms the current `v1.0.0` Release and tag are immutable. To distribute the corrected current main, the owner must select/authorize a new SemVer (for example a patch version) and approve the corresponding version-aware workflow change. This is not an authorization to publish that new version. Before publication, run candidate-only timestamp and fresh offline verification for the exact main SHA, finish T3 review, regenerate all assets and confirm T1–T7. Never overwrite, delete, or retag the existing immutable v1.0.0.

Independent academic review, external audit, separate custody and long-term preservation remain distinct assurance items. No same-owner account is treated as an independent reviewer or custodian.

Robustness-eval PR #12 also has a local Windows 11 / Python 3.12 result: 452 tests, 435 pass, 17 skip, 0 failed/errors (log SHA-256 `43bcdaad38919af39ac4ec6218acbed5d1decec2387357eda18ff7b83a601b0cf`). The change is on an open branch, not current Kit main; 17 GitHub checks pass, but the repository's required review remains absent.
