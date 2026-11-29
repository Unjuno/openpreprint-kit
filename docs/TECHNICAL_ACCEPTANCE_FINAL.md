# OpenPreprint Kit — Technical Acceptance

**State:** candidate only; no Kit `v1.0.0` Release exists.
**Controlling criteria:** [`TECHNICAL_RELEASE_POLICY_2026-11-29.md`](TECHNICAL_RELEASE_POLICY_2026-11-29.md).
**Pre-change fixed main:** `39346736ce91371b957ddbfa9b045cbe9409494f`.
**Evidence candidate:** PR #80 `89095e03583722e529aa2ad9a69b780b775e2978` plus the pending private-key verification fix in this working branch.

| Criterion | Status | Evidence and remaining work |
|---|---|---|
| T1 Required features operate | **PASS on PR #80 baseline; candidate retest required** | Full 444-test PR suite, first-paper self-application, four negative cases and rejection of an unapproved draft. Re-run after the key fix and PR integration. |
| T2 Python/OS test matrix | **PASS on PR #80 baseline; candidate retest required** | Windows 3.12, macOS 3.12, Linux 3.12, and Linux Python 3.10 all passed. Skip categories are recorded in [`TECHNICAL_AUDIT_FINAL.md`](TECHNICAL_AUDIT_FINAL.md) and run on their applicable OS/interpreter. New key tests must pass on the final candidate. |
| T3 No known unresolved CRITICAL/HIGH defect | **FAIL on prior main; FIX IN PROGRESS** | The audit found that `private_seal.verify()` did not re-check permissions before reading a key. The candidate adds a Windows SID DACL check and POSIX owner/mode check plus regression tests. Do not accept T3 until focused tests, complete CI, source review, and alert readback pass on the integrated candidate. |
| T4 Integrity, RFC 3161, immutable Releases, attestations, retrieval, restore | **PASS for exercised paper paths; UNKNOWN for the Kit software distribution** | Five immutable paper Releases/55 assets were verified anonymously; Release attestations and five RFC 3161 proofs passed; five preservation archives restored on a fresh runner with network proxies blocked. The Kit software package, timestamp, Release attestation and anonymous restore do not yet exist. |
| T5 Lean proofs and differential vectors | **PASS for the checked corpus** | Lean build and all 33 Python/Lean vectors passed on main and PR #80. This does not formally verify Python. |
| T6 Locks, Actions, publication and version consistency | **PARTIAL** | Hash-locked install and current CI pass. PR #79 adds stable SemVer enforcement; PR #81 groups paired CodeQL action updates; #75/#76 update pinned dependencies. These PRs must be integrated and validated together. The existing publication workflow produces paper bundles; a reproducible software-source Release workflow/package still needs to be produced and reviewed. |
| T7 Required CI and distribution checks on final fixed main SHA | **UNKNOWN / NOT YET RUN** | Main `39346736…` has 7/7 successful workflows, and PR #80 has 18/18 successful PR checks on `89095e03…`. Neither is the final post-fix, post-merge main SHA. Final main CI, software Release assets, attestation, and anonymous restore are pending. |

## Release decision

**NO-GO for Kit `v1.0.0` today.** The exact pre-change main contains a demonstrated key-permission verification defect. A fix exists only in the unmerged local candidate, the combined PR changes are not integrated, and a software-source Release has not been built or verified. Existing paper Releases are evidence for implemented paper workflows; they do not substitute for the Kit software Release.

This status is about software release criteria T1–T7. It does not convert G0–G7 to PASS, and no G gate is relaxed. The final fixed main SHA and release-specific evidence must be added after integration and before publication.
