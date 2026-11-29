# OpenPreprint Kit — Technical Audit

**Readback:** 2026-11-29 JST. **Scope:** internal technical review of the OpenPreprint Kit software and the published `v1.0.0` distribution. This is not an independent human audit, scholarly review, or preservation certification.

**Published source:** `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. **Release:** immutable `v1.0.0`, Release ID `462307265`. The Release and its six immutable assets were verified and are not modified by this follow-up. The current working branch contains a post-release fix and evidence corrections; these changes are not included in the Release.

## Decision

**Technical completion: NO-GO.** The published source has a confirmed MEDIUM private-key cleanup race (H3). A fix with focused Windows and Linux regressions is present in the follow-up working tree, but it is not in the immutable `v1.0.0` source and has not passed full hosted CI. The full repository security review is incomplete. The immutable Release also has a stale attached release-notes asset and its publication workflow's first run ended in failure before later read-only verification succeeded.

## H / T / D / C / U findings

### H1 — Source, tag, and distribution identity

- **H:** The public tag must bind to the reviewed source, and the source archive and assets must match recorded digests.
- **T:** Read back the GitHub tag, immutable Release, attestation and each asset; download anonymously and compare digests; restore the archive offline.
- **D:** Tag `v1.0.0` resolves to `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. Release ID `462307265` is published and immutable. Source ZIP SHA-256: `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f`. All six anonymous asset downloads, six asset verification checks, the signed attestation, and a fresh-runner offline restore passed after attestation propagation. Machine-readable evidence is in [`software-release-v1.0.0-2026-11-29`](../evidence/acceptance/software-release-v1.0.0-2026-11-29/README.md).
- **C:** Source/tag/asset cryptographic identity and anonymous readback are evidenced for the published release.
- **U:** These checks do not prove authorship, first-publication time, or future availability. The attached `RELEASE_NOTES_v1.0.0.md` describes pre-publication state and is not factually current.

### H2 — RFC 3161, X.509 chain, and revocation

- **H:** A timestamp covers the final manifest, verifies under the selected CA policy, and checks certificate validity and signed CRL state.
- **T:** Validate pinned CA digest, signer chain, timestamp imprint and policy, CRL signature/validity, and restored bundle.
- **D:** Candidate run `46258270825` passed live TSA and fresh offline verification. Publish run `46258497091` repeated candidate validation and created the immutable Release. Timestamp token verified at `2026-11-29T11:43:22Z`, policy OID `1.2.3.4.1`; the evidence bundle retains the CA, signed CRL and token.
- **C:** The selected current trust policy and current CRL verification passed for this run.
- **U:** TSA accuracy is unspecified. Historical CA/CRL rollover, long-term validation, independent trust-policy selection, and proof of first public availability are not established.

### H3 — Private key creation, ACL, and cleanup (**confirmed defect**)

- **H:** Private keys are created only under a safe directory/DACL, unsafe access is rejected before key creation, and failure cleanup never deletes outputs owned by another invocation.
- **T:** Windows SID-based safe and broad-read ACL regressions; POSIX directory/mode checks; trace cleanup after exclusive-create collisions.
- **D:** The published source checks `key_path.exists()` and later uses POSIX `O_EXCL` or Windows `CREATE_NEW`, but `seal()` unconditionally unlinks `key_path` and `receipt_path` in the exception handler ([`private_seal.py`](../scripts/private_seal.py:359)). If a competing invocation creates the key between the check and exclusive create, this invocation receives the expected collision error and then deletes the competing key. This is a MEDIUM integrity/availability defect; it does not disclose the key. The fixed-main Windows SID/ACL tests passed, including stable-SID broad-read denial. A follow-up branch now tracks whether the current invocation actually created each path.
- **C:** The collision deletion follows directly from the published control flow. The new regression uses deterministic competing-file creation at the exclusive-create boundary. Current working tree full-suite Windows 11 / CPython 3.12.10: 466 tests, 446 passed, 20 skipped, 0 failures/errors; full-suite WSL2 Ubuntu 24.04.4 / CPython 3.10.19: 466 tests, 450 passed, 16 skipped, 0 failures/errors. The focused runs were Windows 15/11/4/0/0 and WSL2 15/9/6/0/0. Raw logs and hashes are indexed in the evidence README. These are local same-PC runs; hosted CI on the patched commit is still pending.
- **U:** Full hosted CI for the patch, complete security scan, other same-user filesystem races, and independent human review remain outstanding. The fix is not part of immutable `v1.0.0`.

### H4 — GitHub authentication, API, and publication boundaries

- **H:** Credentials remain scoped to intended API reads/writes; redirects and proxy-selected destinations cannot receive credentials; release writes happen only after candidate validation and explicit publish input.
- **T:** Review the API opener and redirect guards, workflow permissions, publish gate, read-only preflight token, and anonymous download path.
- **D:** The exact-main candidate and publication workflows passed validation phases. The published anonymous retrieval succeeded after attestation propagation. A new bounded post-publication read retry is drafted and covered by a contract test on the follow-up branch.
- **C:** The observed successful later readback shows the immutable Release and assets were available without authentication. The retry change is not yet hosted-verified.
- **U:** No full manual source review of all credential and redirect paths was completed in this audit pass. No secret value was read or recorded.

### H5 — Cross-platform tests and formal checks

- **H:** Applicable required tests pass on Windows, Linux and macOS for Python 3.10/3.12, and Lean/differential checks pass on the fixed source.
- **T:** Use exact-main raw CI logs and count test outcomes and skips separately; run the published ZIP on WSL2 Python 3.10; retain platform-only cases as skips on inapplicable systems.
- **D:** Quality run `46257654866`: Windows 3.10 464 total / 448 pass / 16 skip; Windows 3.12 464 / 455 / 9; macOS 3.10 464 / 449 / 15; macOS 3.12 464 / 456 / 8; Ubuntu 24.04 3.12 464 / 456 / 8. All had zero failures/errors. WSL2 Ubuntu 24.04.4 / CPython 3.10.19 on the exact published ZIP: 464 / 449 / 15 / 0 / 0. WSL2 is on the same PC as Windows and is not an independent environment. Lean passed on the fixed main SHA. All skip reasons and raw logs are indexed in the evidence README.
- **C:** T2 and the stated Lean proof scope pass for the published source. Skipped tests are not counted as passes; their applicable OS/interpreter combinations are covered in CI.
- **U:** The follow-up code change still needs the full Windows/macOS/Linux matrix and exact-PR/final-main hosted checks. Lean proves only the checked formal scope, not all Python code.

### H6 — Security posture and review completeness

- **H:** No known unresolved CRITICAL/HIGH defect remains, and actionable findings are validated and disclosed.
- **T:** CodeQL, dependency and secret alert readback; targeted source review; security scan and regression evidence.
- **D:** The fixed-main CodeQL check passed and the three GitHub alert APIs returned zero open alerts at readback. The Windows unsafe-DACL tests passed. One MEDIUM cleanup race was found. The Codex Security standard scan `b7fbc08d-a624-471f-8cdc-c94c0575780f` was launched, but its persisted state remained at threat-model setup with zero reviewed surfaces/findings; no completed scan report is available. The attempted scan draft was rejected because the handoff claim token was not accepted.
- **C:** Zero open platform alerts and successful CodeQL are useful signals, not proof of no vulnerabilities. This audit cannot state that a complete security review ruled out CRITICAL/HIGH defects.
- **U:** Full manual/static review of all archive extraction, revocation, API redirect, publication, dependency/action pin, error handling, and threat-model paths remains incomplete. An external security audit remains a separate assurance task.

### H7 — Release workflow and immutable publication

- **H:** The publish workflow completes successfully and the released files truthfully describe the published state.
- **T:** Verify the hosted run conclusion, exact tag/source SHA, immutable flag, attestation, asset digests, anonymous downloads, and release notes.
- **D:** Publish run `46258497091` ended FAILURE because `gh release verify` ran about one second after publication, before GitHub exposed the new attestation. No duplicate publication was attempted. Later read-only verification passed. The Release's mutable notes field contains a correction, but the immutable `RELEASE_NOTES_v1.0.0.md` asset SHA-256 `fc5ad7bcedfdbb852c76073e385902c07708f8f97a8edc632ab39d6d0bd1c40e` retains pre-publication wording. A bounded retry workflow change is on the follow-up branch only.
- **C:** The release artifact is cryptographically verified, but the original publication run is still a failed run and the note asset is factually stale. Neither can be turned into a successful immutable v1.0.0 history without changing the record.
- **U:** Full CI for the retry fix and a truthful, versioned replacement release remain unverified and unauthorized by this task.

## Severity and remediation

| ID | Severity | Finding | State |
|---|---|---|---|
| SEC-01 | MEDIUM | Concurrent exclusive-create failure can unlink another invocation's private key | Confirmed on published source; patch and focused Windows/Linux regressions in working tree; hosted full CI pending |

The patch sets per-output ownership only after exclusive creation succeeds. It adds POSIX `O_EXCL` and Windows `CREATE_NEW` collision regressions that preserve a competing key byte-for-byte and ensure no receipt is spuriously created. The release workflow follow-up adds bounded read-only retries for asynchronous attestation visibility. Neither change alters the immutable Release.

## FACT / FAIL / UNKNOWN / BLOCKED

- **FACT:** `v1.0.0` exists as immutable Release ID `462307265`; source/tag identity, attestation, all six asset checks, anonymous byte equality, live RFC 3161 evidence, fresh restore, fixed-main OS matrix and Lean job were observed passing. The current branch has a key cleanup fix with focused Windows and Linux regressions.
- **FAIL:** The published source can delete a competing invocation's key after exclusive-create collision. The publication workflow run concluded failure during immediate attestation propagation. The immutable notes asset contains stale pre-publication wording.
- **UNKNOWN:** Full repository security review is incomplete; the follow-up patch has not passed full hosted CI; TSA accuracy and long-term validation are unspecified; no independent human audit or independent custodian is evidenced here.
- **BLOCKED:** The immutable `v1.0.0` cannot be corrected in place. No follow-up version tag or release is authorized in this instruction. Technical T1–T7 acceptance therefore cannot be represented as fully complete for the existing v1.0.0.

G0–G7 remain separate under [`V1_ACCEPTANCE.md`](V1_ACCEPTANCE.md). This report does not mark any G gate PASS, does not count same-owner accounts as independent, and does not claim independent audit, scholarly review or durable custody.
