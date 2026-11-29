# OpenPreprint Kit — Technical Acceptance

**Current decision:** `NO-GO` for publishing Kit `v1.0.0`; required T1–T7 evidence has not yet been completed on a fixed final `main` SHA.
**Current candidate:** PR #83, head `83defb393d74870a968fbf6374bf4042ac80518b`, based on main `2380fcc46d8b4108f1a0862b9bf394437cb626ca`. The PR remains open and unmerged.
**Controlling criteria:** [`TECHNICAL_RELEASE_POLICY_2026-11-29.md`](TECHNICAL_RELEASE_POLICY_2026-11-29.md). G0–G7 stay governed by [`V1_ACCEPTANCE.md`](V1_ACCEPTANCE.md) and are reported independently.
**Evidence bundle:** [`hosted-ci-pr83-83defb393d74870a968fbf6374bf4042ac80518b`](../evidence/acceptance/hosted-ci-pr83-83defb393d74870a968fbf6374bf4042ac80518b/README.md). Its checksums are in the adjacent `SHA256SUMS`.

## Fixed technical criteria assessment

| Criterion | Status | Evidence and remaining requirement |
|---|---|---|
| T1 Required features operate | **PARTIAL** | PR #83 exact-head matrix passed. Its self-application passed (run `46255855212`); focused software-release and ACL regressions passed locally 12/12. The full software release candidate workflow, including the Kit bundle's live timestamp and public verification, has not run. |
| T2 Python/OS test matrix | **PASS on PR candidate; final-main pending** | Five exact-head full-suite logs: Windows 3.10 `464=448+16`, Windows 3.12 `464=455+9`, macOS 3.10 `464=449+15`, macOS 3.12 `464=456+8`, Ubuntu audit 3.12 `464=456+8`; each has 0 failures and 0 errors. Every skip is explained in the evidence README and exercised on its applicable OS/interpreter. Final-main run remains required by T7. |
| T3 No known unresolved CRITICAL/HIGH defect | **PARTIAL** | Windows ACL logic uses SID-based DACL checks, rejects broad/inherited/unknown trustees, and verifies parent directory ACLs. Latest Windows 3.10/3.12 candidate suites both pass. Automated CodeQL/code scanning and regression checks pass; no independent security audit or complete proof of absence of vulnerabilities is claimed. |
| T4 Integrity, RFC 3161, immutable Releases, attestations, retrieval, restore | **PARTIAL** | Existing first-paper timestamp/fresh verification, anonymous readback, and offline restore workflows passed on the PR SHA. These are paper-release checks. No Kit software bundle has yet completed its own live TSA, attestation, immutable publication, anonymous byte comparison, and fresh offline restore. |
| T5 Lean proofs and differential vectors | **PASS on PR candidate; final-main pending** | Lean workflow passed on the exact PR head (runs `46255853397`, `46255855320`). The claim is limited to checked Lean properties/vectors, not formal verification of all production Python behavior. |
| T6 Locks, Actions, publication and version consistency | **PARTIAL** | CodeQL action pairing, dependency locks and gated software release workflow are covered by successful candidate checks and local tests. Release workflow remains unexercised against actual Kit v1.0.0 preconditions and public assets. |
| T7 Required CI and distribution checks on final fixed main SHA | **NOT RUN** | PR #83 is unmerged. After normal integration, exact-main required checks and the Kit software release candidate workflow must pass. |

## Observed CI and skip accounting

The current PR head has 24 successful checks on GitHub (Quality `46255853401`/`46255855234`, Validate `46255853400`/`46255855225`, Lean `46255853397`/`46255855320`, CodeQL Python `46255855204`, GitHub CodeQL `141324416660`, self-application `46255855212`, first-paper timestamp `46255855219`, and first-paper readback/offline restore `46255855202`). Full suite counts and raw-log hashes are in the evidence bundle.

The earlier Windows 3.10 failure is retained as historical evidence: 464 tests, 4 failures, 17 errors, 13 skipped, due to PowerShell `Microsoft.PowerShell.Security` module import resolution (`FormatXmlUpdateException`). The current candidate's Windows 3.10 and 3.12 jobs pass after pinning the built-in security module path. The historical failed run is not conflated with current candidate results.

## FACT / FAIL / UNKNOWN / BLOCKED

- **FACT:** PR #83's current required checks are successful; Windows, macOS and Linux logs for applicable Python versions each show 464 tests, 0 failures and 0 errors. The exact candidate is not main.
- **FAIL:** No reproducible current-candidate failing check is present. An older Windows 3.10 run failed as described above; its cause was corrected and the current Windows suite passes.
- **UNKNOWN:** The Kit software bundle's live RFC 3161 result, exact public asset hashes, GitHub attestation, immutable status, anonymous byte readback and fresh offline restoration have not yet been measured. No independent external security audit was performed.
- **BLOCKED:** Final-main acceptance cannot be established until the PR is merged and required workflows run on the resulting main SHA. If repository permission or protected-branch requirements prevent the owner-authorized publish workflow, that external blocker must be reported rather than bypassed.

## Release decision and separate G gates

**NO-GO for Kit `v1.0.0` now.** T1, T3, T4 and T6 are partial; T7 is not run on final main. The signed software release workflow must complete all gates and public verification on the fixed final main SHA before publication.

The current G0–G7 statuses remain those recorded in the dated acceptance ledger and Issue #5; this technical report does not mark any G gate PASS or change a formal criterion. Independent academic review, external security audit, independent custody and long-term preservation are not claimed complete.
