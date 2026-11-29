# OpenPreprint Kit — Technical Audit Final (current readback)

**Readback:** 2026-11-29 JST. **Current Kit main:** `4442d403fcc00a72c08534ca1b69451cd28cea71`. **Existing Kit Release:** immutable `v1.0.0`, Release ID `462307265`, source/tag target `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. This audit distinguishes the latest source candidate from the already published immutable Release. It does not amend or replace the Release.

## Decision

**The requested `v1.0.0` technical release is NO-GO as a current-source release.** The immutable tag already exists on older source that contains a confirmed MEDIUM private-key cleanup race and has a stale attached notes asset. The fix is on current main, whose CI passes, but the current main SHA has not been packaged, timestamped, and distributed as a new software Release. The publication workflow hard-codes `v1.0.0` and its preflight correctly rejects an occupied version. T3 also remains UNKNOWN because the complete security audit did not finish. A duplicate or mutated immutable tag is prohibited.

The repo did publish `v1.0.0` on 2026-11-29. This report does **not** claim that the publication satisfied the subsequently defined T1–T7 acceptance policy. In particular, the policy's pre-release gate was not satisfied for the exact published source.

## Fixed-source evidence

- Kit main is `4442d403fcc00a72c08534ca1b69451cd28cea71`, after merged PR #85 and PR #86. Kit has no OPEN PRs. PR #86 head `b9733bcaa51956a4dedef84c6ab020990f36bf18` aligned both CodeQL action references with the repository's selected-action allowlist; all checks passed before merge.
- Post-merge required CI is 9/9 success: audit; Validate Python 3.10/3.12; Windows regression Python 3.10/3.12; macOS regression Python 3.10/3.12; Lean; CodeQL Python. Main-push runs: Quality `46268957233`, Validate `46268957384`, Lean `46268957237`, CodeQL Python `46268957259`.
- Each matrix job ran 466 tests with 0 failures and 0 errors. Results: Windows 3.10 449 passed/17 skipped; Windows 3.12 456/10; macOS 3.10 450/16; macOS 3.12 457/9; Ubuntu 24.04 3.12 457/9. Skips are platform-specific POSIX/Windows cases, seven optional Hypothesis checks on Python 3.10, and two optional external citation-validator checks only in local WSL; the hosted Ubuntu audit installed and ran the citation validators.
- WSL2 Ubuntu 24.04.4 / Python 3.10.19 on this same physical PC ran the exact main source: 466 total, 448 passed, 18 skipped, 0 failures/errors. This is a second OS execution, not an independent physical environment. Raw log SHA-256: `58c90703e0623a28c2b7d3263e2e1a8da41ee4fcac5d959f103a7a85844a7ad7`.
- Lean and Python differential verification: 33/33 vectors match; the Lean job succeeded. This does not prove the full Python implementation formally correct.
- Current-main test source artifact ID `25945386`, SHA-256 `75631c7fe4a8a3da0581e6bbf1ef549945b13f830be314e276573c4c64a06def`. Offline ZIP CRC/path validation and restore passed: 495 members, 431 regular files restored, no traversal or symlink members. The artifact expires under Actions retention and is not a published distribution.
- Current Code Scanning, Dependabot and Secret Scanning API readbacks returned HTTP 200 and zero open alerts. These results are not a full security audit. CodeQL passed. Codex Security Deep Scan did not produce a completed scan report because its worker required a managed filesystem profile unavailable to this environment.

Raw CI/WSL logs and hashes are indexed in [`technical-main-4442d40-2026-11-29`](../evidence/acceptance/technical-main-4442d40-2026-11-29/README.md). The current main test source artifact and PR readback are preserved locally in that evidence tree.

## Immutable Releases and read-only revalidation

A read-only workflow was dispatched against exact Kit main `4442d403…`: [run 46272231071](https://github.com/Unjuno/openpreprint-kit/actions/runs/46272231071). All three jobs succeeded, including the fresh-runner offline restore. It checked the five published paper releases (paper v1/v2 and robustness-eval v1.0.0/v2.0.0/v2.0.1), not the Kit software Release:

- all 55 paper assets were downloaded anonymously and matched GitHub SHA-256 metadata;
- all five Releases were confirmed non-draft and immutable, with tag/source SHA pinned by the workflow;
- all five passed GitHub Release attestation verification, payload and citation validation, RFC 3161 validation under the pinned CA and a signed current CRL;
- preservation archives were restored on a separate fresh GitHub-hosted runner with proxy traffic blocked; all five restored bundles passed full verifier, citation and timestamp checks and byte comparison.

The same-machine local readback additionally verified 61 anonymous assets across all six Releases (Kit plus the five paper Releases): 61/61 digest matches. All six downloaded `SHA256SUMS` sets matched, all five paper research TAR archives safely restored to their catalog contents, and the Kit v1 source ZIP restored offline. Sequential `gh release verify` succeeded for all six Releases. Two attempts made concurrently initially failed during Sigstore verifier initialization; each passed when rerun sequentially. This is recorded as a concurrency/tooling transient, not as an attestation failure.

Evidence: [`anonymous-release-readback-2026-11-29`](../evidence/acceptance/anonymous-release-readback-2026-11-29/README.md), [`run 46272231071 artifacts and logs`](../evidence/acceptance/technical-main-4442d40-2026-11-29/verify-published-releases-run-46272231071/).

## Findings and severity

| ID | Severity | Finding | Evidence and disposition |
|---|---|---|---|
| SEC-01 | MEDIUM | The immutable Kit `v1.0.0` source can unlink another invocation's private key after an exclusive-create collision. | Confirmed from the release source control flow. The competing invocation owns the successfully created key; the failed invocation previously unlinked it in cleanup. PR #85 fixed ownership tracking and added deterministic collision regressions on current main. The immutable source remains affected. |
| REL-01 | HIGH operational | `v1.0.0` is occupied by an immutable Release on old source. | Read-only GitHub readback confirms the tag, Release ID `462307265`, `immutable=true`, target `ed0d79c…`. `software-release.yml` hard-codes v1.0.0 and preflight requires both Release and tag to be absent. The exact requested version cannot be republished safely. |
| REL-02 | MEDIUM documentation | The attached immutable `RELEASE_NOTES_v1.0.0.md` asset retains pre-publication wording. | Asset SHA-256 `fc5ad7bcedfdbb852c76073e385902c07708f8f97a8edc632ab39d6d0bd1c40e`. The repo-level correction note is separate and does not replace the asset. |
| SEC-02 | UNKNOWN | No completed whole-repository security review establishes that CRITICAL/HIGH findings are absent from current main. | CodeQL and alert readbacks passed/returned zero, and targeted manual review covered key, timestamp, source ZIP, API redirect, mirror and release-preflight paths. No completed deep scan or external audit exists. |
| REL-03 | LOW / tooling | Concurrent `gh release verify` calls failed to initialize Sigstore verifiers for two tags, while sequential calls passed all six. | The final sequential run is preserved. The concurrent initialization error's internal cause is not established. |

### Focused source review

Reviewed current-main code and test paths include `scripts/private_seal.py` (SID-based DACL inspection, protected ACL handling, exclusive-create ownership cleanup), `scripts/timestamp.py` (RFC 3161 imprint/nonce/policy checks, explicit trust roots, current CRL and signed-time certificate validity), `scripts/software_release.py` (bounded source ZIP validation, exact asset inventory, checksums, no API redirects, tag/source binding, anonymous asset checks), `scripts/preflight.py` (read-only settings/tag preflight), `scripts/research_package.py` (safe reads and catalog-bound archive creation), `scripts/preserve.py` (archive verification and restore), and `scripts/github_mirror.py` (immutable source/payload checks and redirects). Regression coverage includes SID-stable broad-read ACL rejection, inherited DACL rejection, safe ACL cases, competing-output races, traversal/duplicate/special ZIP paths, and Release payload mismatch rejection.

Architecture-wide circular-dependency analysis, every exception/rollback path, complete redirect and credential-flow review, all revocation rollover cases, and whole-source exploitability review were not completed. Therefore this manual pass is targeted and cannot support T3 PASS.

Additional current-main verification performed during this audit:

- The fixed 23-judgment negative suite was re-executed on exact main `4442d403…` on Windows 11 / CPython 3.12.10 / OpenSSL 3.5.6. Result: **23 PASS, 0 FAIL, 0 false accepts, 10 rejection-reason assertions**. The original suite's current-main raw result and runner copy are in [`G3-current-main-negative-2026-11-29-r2`](../evidence/acceptance/G3-current-main-negative-2026-11-29-r2/). The incomplete first run stopped at 11 judgments due to the shell's missing OpenSSL PATH and is explicitly excluded.
- The four signed owner-route observation records were rerun through `scripts/observation.py verify` with exact repository/tag expectations and the recorded public-key fingerprint. All four returned signature, original RFC 3161, and observation RFC 3161 `VERIFIED`. The process used the correctly pinned CA (`2151b611…`) and signed CRL (`13d85acc…`); the initial accidental pairing of a negative-test CA file was rejected before any record was accepted and is excluded. Full recheck logs and hashes are in [`G4 owner CLI recheck`](../evidence/acceptance/G4-owner-observation-2026-11-29/owner-cli-recheck-r2-2026-11-29/).
- These are owner-managed same-host technical reruns. They do not supply human acceptance, independent witnessing, separate custody, or long-term retention.

## H / T / D / C / U

- **H:** A release is acceptable only if the exact final source, all required tests and the distributed/timestamped assets agree; key files cannot be exposed or removed by a competing operation; invalid trust or archive input is rejected.
- **T:** Fixed-main CI matrix, 33 Lean/Python differential vectors, targeted Windows ACL and collision tests, exact-main artifact restore, immutable release verification, anonymous download and fresh-runner offline restoration.
- **D:** Current-main CI and specified matrix checks passed. The immutable Kit release passed its cryptographic asset/attestation/anonymous/restore checks but points to older vulnerable source. Current main has no final software Release. T3 is unknown, and the current versioned publication workflow cannot issue the occupied v1.0.0 tag.
- **C:** A passing test suite on main does not make the existing v1.0.0 source identical to main; attestation proves asset provenance/integrity, not absence of code defects; a valid signed TSA time does not prove authorship or first public availability.
- **U:** TSA accuracy is unspecified; no completed deep security scan or external audit; future GitHub/Actions artifact availability is not guaranteed; the next SemVer version needed to distribute the fix has not been selected/authorized.

## Required next technical decisions

1. Choose and authorize a new release version for the fixed current main; `v1.0.0` cannot be reused. The publication workflow needs to accept and validate that version before a candidate-only TSA and offline restore can be created for the patched source.
2. Complete the bounded technical security review or obtain the missing scan infrastructure, then reassess T3 without weakening criteria.
3. Generate truthful version-specific Release Notes, manifest, RFC 3161 evidence and attested assets for the exact fixed main, run final CI, and perform anonymous readback before publication.

G0–G7 remain independent and retain their last formal statuses; this report does not turn any unmet gate into PASS. The same-owner accounts are not counted as independent reviewers, auditors, observers or custodians. The previous versions of this report are preserved as `TECHNICAL_AUDIT_PRE-2026-11-29-POSTRELEASE.md` and in Git history.

## Related second-paper repository change

Robustness-eval PR #12 head `9f5e0ace19c8c2d70f8ad3baeb98a3357444448c` changes three files (85 insertions, 3 deletions): ownership-aware key/receipt cleanup plus deterministic POSIX/Windows collision tests and evidence. Its GitHub checks are 17/17 success; GitHub still reports `REVIEW_REQUIRED`, so it remains open and unmerged. The local Windows 11 / Python 3.12 full suite passed 435 of 452 tests, skipped 17 for enumerated platform/privilege reasons, and had 0 failures/errors; raw log SHA-256 `43bcdaad38919af39ac4ec6218acbed5d1decec2387357eda18ff7b83a601b0cf`. This is same-owner technical testing, not independent review; the open PR is not current Kit main.
