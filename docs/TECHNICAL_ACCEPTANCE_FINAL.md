# OpenPreprint Kit — Technical Acceptance Final (current readback)

**Readback date:** 2026-11-29 JST
**Fixed Kit main:** `4442d403fcc00a72c08534ca1b69451cd28cea71`
**Existing immutable software Release:** `v1.0.0`, Release ID `462307265`, source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`
**Policy:** [`TECHNICAL_RELEASE_POLICY_2026-11-29.md`](TECHNICAL_RELEASE_POLICY_2026-11-29.md). The G0–G7 criteria in [`V1_ACCEPTANCE.md`](V1_ACCEPTANCE.md) remain unchanged and separate.

## Decision

**NO-GO for a technically accepted Release matching current Kit main.** The existing immutable `v1.0.0` is published, but its source is not current main and contains a confirmed MEDIUM private-key cleanup race. Current main fixes that race and has successful required CI, but no final software bundle for current main has been timestamped and distributed. The workflow requires an unoccupied version while hard-coding `v1.0.0`, which is already immutable. T3 is UNKNOWN pending completion of security review. Do not reuse or alter the immutable tag or its assets.

## T1–T7 verdicts

| ID | Verdict | Current-main evidence and limitation |
|---|---|---|
| T1 Required features operate | **PASS for current source candidate** | PR #85 fix is on main. Required feature test suite ran 466 tests per matrix job, zero failures/errors; Windows SID ACL and exclusive-create collision regressions are included. This does not transfer the result to the old immutable Release source. |
| T2 Python / operating-system matrix | **PASS for current source candidate** | Required hosted matrix is 9/9 success for Python 3.10/3.12, Windows/macOS, and Ubuntu 3.12; all jobs report 466 tests. Skip counts are explicitly reasoned in the evidence README; supported OS/Python combinations run the applicable platform-only tests. Same-PC WSL2 Ubuntu 24.04.4 / Python 3.10.19 ran 466/448/18/0/0 but is not an independent physical environment. |
| T3 No unresolved CRITICAL/HIGH defect | **UNKNOWN** | No known current-main CRITICAL/HIGH finding was produced by the targeted review; however, the complete review is unfinished. CodeQL succeeded and GitHub alert endpoints returned zero open alerts, but the Deep Scan did not complete. This evidence cannot prove absence of serious findings. The old immutable v1.0.0 separately has a confirmed MEDIUM defect. |
| T4 Integrity, timestamp, attestation, anonymous retrieval and restore | **PARTIAL** | Six current public Releases passed sequential GitHub attestation verification; 61/61 anonymous asset digests matched. Five paper Releases passed the pinned-CA/current-CRL RFC 3161 and citation/payload checks plus separate fresh-runner offline restore. The existing Kit v1.0.0 also passed its timestamp/asset/restore verification, but it is based on old source. Current main has only a test-source Actions artifact, not a versioned/timestamped software Release. |
| T5 Lean and differential vectors | **PASS for current source candidate** | Lean passed and 33/33 existing Python/Lean differential vectors matched on exact main. This is limited to the stated formal/vector scope, not a proof of the production program. |
| T6 Locks, Actions, publication and version consistency | **FAIL for the requested v1.0.0** | CI/action pins and current lockfiles passed their checks. But `.github/workflows/software-release.yml` hard-codes `v1.0.0`; `preflight.py` rejects occupied tags/releases; GitHub confirms the version is already immutable on older source. The attached immutable notes asset is stale. The workflow cannot safely publish current main as the same version. |
| T7 Fixed final main CI and distribution verification | **PARTIAL / NO-GO** | Fixed-main required CI is 9/9 and the Actions test-source artifact restores correctly offline. The fixed main SHA is not the source SHA of the existing v1.0.0 Release, so final distribution verification for current main has not occurred. |

## Measured main matrix

Source commit `4442d403fcc00a72c08534ca1b69451cd28cea71`:

| Runner | Python | Total | Passed | Skipped | Failed | Errors |
|---|---:|---:|---:|---:|---:|---:|
| Windows Server 2025 | 3.10 | 466 | 449 | 17 | 0 | 0 |
| Windows Server 2025 | 3.12 | 466 | 456 | 10 | 0 | 0 |
| macOS 15 | 3.10 | 466 | 450 | 16 | 0 | 0 |
| macOS 15 | 3.12 | 466 | 457 | 9 | 0 | 0 |
| Ubuntu 24.04 hosted audit | 3.12 | 466 | 457 | 9 | 0 | 0 |
| Ubuntu 24.04.4 WSL2, same PC as Windows | 3.10.19 | 466 | 448 | 18 | 0 | 0 |

Python 3.10 skips seven Hypothesis property checks because that optional test dependency is not installed on that interpreter under the current lock arrangement; Python 3.12 runs them. Windows skips POSIX-only cases; macOS/Linux skip Windows-only ACL/DACL/junction/Win32 cases which are executed in the Windows matrix. Local WSL additionally lacked two external citation validators, which hosted Ubuntu installed and executed. `skip-lines.txt` contains the individual skip records. Skips are not counted as passes.

The exact-main required check contexts were audit, Validate 3.10, Validate 3.12, Windows 3.10, Windows 3.12, macOS 3.10, macOS 3.12, Lean, and CodeQL Python: **9/9 success**. Main run IDs and raw hashes are in [`technical-main-4442d40-2026-11-29`](../evidence/acceptance/technical-main-4442d40-2026-11-29/README.md).

## Distribution and linked repositories

- Kit `v1.0.0` is public and immutable, Release ID `462307265`; target source `ed0d79c…`. Its source ZIP SHA-256 is `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f`. The release contains six attested assets and was downloaded anonymously. The immutable notes asset has pre-publication wording. No asset or tag was changed.
- First-paper repository main: `213bb9541c9f0b50383a758e5d24ff6dbaa260cb`; immutable v1/v2. Its four open dependency PRs include #6 with a merge conflict and #7/#3/#1 with failed checks at this readback.
- Robustness-eval main: `56ca4713d98b270975b7e790d2701b1f8a74e294`; immutable v1.0.0/v2.0.0/v2.0.1. PR #12 head `9f5e0ace19c8c2d70f8ad3baeb98a3357444448c` fixes the private-seal collision race and has 17/17 successful checks, but is `REVIEW_REQUIRED`; PRs #11 and #1 also await required reviews. Same-owner review does not count as independent.
- Read-only run [46272231071](https://github.com/Unjuno/openpreprint-kit/actions/runs/46272231071) on fixed Kit main independently fetched, attested, checked and freshly restored five paper Releases. Artifacts/logs are saved locally; GitHub retention is 14 days.

## G0–G7 separation and current evidence

No G0–G7 condition is weakened by this technical report. The latest formal ledger entry is Issue #5 comment R202 (`7252446339`), which records **G0–G5 PARTIAL; G6–G7 BLOCKED**. The evidence below is a fresh technical readback, not a gate status change or an owner acceptance. Independence remains `UNPROVEN`.

| Gate | Formal status | Current evidence and remaining acceptance item |
|---|---|---|
| G0 | PARTIAL | Exact-main hosted matrix passed; CodeQL completed; GitHub Code Scanning, Dependabot and Secret Scanning each returned zero open alerts. No owner review of the full findings set or complete CRITICAL/HIGH assessment is recorded. |
| G1 | PARTIAL | Both public paper repositories identify `Unjuno/openpreprint-kit` as their template source. The first-paper branch protection requires the three CI contexts but zero approving reviews; robustness-eval requires seven CI contexts and one approval. Current complete settings/owner acceptance record remains outstanding. |
| G2 | PARTIAL | Five immutable paper Releases (two first-paper versions and three robustness-eval versions) were attestation-verified; the hosted anonymous readback matched 55/55 paper assets and the local readback matched 61/61 assets across those five plus the Kit Release. Owner confirmation of the version/asset comparison and v1 preservation is not recorded in Issue #5. |
| G3 | PARTIAL | Re-executed on exact Kit main `4442d403…` on Windows: 23/23 expected rejections, 0 false accepts, 10 reason assertions. Hosted read-only verification also checked all five paper Releases and a separate GitHub runner restored/reverified all five; the local Windows restore record covers the four formal target versions. Formal owner acceptance of the consolidated two-OS record is not recorded. |
| G4 | PARTIAL | All four owner-operated observation packages were freshly reverified on Windows with the expected repo/tag, exact public-key SHA-256, pinned CA, signed current CRL, source timestamp and observation timestamp: 4/4 PASS. They use an ephemeral automation-generated key; `independence=UNPROVEN` and owner confirmation is still pending. |
| G5 | PARTIAL | Four target preservation ZIPs were restored locally on Windows with proxies blocked, and five were restored on a separate fresh GitHub runner. The four-target candidate folder is not an immutable mirror Release; separately retained pins and owner acceptance of continuing custody are absent. |
| G6 | BLOCKED | No evidence of real human editorial review/consent/COI assessment plus both correction and withdrawal exercises was found. |
| G7 | BLOCKED | No complete fixed-source security/privacy assessment, severity disposition, and lifecycle/CA/CRL renewal and recovery exercise with an assigned owner was found. |

The new release verification is evidence for G2–G5, not a human approval, an independent witness, an immutable preservation mirror, or a retention guarantee. The G0–G7 acceptance criteria in [`V1_ACCEPTANCE.md`](V1_ACCEPTANCE.md) are unchanged. The machine-readable records and hashes are linked in [`technical-main-4442d40-2026-11-29`](../evidence/acceptance/technical-main-4442d40-2026-11-29/README.md) and [`anonymous-release-readback-2026-11-29`](../evidence/acceptance/anonymous-release-readback-2026-11-29/README.md).

## Required to reach a release

1. Select a new version because `v1.0.0` cannot be reused; update the version-aware release workflow and notes while preserving immutable history.
2. Re-run candidate creation, live RFC 3161, fresh-runner restore, and final versioned asset verification on the exact patched main SHA.
3. Complete a bounded full technical security review so T3 can be judged against evidence rather than absence of alerts.
4. Reassess T1–T7 on the exact new source and distribution before any version is published.

The earlier acceptance report is retained as [`TECHNICAL_ACCEPTANCE_PRE-2026-11-29-POSTRELEASE.md`](TECHNICAL_ACCEPTANCE_PRE-2026-11-29-POSTRELEASE.md) and in Git history.

The separate robustness-eval PR #12 (head `9f5e0ace19c8c2d70f8ad3baeb98a3357444448c`) has 17 successful checks and Windows local full-suite results of 452 total, 435 passed, 17 skipped, 0 failures/errors. It still requires repository review; no review was submitted here, and it is not part of the Kit source SHA.
