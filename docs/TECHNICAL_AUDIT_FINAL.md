# OpenPreprint Kit — Technical Audit

**State:** candidate audit; this is not release authorization or an independent audit.
**Readback date:** 2026-11-29 JST.
**Latest fixed main:** `2380fcc46d8b4108f1a0862b9bf394437cb626ca` (PR #80 merged).
**Current candidate code tree:** `a56f48e5f21e458c3ae6cb27b45f7feea03a5cd7`, based on that main and local merge commits for PR #81/#79/#75/#76. Evidence-only commits follow it. The candidate is not yet a PR or main.
**Kit Release inventory:** zero. Existing immutable Releases in the two paper repositories were read and left unchanged.

This report separates technical Release criteria T1–T7 from G0–G7. Current G0–G5 remain **PARTIAL**, G6–G7 **BLOCKED**, and P4 **NO-GO** according to the fixed-criteria ledger and Issue #5. A code/test result does not change a formal gate. This review is owner-directed engineering work and does not substitute for independent human audit or scholarly review.

## FACT

- The local candidate was tested on Microsoft Windows 11 Home build 26300, CPython 3.12.10, OpenSSL 3.5.6. Dependencies were installed from the build, runtime, and Hypothesis lock files with hash checking.
- Full suite result: **461 total = 444 passed + 17 skipped + 0 failed + 0 errors**. The complete log, summary, SHA-256, exact skip IDs, reasons, and applicable environments are in [`windows-full-suite-2026-11-29`](../evidence/acceptance/windows-full-suite-2026-11-29/). The raw-log SHA-256 is `a856dc8f742dc79e599129483d1dacc2c9c512287e61e791db3b803c91571452`.
- Skip breakdown: ten symlink privilege tests could not run on this interactive Windows host and must execute on the GitHub Windows runner; six POSIX launcher tests and one POSIX key-mode test must execute on Linux/macOS. None is counted as a pass.
- Focused release/ACL/tag regression set: **29 total, 28 passed, 1 POSIX-only skip, 0 failed/errors**. This focused run preceded the full suite; the full suite includes the same changes.
- The candidate updates Windows private-key verification to check SID-based DACLs before reading the key. Tests cover the safe case, unsafe broad-read SID, localized display names mapped to that SID, inherited ACE rejection, unknown trustee rejection, and verify-time ACL recheck. The local Windows ACL cases passed.
- The new software Release path is manual-only, defaults to candidate-only (`publish=false`), checks required exact-SHA contexts, confirms the repository is public and immutable Releases are enabled, builds from `git archive`, signs the manifest digest using RFC 3161, creates SHA256SUMS, verifies the bundle on a separate runner with proxies unset, and delays the write-permission job until explicit publish input. Public verification checks immutable metadata, exact tag commit, and anonymous byte equality.
- Authenticated GitHub API readback now uses an opener with environment proxies disabled and redirects refused. Anonymous asset download does not carry the GitHub token.
- Candidate integrates the paired CodeQL action update (#81), SemVer guard (#79), and dependency updates (#75/#76). Local test environment now uses PyYAML 6.0.4 and pypdf 7.1.1 from the updated locks.
- GitHub readback found zero open CodeQL, Dependabot, and secret-scanning alerts. This is alert status only; it is not a source audit.

## FAIL

- The preceding main had a confirmed high-priority key-handling defect: the verification path read a private record key without re-checking its filesystem ACL. The candidate adds that check and local regression evidence, but because the fix is not yet reviewed/validated on GitHub CI, the previous main still fails this security criterion. Do not record T3 as PASS yet.
- The Kit has no software `v1.0.0` Release, attestation, live software-bundle RFC 3161 proof, public anonymous readback, or public archive restore. T4 and T7 therefore remain incomplete.

## H / T / D / C / U record

### H1 — Exact source and distribution identity

- **H:** The software package can be bound to one full source SHA and detect changed, unsafe, or incomplete archive members.
- **T:** 29 focused tests and the full 461-test local Windows suite; archive traversal, duplicate/path shape, special files, CRC corruption, manifest mismatch, source-SHA binding, and timestamp/SHA256SUMS mutation cases.
- **D:** Focused result 28 pass / 1 POSIX skip; full result 444 pass / 17 skips / 0 failures/errors. The raw full-run log hash is listed above.
- **C:** The local implementation behavior passed on Windows. The report does not yet establish final PR CI or the behavior of an actual Kit public Release.
- **U:** Network TSA, GitHub Release attestation and anonymous restore have not run for the Kit software package.

### H2 — RFC 3161, X.509, CRL and publication order

- **H:** The bundle timestamp covers the final software manifest, and publication stops if its trust chain, current revocation state, or asset readback fails.
- **T:** Existing timestamp/CRL tests; software-release workflow contract tests; prior hosted first-paper/Release verification evidence; local bundle mutation tests.
- **D:** Existing paper workflow runs verified RFC 3161 proofs and current signed CRLs on their recorded SHAs. The candidate software workflow fetches the pinned FreeTSA CA, checks its fixed SHA-256, verifies the downloaded CRL signature, timestamps the software manifest, and blocks publication until fresh-runner verification succeeds.
- **C:** The candidate release flow is structurally gated and the existing timestamp implementation tests pass locally. Its live TSA path remains unexecuted.
- **U:** TSA accuracy and historical revocation evidence limits remain as documented by the existing timestamp policy; a software Release proof does not prove authorship or independent custody.

### H3 — Private-key ACL boundary

- **H:** A key with broad, inherited, or unknown access is rejected before it is read or created.
- **T:** Windows safe create/verify and broad-read/inherited/unknown SID denial cases; localized group-name display values; POSIX owner/mode case on applicable runners.
- **D:** All applicable local Windows ACL cases passed. One POSIX-only key-mode case skipped locally and must run on Linux/macOS. Ten Windows symlink privilege cases also require the hosted Windows runner.
- **C:** The known defect is fixed in the candidate and the tested Windows path is sound for the covered ACEs. T3 remains UNKNOWN until exact candidate CI and the source security review finish.
- **U:** Same-user/admin compromise and host kernel compromise are outside the filesystem ACL guarantee.

### H4 — API credentials and network boundary

- **H:** Authenticated release metadata reads cannot forward the owner token through proxy-selected or redirected destinations.
- **T:** Source review and regression test that constructs a proxy-disabled opener and rejects redirects; anonymous download host validation tests.
- **D:** Candidate uses `ProxyHandler({})`, a no-redirect handler, and does not attach the token to public asset downloads. The local test passed.
- **C:** The explicit token-redirection path is blocked in the current implementation under tested behavior.
- **U:** Hosted Actions execution and a final candidate CodeQL scan remain outstanding; this test is not a complete network security proof.

### H5 — Cross-platform behavior and formal checks

- **H:** Every required platform/interpreter pair executes the applicable tests and differential/formal checks on the candidate SHA.
- **T:** Local Windows full suite and prior exact-head CI records.
- **D:** Local Windows result is 461/444/17/0/0. The previous PR #80 head had 33/33 Python/Lean vectors and its supported Linux/macOS/Windows workflows passed; candidate CI is not yet available.
- **C:** Windows local evidence is PASS for that environment. T2, T5 and T7 are not PASS for the candidate.
- **U:** Windows symlink privilege and POSIX-only checks are unexercised locally; exact candidate Python 3.10/3.12 CI on Windows/Linux/macOS must close those gaps.

### H6 — GitHub security posture and residual review

- **H:** No unresolved CRITICAL/HIGH defect remains in the candidate.
- **T:** Alert readback, source review, dependency lock checks, candidate diff security review, full CI, and release-workflow execution.
- **D:** Alert endpoints each returned 0 open alerts. A key verification defect was found and locally corrected. The dedicated Codex Security diff scan, PR CI, and live software-release exercise are pending.
- **C:** **UNKNOWN.** Zero alerts cannot establish the H6 hypothesis; no severity-zero conclusion is recorded.
- **U:** No independent human security audit or external certification is claimed.

## UNKNOWN / BLOCKED / residual risk

- **UNKNOWN:** Exact candidate Windows/macOS/Linux CI (Python 3.10 and 3.12), exact candidate Lean, CodeQL, and release-workflow success.
- **UNKNOWN:** Live Kit software timestamp, final bundle hashes, GitHub release attestation, immutable flag, anonymous asset byte match, and fresh-runner restore.
- **BLOCKED:** The final release cannot be published before T1–T7 pass, a normal protected merge is available, and the exact main SHA checks are green. No rule bypass is planned.
- **Residual risk:** Independent human security review, academic review, independent custody, and long-term retention are separate G-gate/operational assurance tasks and remain incomplete. Technical release must state these limits.

## Decision

**NO-GO.** Keep `v1.0.0` unpublished until all T1–T7 criteria have exact-SHA evidence. Existing immutable paper Releases are preserved. The readiness and audit records must be refreshed after candidate CI, protected main merge, and live software-bundle verification; G0–G7 must retain their actual formal status.
