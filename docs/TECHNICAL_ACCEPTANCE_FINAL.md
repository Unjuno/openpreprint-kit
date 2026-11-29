# OpenPreprint Kit — Technical Acceptance

**State:** candidate only; no Kit `v1.0.0` Release exists.
**Controlling criteria:** [`TECHNICAL_RELEASE_POLICY_2026-11-29.md`](TECHNICAL_RELEASE_POLICY_2026-11-29.md).
**Latest fixed main:** `2380fcc46d8b4108f1a0862b9bf394437cb626ca`.
**Candidate tested in the local Windows full suite:** source commit `5b0e4a87836a9a249e1b6cb4be909785aed5d3a2`; evidence is [`windows-full-suite-2026-11-29-r2`](../evidence/acceptance/windows-full-suite-2026-11-29-r2/). Candidate branch contains merge commits for PRs #81, #79, #75 and #76 plus Windows ACL, ZIP portability, and complete check-run pagination fixes.

| Criterion | Current status | Evidence and remaining work |
|---|---|---|
| T1 Required features operate | **PARTIAL** | Exact-candidate Windows full suite: 464 tests, 445 pass, 19 environment-specific skips, 0 failures/errors. All 12 focused release/ACL regressions pass, including portable ZIP collisions and pagination guard. Exact-candidate hosted CI and live software-release candidate workflow remain. |
| T2 Python/OS test matrix | **PARTIAL** | Local Windows 11 / Python 3.12.10 full run is recorded. POSIX private-seal tests also pass on Ubuntu 24.04.4 / Python 3.12.3 in WSL on the same physical PC (not an independent machine). Ten Windows symlink privilege tests skip locally and require hosted Windows; six POSIX launcher tests remain for Linux/macOS; three POSIX key/directory permission tests passed in WSL. Exact candidate Windows/macOS/Linux 3.10/3.12 CI is pending. |
| T3 No known unresolved CRITICAL/HIGH defect | **UNKNOWN** | Candidate fixes the known private-key ACL and Windows ZIP normalization gaps; local exact-source tests pass. The dedicated Codex Security diff scanner could not start; separate AI review findings were fixed, but no independent human security audit or complete hosted CI exists yet. |
| T4 Integrity, RFC 3161, immutable Releases, attestations, retrieval, restore | **PARTIAL** | Existing paper Release flows have successful hosted verification evidence on their recorded SHAs. The new Kit software bundle builder and verification tests pass locally, including proxy-disabled fresh restore contract checks. The Kit software bundle has not yet been built with a live TSA, stamped, attested, published, anonymously downloaded, or restored from a public Release. |
| T5 Lean proofs and differential vectors | **UNKNOWN on candidate** | The preceding main/PR #80 Lean workflow checked 33/33 vectors successfully. Candidate exact-SHA Lean CI is pending. No claim that Lean proves the production Python implementation. |
| T6 Locks, Actions, publication and version consistency | **PARTIAL** | Candidate integrates PR #81 CodeQL action pairing, #79 stable SemVer checks, #75 pypdf 7.1.1 and #76 PyYAML 6.0.4, plus a gated manual software-release workflow. Local locked dependency installation and Python tests pass. Exact candidate CI, review, and release-workflow execution remain pending. |
| T7 Required CI and distribution checks on final fixed main SHA | **UNKNOWN / NOT RUN** | Candidate is not yet pushed as a PR head and is not on main. Exact-SHA required CI and live candidate distribution verification have not run. |

## Release decision

**NO-GO for Kit `v1.0.0`.** T1–T7 are not all PASS. The local Windows result is evidence for one OS/interpreter only. The candidate still needs a protected PR with mandatory checks on its latest head, required cross-platform/Lean/CodeQL CI, normal merge to main, final-main CI, live RFC 3161 software bundle creation, fresh-runner offline restoration, Release attestation, anonymous asset byte comparison, and a read-back record. Existing paper Immutable Releases are unchanged.

This software-release decision is separate from G0–G7. Their current formal states remain G0–G5 **PARTIAL**, G6–G7 **BLOCKED**, and P4 **NO-GO**, as recorded in the current acceptance snapshot and Issue #5. No technical result here marks a G gate PASS or relaxes its formal criterion.
