# OpenPreprint Kit — Technical Audit

**Readback date:** 2026-11-29 JST. **Scope:** engineering assessment for software technical release, not independent security certification or scholarly review.
**Candidate PR:** #83 at exact head `83defb393d74870a968fbf6374bf4042ac80518b`, against current main `2380fcc46d8b4108f1a0862b9bf394437cb626ca`. PR is open; candidate is not merged.
**Kit software Releases:** zero at the candidate evidence capture. Previously released immutable papers were only read and have not been changed.
**Raw evidence:** [`hosted CI bundle`](../evidence/acceptance/hosted-ci-pr83-83defb393d74870a968fbf6374bf4042ac80518b/README.md), with per-file SHA-256 manifest.

## H / T / D / C / U assessment

### H1 — Exact source and distribution identity

- **H:** A release bundle is bound to one full source SHA and detects changed, unsafe or incomplete archive members.
- **T:** Candidate full CI, software-release unit tests and archive traversal/path-collision/mutation tests.
- **D:** PR #83 full CI passed; local software-release/ACL focused suite passed 12/12. CI artifact source ZIP for the candidate is SHA-256 `a7e66010fc69c4dc558c24915008a10cba06a3dd1b056995df45221d277110bc`.
- **C:** Candidate implementation behavior passed the recorded regression checks. A final published Kit distribution has not yet been created or compared publicly.
- **U:** Exact final main archive hash, public immutable release metadata and asset readback are unmeasured.

### H2 — RFC 3161, X.509, CRL and publication order

- **H:** The timestamp covers the final software manifest and publication stops unless trust chain, revocation and readback checks pass.
- **T:** Candidate workflow contract tests and first-paper hosted timestamp verification; live Kit software candidate workflow remains required.
- **D:** On PR head, first-paper timestamp and fresh verification passed (`46255855219`), as did separate-runner paper archive restore (`46255855202`). Candidate workflow pins the TSA CA digest and verifies the signed CRL before timestamping.
- **C:** The existing paper flow is observed to pass. That does not prove a Kit software bundle was timestamped.
- **U:** Live timestamp accuracy and trust-policy result for the Kit software bundle, plus actual Release readback, remain unknown.

### H3 — Private-key ACL boundary

- **H:** Broad, inherited or unknown access is rejected before a private key is read or created.
- **T:** Windows safe ACL case, broad-read SID, localized trustee display-name, inherited ACE, unknown SID and verify-time recheck; Unix mode cases on POSIX.
- **D:** Current PR head Windows 3.10 and 3.12 full suites pass (464 tests each). Unix matrix runs cover POSIX checks; Unix logs skip Windows-only DACL/Win32 cases. Previous Windows 3.10 failure from PowerShell module resolution is preserved, diagnosed and followed by a passing current run.
- **C:** The tested candidate Windows ACL path succeeds, including the SID-based cases included in the matrix. This supports, but does not amount to, independent security certification.
- **U:** Host compromise/admin compromise and untested ACL combinations remain outside the observed test evidence.

### H4 — API credentials and network boundary

- **H:** Authenticated metadata reads do not forward credentials through proxy-selected or redirected destinations.
- **T:** Code and tests for proxy-disabled opener and refused redirects; anonymous asset retrieval behavior.
- **D:** Current candidate checks pass, including CodeQL and CI regression jobs. Release workflow uses a separate read-only admin token only for preflight and a GitHub token for release writes after explicit publish input.
- **C:** The guarded workflow and tested code paths pass; the release write and public readback path has not yet run.
- **U:** Actual hosted behavior for Kit release publication and anonymous retrieval remains unmeasured.

### H5 — Cross-platform behavior and formal checks

- **H:** Applicable required tests execute on Windows, Linux and macOS for Python 3.10 and 3.12, and formal/vector workflows pass on the candidate.
- **T:** Exact candidate Actions full-suite matrix, Lean workflow, and raw logs.
- **D:** Each of Windows 3.10, Windows 3.12, macOS 3.10, macOS 3.12 and Ubuntu audit 3.12 ran 464 tests. Results respectively: 448/455/449/456/456 passed, 16/9/15/8/8 skipped, zero failures/errors. Lean passed on exact PR head. Skip reasons and applicable-platform coverage are enumerated in the raw evidence README.
- **C:** T2 is PASS for this PR candidate; T5 is PASS for recorded Lean scope. Neither substitutes for a final-main run.
- **U:** Final fixed-main CI and distribution test remain unrun because the PR is not merged.

### H6 — Security posture and residual review

- **H:** No known unresolved CRITICAL/HIGH software defect remains in the release candidate.
- **T:** Current candidate full CI, CodeQL/code scanning, targeted regressions, review of known prior defects and software-release gate tests.
- **D:** All 24 PR checks are successful; no new CodeQL alerts are reported. The known Windows ACL module-resolution failure is corrected; a previously identified `tee` pipeline status-loss issue was fixed with `set -euo pipefail` and a regression test.
- **C:** No currently known reproducible CRITICAL/HIGH regression is evident in these checks. This is an owner-directed technical review and not a claim of complete absence of security defects.
- **U:** Independent human security review/external audit remains unperformed. T3 stays PARTIAL pending final main and remaining release validation.

### H7 — Release publication and immutable retrieval

- **H:** Only a fixed-main SHA with all mandatory checks can be used to publish; release assets are immutable and match the attested, timestamped bundle byte-for-byte.
- **T:** Candidate workflow has a false-by-default, manual candidate mode; exact SHA mandatory-check pagination; fresh offline verification; a distinct publish job gated on `publish=true`; draft readback; immutable metadata check; attestation verification and anonymous asset comparison.
- **D:** Workflow code and contract tests are part of the passing candidate CI. No Kit release exists at capture, so the actual publication procedure is not yet evidenced end-to-end.
- **C:** Workflow design is guarded and test-covered. T4/T7 cannot pass on design evidence alone.
- **U:** Live `v1.0.0` run, release ID, tag commit, immutable flag, asset hashes, signature/attestation and anonymous byte equality are unknown.

## Skip reconciliation

Windows: six POSIX shell integration tests and three POSIX permission tests skip; they run on POSIX. On Python 3.10 only, seven Hypothesis property tests skip because the optional Hypothesis test dependency is unavailable under the Python 3.10 lock setup; the Python 3.12 audit/macOS matrix runs them. macOS/Ubuntu skip five Windows ACL and three Windows Win32/junction tests, which run on both Windows matrix versions. No skip is counted as a pass. Exact test names/reasons are in the raw logs. Earlier failed Windows 3.10 test results are separately labeled historical and not mixed into the current passing counts.

## Current decision

**NO-GO now.** The PR has 24 successful checks but is still open. T1/T3/T4/T6 are partial, T2/T5 pass only on candidate, and T7 is not run on final main. Merge normally, re-run exact-main checks, run the software release in candidate mode, inspect the evidence, then use the owner-authorized publish mode only if every T1–T7 requirement is actually satisfied. Never bypass a failing check or change formal criteria to make the result pass.

## Separate assurances

G0–G7 statuses are unchanged from the current formal acceptance ledger and Issue #5. Independent academic review, external security audit, independent custody and long-term preservation guarantees remain separate, incomplete assurance work; this report does not mark them PASS or substitute AI review for a human.
