# OpenPreprint Kit — Technical Audit Final

**Readback:** 2026-11-30 JST
**Current Kit main:** `5f58457d4f2e058d740b5a1c05a535d08ab78441`
**Existing Kit software Release:** immutable `v1.0.0`, Release ID `462307265`, source/tag target `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`

This report supersedes the 2026-11-29 readback. Earlier detailed snapshots remain in Git history. No existing immutable Release was modified.

## Decision

**NO-GO to publish a current-source software Release.** The requested `v1.0.0` is already immutable and points to older source containing a confirmed MEDIUM private-key cleanup race. Current main fixes that race, but no versioned/timestamped software candidate exists for current main. T3 remains UNKNOWN because a complete security review has not finished. A local, unmerged patch now generalizes release-version selection and release notes; it has not yet passed GitHub CI or post-merge validation. Nothing was published in this work.

## Current state and evidence

- Kit `main` is `5f58457d4f2e058d740b5a1c05a535d08ab78441`; live readback shows no open Kit PRs. The required main checks are 9/9 success: Validate 3.10/3.12, audit, Lean, Windows regression 3.10/3.12, macOS regression 3.10/3.12, and CodeQL Python. Hosted matrix jobs ran 471 tests each, with zero failures/errors. Counts and skips are in [technical acceptance](TECHNICAL_ACCEPTANCE_FINAL.md).
- Local Windows 11 / CPython 3.12.10 full suite on the current source plus the unmerged release-version patch: 473 total, 453 passed, 20 skipped, zero failures/errors. It used a dedicated virtual environment from hash-locked requirements and OpenSSL 3.5.6 from the existing Git for Windows install. Raw output SHA-256 is `809d88f7b94118d5560d1158be6fc65a2c50d02f4f3424c6aeed46e7824c61bb`; the full skip inventory is in [the evidence record](../evidence/acceptance/technical-windows-local-2026-11-30/README.md). After a final workflow-step-order change, the targeted software-release suite passed 14/14 and `git diff --check` passed. The full local log predates that last ordering assertion. This is one physical machine and not an independent audit.
- The paper repo main is `ecfc84d56b7fd0714b7850fb797630999faa896f`. Self-application run [46286052049](https://github.com/Unjuno/openpreprint-kit-paper/actions/runs/46286052049) passed: PDF build, package checks, four negative controls. No Release was created. Live TSA and fresh-runner offline restore run [46286073465](https://github.com/Unjuno/openpreprint-kit-paper/actions/runs/46286073465) passed. The preservation ZIP SHA-256 is `cb5b5c023c8871899bb037507c647fad8f0c4fc54f94f63a91f6b5961ecf7221`; the fresh runner restored and reverified the archive. Artifacts expire after 14 days. The two successful PDF builds had the same size, page count, extracted text, and metadata, but different byte hashes; byte-for-byte PDF reproducibility is UNKNOWN.
- CodeQL and past GitHub alert readbacks are useful but incomplete evidence. The Codex Security Deep Scan could not start its worker because this host did not provide the required managed read-only filesystem profile. No completed scan report exists; do not interpret this as zero findings.
- Existing `v1.0.0` remains untouched. It is immutable, Release ID `462307265`, target `ed0d79c…`, and its source archive SHA-256 is `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f`. It passes asset/attestation checks for its own contents, but it is not current main. Its immutable notes asset has pre-publication wording.

## Local release-workflow patch, not yet integrated

The patch changes the manual software-release workflow to require a stable SemVer input; validates the value; renders a version placeholder in a new release-notes template; uses version-scoped artifact names and generic tag/asset handling; and retains `publish=false` as the default. The immutable `v1.0.0` tag or notes are not altered. Targeted tests passed 14/14. The Windows full suite passed before the final workflow ordering assertion. This patch has no GitHub PR, PR CI, merged SHA, or main CI evidence yet.

The selected version for any future public Release remains unresolved. `v1.0.1` is only a candidate example and is not authorized for publication. Candidate-only workflow execution may follow after the patch is on main and the owner confirms a version for that non-public candidate.

## T1–T7 technical judgment

| ID | Status | Basis |
|---|---|---|
| T1 | PASS on current main | Required hosted tests pass; Windows private-key ACL, SID/trustee and collision regressions run on Windows. Not applicable to the old immutable source defect. |
| T2 | PASS on current main | Required Windows/macOS/Linux and Python 3.10/3.12 checks pass; individual skips and corresponding platform coverage are reported. Local Windows run is supplemental only. |
| T3 | UNKNOWN | No completed whole-repository security review establishes absence of CRITICAL/HIGH defects. Old immutable `v1.0.0` has a confirmed MEDIUM defect. |
| T4 | PARTIAL | Paper self-application, TSA, preservation ZIP and fresh-runner offline restore pass. Current Kit main has not been turned into a timestamped, versioned, anonymously retrievable Release with attestation. |
| T5 | PASS on current main | Lean CI passes and 33/33 Python/Lean differential vectors match. This does not constitute a proof of the whole Python implementation. |
| T6 | FAIL for requested `v1.0.0`; pending for a new version | `v1.0.0` is occupied and immutable. A version-aware workflow patch passes local targeted tests but remains unmerged and untested in Actions. |
| T7 | PARTIAL / NO-GO | Main CI passes, but there is no final current-source distribution to verify. The local patch still needs PR and post-merge checks. |

## H / T / D / C / U

- **H:** A releasable candidate binds one fixed source SHA, approved version, complete checks, versioned assets, integrity checks, timestamp evidence, and reproducible public readback. Invalid inputs and unsafe key handling must fail closed.
- **T:** Exact-main hosted CI; 33 differential vectors; local Windows full-suite run; 14 targeted workflow tests; paper self-application; live RFC 3161 validation and fresh-runner offline restoration.
- **D:** Kit main CI and applicable test suites passed. Paper self-application and preservation verification passed. No current-source Kit Release exists; the requested version is occupied; whole-source security audit is incomplete.
- **C:** A green main matrix does not prove absence of critical defects; artifact attestation proves provenance/integrity, not code correctness; same-PC tests are not independent physical evidence; Actions retention does not establish long-term custody.
- **U:** Complete security review and T3; exact new version choice; final-source bundle SHA, RFC 3161 evidence and attestation; anonymous retrieval and post-merge candidate workflow; byte reproducibility of generated PDFs; long-term retention.

The formal G0–G7 record remains the last ledger entry, Issue #5 R202: G0–G5 PARTIAL, G6–G7 BLOCKED, independence UNPROVEN. This technical audit does not change those statuses.
