# OpenPreprint Kit — Technical Audit

**State:** candidate audit; this is not release authorization or an independent audit.
**Readback date:** 2026-11-29 JST.
**Latest fixed main:** `2380fcc46d8b4108f1a0862b9bf394437cb626ca` (PR #80 merged).
**Current candidate source commit:** `5b0e4a87836a9a249e1b6cb4be909785aed5d3a2`, based on that main and local merge commits for PR #81/#79/#75/#76, plus Windows ACL, archive-path, and paginated CI-readback fixes. The candidate is not yet a PR or main.
**Kit Release inventory:** zero. Existing immutable Releases in the two paper repositories were read and left unchanged.

This report separates technical Release criteria T1–T7 from G0–G7. Current G0–G5 remain **PARTIAL**, G6–G7 **BLOCKED**, and P4 **NO-GO** according to the fixed-criteria ledger and Issue #5. A code/test result does not change a formal gate. This review is owner-directed engineering work and does not substitute for independent human audit or scholarly review.

## FACT

- The local candidate was tested on Microsoft Windows 11 Home build 26300, CPython 3.12.10, OpenSSL 3.5.6. Dependencies were installed from the build, runtime, and Hypothesis lock files with hash checking.
- Full suite on the exact candidate source commit: **464 total = 445 passed + 19 skipped + 0 failed + 0 errors** (CPython 3.12.10, Windows 11 Home build 26300, exit 0, 753.613 seconds). The complete log, SHA-256, skip IDs, reasons, and applicable environments are in [`windows-full-suite-2026-11-29-r2`](../evidence/acceptance/windows-full-suite-2026-11-29-r2/). Raw-log SHA-256: `ef63e38fcd11716de6e3d5d5a7914f019f6edc8d97eb91338902602bb80c6c54`.
- Skip breakdown: ten symlink privilege tests, six POSIX launcher tests, and three POSIX key/directory-permission tests. They are not counted as passes; see the evidence README for exact test names and required runner environments.
- A noncanonical global-Python run (296 tests, 4 failures, 13 errors, 16 skips) is also preserved in [`windows-environment-diagnostic-2026-11-29`](../evidence/acceptance/windows-environment-diagnostic-2026-11-29/). It used bibtexparser 1.4.3 instead of locked 2.1.0 and had no OpenSSL CLI in PATH. The failure cause was reproduced; the complete suite passed after recovery using the locked venv and OpenSSL 3.5.6.
- Focused release/ACL regression: **12/12 passed**, including Windows case/NFKC path collisions, file/directory collisions, and paginated check-run guard assertions. The full 464-test suite also passed after these changes.
- The candidate updates Windows private-key verification to check SID-based DACLs before reading the key. Tests cover the safe case, unsafe broad-read SID, localized display names mapped to that SID, inherited ACE rejection, unknown trustee rejection, and verify-time ACL recheck. The local Windows ACL cases passed. POSIX private-seal tests were also run on Ubuntu 24.04.4 / Python 3.12.3 in WSL on the same physical PC: 13 tests, 8 passed, 5 Windows-only skips, no failures/errors. Raw log and hash are in [`wsl-posix-private-key-2026-11-29`](../evidence/acceptance/wsl-posix-private-key-2026-11-29/).
- The new software Release path is manual-only, defaults to candidate-only (`publish=false`), retrieves every required check-run API page and verifies the reported total before accepting exact-SHA contexts, confirms the repository is public and immutable Releases are enabled, builds from `git archive`, signs the manifest digest using RFC 3161, creates SHA256SUMS, verifies the bundle on a separate runner with proxies unset, and delays the write-permission job until explicit publish input. Public verification checks immutable metadata, exact tag commit, and anonymous byte equality.
- Source archive validation now rejects Windows case-fold/NFKC path collisions and file-vs-directory collisions in addition to traversal, ADS, DOS-reserved names, special files, and CRC faults.
- Authenticated GitHub API readback now uses an opener with environment proxies disabled and redirects refused. Anonymous asset download does not carry the GitHub token.
- Candidate integrates the paired CodeQL action update (#81), SemVer guard (#79), and dependency updates (#75/#76). Local test environment now uses PyYAML 6.0.4 and pypdf 7.1.1 from the updated locks.
- GitHub readback found zero open CodeQL, Dependabot, and secret-scanning alerts. This is alert status only; it is not a source audit.

## FAIL

- The preceding main had a confirmed high-priority key-handling defect and a Windows archive-normalization gap. The candidate has SID-based file/parent DACL verification and portable archive-name collision checks; local exact-candidate regression and full-suite tests pass. Exact candidate hosted CI, a completed security-diff scan, and protected-main verification remain required before T3 can pass.
- The Kit has no software `v1.0.0` Release, attestation, live software-bundle RFC 3161 proof, public anonymous readback, or public archive restore. T4 and T7 therefore remain incomplete.

## H / T / D / C / U record

### H1 — Exact source and distribution identity

- **H:** The software package can be bound to one full source SHA and detect changed, unsafe, or incomplete archive members.
- **T:** 12 focused release/ACL tests and the full 464-test local Windows suite; archive traversal, casefold/NFKC path collisions, file/directory collisions, special files, CRC corruption, manifest mismatch, source-SHA binding, and timestamp/SHA256SUMS mutation cases.
- **D:** Focused result 12/12 pass; full result 445 pass / 19 skips / 0 failures/errors. The raw full-run log hash is listed above.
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
- **D:** All applicable local Windows ACL cases passed. Linux POSIX key/directory cases passed in WSL; five Windows-only cases skipped in WSL and were exercised on Windows. WSL shares the physical PC and is not independent custody. Ten Windows symlink privilege cases still require hosted Windows runner evidence.
- **C:** The known defect is fixed in the candidate and the tested Windows/POSIX paths are sound for the covered permissions. T3 remains UNKNOWN until exact candidate hosted CI and the source security review finish.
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
- **D:** Local Windows result on candidate source commit `5b0e4a8` is 464/445/19/0/0. POSIX private-seal subset on WSL source commit `1387510` is 13/8/5/0/0. The previous PR #80 head had 33/33 Python/Lean vectors and its supported Linux/macOS/Windows workflows passed; exact current-candidate hosted CI is not yet available.
- **C:** Windows local evidence is PASS for that environment. T2, T5 and T7 are not PASS for the candidate.
- **U:** Windows symlink privilege and POSIX-only checks are unexercised locally; exact candidate Python 3.10/3.12 CI on Windows/Linux/macOS must close those gaps.

### H6 — GitHub security posture and residual review

- **H:** No unresolved CRITICAL/HIGH defect remains in the candidate.
- **T:** Alert readback, source review, dependency lock checks, candidate diff security review, full CI, and release-workflow execution.
- **D:** Alert endpoints each returned 0 open alerts. A key verification defect was found and locally corrected. The dedicated Codex Security diff scan, PR CI, and live software-release exercise are pending.
- **C:** **UNKNOWN.** Zero alerts cannot establish the H6 hypothesis; no severity-zero conclusion is recorded.
- **U:** No independent human security audit or external certification is claimed.

## UNKNOWN / BLOCKED / residual risk

- **UNKNOWN:** Exact candidate Windows/macOS/Linux CI (Python 3.10 and 3.12), exact candidate Lean, CodeQL, and release-workflow success. A dedicated Codex Security diff-scan start was blocked by its worktree/HEAD resolver; no scan is claimed. The available separate AI review is not independent human audit.
- **UNKNOWN:** Live Kit software timestamp, final bundle hashes, GitHub release attestation, immutable flag, anonymous asset byte match, and fresh-runner restore.
- **BLOCKED:** The final release cannot be published before T1–T7 pass, a normal protected merge is available, and the exact main SHA checks are green. No rule bypass is planned.
- **Residual risk:** Independent human security review, academic review, independent custody, and long-term retention are separate G-gate/operational assurance tasks and remain incomplete. Technical release must state these limits.

## Decision

**NO-GO.** Keep `v1.0.0` unpublished until all T1–T7 criteria have exact-SHA evidence. Existing immutable paper Releases are preserved. The readiness and audit records must be refreshed after candidate CI, protected main merge, and live software-bundle verification; G0–G7 must retain their actual formal status.
