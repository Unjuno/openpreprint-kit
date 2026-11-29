# OpenPreprint Kit — Technical Acceptance

**State:** candidate only; no Kit `v1.0.0` Release exists.
**Controlling criteria:** [`TECHNICAL_RELEASE_POLICY_2026-11-29.md`](TECHNICAL_RELEASE_POLICY_2026-11-29.md).
**Latest fixed main:** `2380fcc46d8b4108f1a0862b9bf394437cb626ca`.
**Candidate tested in the local Windows full suite:** code tree `a56f48e5f21e458c3ae6cb27b45f7feea03a5cd7`; its test evidence is committed at [`windows-full-suite-2026-11-29`](../evidence/acceptance/windows-full-suite-2026-11-29/). Later commits add only that evidence record. Candidate branch now also contains merge commits for PRs #81, #79, #75 and #76.

| Criterion | Current status | Evidence and remaining work |
|---|---|---|
| T1 Required features operate | **PARTIAL** | Windows full suite: 461 tests, 444 pass, 17 environment-specific skips, 0 failures/errors. Release-builder tests cover reproducibility, exact source SHA binding, archive traversal/CRC checks, tamper detection, timestamp binding and release gates. Existing PR #80 hosted self-application/readback evidence is successful on its exact older head. Run full exact-candidate CI and the live software-release candidate workflow. |
| T2 Python/OS test matrix | **PARTIAL** | Local Windows 11 / Python 3.12.10 run is recorded. Ten Windows symlink privilege tests skip locally; GitHub Windows runner must exercise them. Six POSIX launcher tests and one POSIX key-mode test skip locally; Linux/macOS CI must run them. Exact candidate Windows/macOS 3.10/3.12 and Linux 3.10/3.12 CI is pending. |
| T3 No known unresolved CRITICAL/HIGH defect | **UNKNOWN** | The audit found the private-key verifier did not re-check ACLs before reading. Candidate code now validates Windows SID DACLs and POSIX ownership/mode before reading; local Windows safe/unsafe ACL tests pass. No final diff security review or exact candidate CodeQL/CI has completed, so T3 is not PASS. |
| T4 Integrity, RFC 3161, immutable Releases, attestations, retrieval, restore | **PARTIAL** | Existing paper Release flows have successful hosted verification evidence on their recorded SHAs. The new Kit software bundle builder and verification tests pass locally, including proxy-disabled fresh restore contract checks. The Kit software bundle has not yet been built with a live TSA, stamped, attested, published, anonymously downloaded, or restored from a public Release. |
| T5 Lean proofs and differential vectors | **UNKNOWN on candidate** | The preceding main/PR #80 Lean workflow checked 33/33 vectors successfully. Candidate exact-SHA Lean CI is pending. No claim that Lean proves the production Python implementation. |
| T6 Locks, Actions, publication and version consistency | **PARTIAL** | Candidate integrates PR #81 CodeQL action pairing, #79 stable SemVer checks, #75 pypdf 7.1.1 and #76 PyYAML 6.0.4, plus a gated manual software-release workflow. Local locked dependency installation and Python tests pass. Exact candidate CI, review, and release-workflow execution remain pending. |
| T7 Required CI and distribution checks on final fixed main SHA | **UNKNOWN / NOT RUN** | Candidate is not yet pushed as a PR head and is not on main. Exact-SHA required CI and live candidate distribution verification have not run. |

## Release decision

**NO-GO for Kit `v1.0.0`.** T1–T7 are not all PASS. The local Windows result is evidence for one OS/interpreter only. The exact candidate still needs the security diff review, a protected PR with all mandatory checks on its latest head, normal merge to main, final-main CI, live RFC 3161 software bundle creation, fresh-runner offline restoration, Release attestation, anonymous asset byte comparison, and a read-back record. Existing paper Immutable Releases are unchanged.

This software-release decision is separate from G0–G7. Their current formal states remain G0–G5 **PARTIAL**, G6–G7 **BLOCKED**, and P4 **NO-GO**, as recorded in the current acceptance snapshot and Issue #5. No technical result here marks a G gate PASS or relaxes its formal criterion.
