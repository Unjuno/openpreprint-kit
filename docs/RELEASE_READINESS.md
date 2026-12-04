# OpenPreprint Kit — Release Readiness

> **Readback: 2026-12-05 JST.** The immutable `v1.0.1` Release is bound to source commit `eeb1c3a42bc0b8493a67e21a2f46bedc4092aea1`; the closeout policy was merged by PR #105 (`6b30b6a9e3540a7aeca055348dd64a5aa875ec9e`). PR #106 refreshed documentation-only main-SHA references (`9e90e2a2b43c9995e26cd2b5251b7052a10505d0`). For the live current main SHA, see the top of [Issue #5](https://github.com/Unjuno/openpreprint-kit/issues/5). The Release was published on 2026-12-02 and remains immutable. The project is **READY WITH LIMITS** for its documented GitHub-based packaging, verification and preservation purpose. The previous G0–G7 ladder is retained below as historical assurance tracking and is no longer the project-closeout blocker under the revised [`V1_ACCEPTANCE.md`](V1_ACCEPTANCE.md).

## Current technical software release

- **Closeout policy commit:** PR #105 merge SHA `6b30b6a9e3540a7aeca055348dd64a5aa875ec9e`.
- **Released source:** `eeb1c3a42bc0b8493a67e21a2f46bedc4092aea1`.
- **Published Release:** [v1.0.1](https://github.com/Unjuno/openpreprint-kit/releases/tag/v1.0.1), Release ID `465876998`; published 2026-12-02 05:57:26 UTC; GitHub reports `immutable: true`.
- **Existing v1.0.0:** [Release ID 462307265](https://github.com/Unjuno/openpreprint-kit/releases/tag/v1.0.0) remains immutable at source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. Do not move, delete, overwrite, or reuse its tag.
- **Publication workflow:** [run 46820539187](https://github.com/Unjuno/openpreprint-kit/actions/runs/46820539187) completed successfully for the exact released SHA. The run completed build, fresh offline verification, publication, and anonymous readback; the Issue #5 evidence index records 3/3 release jobs successful.
- **Required main CI:** 9/9 required jobs succeeded on the release source, as recorded in [Issue #5](https://github.com/Unjuno/openpreprint-kit/issues/5).
- **OS/Python matrix:** Each of six native OS/Python jobs ran 486 tests with zero failures and zero errors:
  - Linux 3.10: 469 PASS / 17 SKIP; Linux 3.12: 476 PASS / 10 SKIP.
  - Windows 3.10: 468 PASS / 18 SKIP; Windows 3.12: 475 PASS / 11 SKIP.
  - macOS 3.10: 469 PASS / 17 SKIP; macOS 3.12: 476 PASS / 10 SKIP.
  - Skip reasons: 10 Windows-only ACL/Win32/junction cases run on native Windows; 11 POSIX-only cases run on Linux/macOS; 7 optional Hypothesis cases run with Python 3.12. These are environment-inapplicable or optional skips, not failed tests.
- **Release assets:** The Release has six distribution assets. GitHub attestation verification, unauthenticated downloads, and asset byte/hash comparison succeeded. The source archive SHA-256 is `0ff2d70e0f1c2bf30de4c6713de6e7a8c01e54aafb59c4755d4a1047c2c3a558`.
- **Timestamp and restore:** RFC 3161 verification was `VERIFIED` at `2026-12-02T05:56:24Z`; the pinned CA and signed current CRLs/full chain were checked. A fresh runner restored and reverified the bundle offline. TSA accuracy, authorship, and first public availability are not claimed.
- **Evidence boundary:** The recorded exact-source tests, attestation verification and offline restore support use for the documented purpose. They do not prove authorship, scientific correctness, independent review, complete security certification or long-term availability.

## Historical G0–G7 assurance status

The earlier Issue #5 gate record was:

`G0 PARTIAL / G1 BLOCKED / G2 BLOCKED / G3 PARTIAL / G4 BLOCKED / G5 BLOCKED / G6 PARTIAL / G7 BLOCKED`

This is retained as history for the earlier G0–G7 checklist. It is not a verdict that the existing software cannot be used. The earlier checklist's authorship/approval history is not established by the GitHub account attribution alone; see [`ACCEPTANCE_RELAXATION_2026-11-21.md`](ACCEPTANCE_RELAXATION_2026-11-21.md).

## Publication decision

There is **no pending v1.0.1 publication**: it is already public and immutable. The existing v1.0.0 tag identifies different source bytes and cannot be reused. No additional Release is created by this document refresh. Any future software Release must use an explicitly approved, unused SemVer and pass its exact-source checks; do not retag or modify either existing immutable Release.

## Historical candidate and pre-publication readbacks

The following section preserves the earlier candidate-only, local-test, and pre-publication records as historical evidence. Statements inside it about the latest state, NO-GO for publishing v1.0.1, or no public Release describe the earlier dates and are superseded by the current readback above.

<details>
<summary>Historical evidence through 2026-12-01 (preserved as recorded)</summary>

# OpenPreprint Kit — Release Readiness

> **Historical readback (2026-12-01, after PR #97):** main was recorded as `790bf5800a249ffa3ff7cb5df90a9b4e0b00093f`. All 9 required CI jobs were reported successful, including Linux/Windows/macOS Python 3.10/3.12 suites and Lean/CodeQL. Candidate run [46492271244](https://github.com/Unjuno/openpreprint-kit/actions/runs/46492271244) passed build and fresh-runner offline restoration with publication skipped. The referenced exact-main evidence directory for `790bf580` is absent from this checkout, so the exact totals and per-OS SKIP breakdown for that SHA are not independently available here. A separate evidence record exists for earlier SHA [`a311c342`](../evidence/acceptance/technical-release-candidate-v1.0.1-a311c342-2026-12-01/README.md); it must not be substituted for `790bf580`. Existing immutable v1.0.0 identifies older source `ed0d79c…` and remains untouched.

- **Readback:** 2026-12-01 JST, after PR #97
- **Kit main:** `790bf5800a249ffa3ff7cb5df90a9b4e0b00093f`
- **PR #97:** merged normally; no Kit PR was open before preparing this evidence update
- **Required CI:** 9/9 successful jobs on exact main; quality run required attempt 2 after a hosted macOS capacity cancellation on attempt 1
- **Candidate:** [run 46492271244](https://github.com/Unjuno/openpreprint-kit/actions/runs/46492271244), build and fresh offline verification succeeded; publish job skipped
- **Source ZIP:** 27,063,291 bytes; SHA-256 `d2cec13c3832852b6581268ee65c22de1274ba66f72c2a75ad9519a1671c0c4e`
- **Existing immutable Release:** v1.0.0, ID 462307265, source ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25; it is not the current source

**Readback:** 2026-11-30 JST
**Kit main:** `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`
**Local repair branch:** `codex/technical-audit-evidence-2026-11-30` at `df04ae23f01ffa5b622997bd43ade50daf8caa70` (not pushed; based on the main SHA above)
**Existing immutable Kit Release:** `v1.0.0`, ID `462307265`, source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`

## Historical decision (2026-11-30)

**NO-GO for a new technical Release.** The requested `v1.0.0` tag is already public and immutable at an older source SHA. It cannot be reused for the current main or the local repairs. Keep that Release unchanged. A different unoccupied SemVer requires explicit owner approval of that exact version.

No new Release was created, and no existing immutable Release was modified.

## Live repository readback

- Kit main is `d709a38…`; no Kit pull requests were open at the readback. The required checks on this older main had 9/9 success: Python 3.10/3.12 validation, audit, Lean, Windows Server 2025 and macOS 15 regression, and CodeQL Python.
- Kit Release inventory contains immutable `v1.0.0` only. Its source is `ed0d79c…`, not current main.
- Read-only `gh release verify v1.0.0` passed for the existing immutable Release ID `462307265`. On 2026-11-30, all six assets were fetched by direct public URLs with GitHub token variables cleared; all six SHA-256 values matched the published digests. Local bundle verification also passed with pinned CA/current CRL and RFC 3161 verification. Refreshed evidence: [`anonymous-readback-2026-11-30.json`](../evidence/acceptance/software-release-v1.0.0-2026-11-29/anonymous-readback-2026-11-30.json). This confirms the older issued Release only; it does not validate the post-release repair candidate.
- Candidate-only run [46296817234](https://github.com/Unjuno/openpreprint-kit/actions/runs/46296817234) built `v1.0.1` from `d709a38…`, verified RFC 3161 plus fresh-runner offline restore, and skipped the publish job (`publish=false`). The six-asset candidate was not a Release and is stale for the local repair branch. Actions artifacts expire 2026-12-13.
- First-paper repository main is `ecfc84d…`; immutable `v1` and `v2` remain. Open PR #6 (`e446b8c…`) reports seven checks successful but GitHub reports it not mergeable; PR #3 (`1af2f86…`) has six failed checks. Neither PR has a submitted review.
- Robustness-eval main is `56ca471…`; immutable `v1.0.0`, `v2.0.0`, and `v2.0.1` remain. PR #12 (`9f5e0ac…`), #11 (`aa564e4…`), and #1 (`8d52a10…`) are open; their latest observed check-runs were all successful (17, 18, and 18 runs respectively), with zero submitted reviews. These repository findings are not treated as Kit acceptance evidence.
- Issue #5 latest body readback (updated 2026-11-30 00:17 UTC) reports G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence remains UNPROVEN. Its P4 checklist remains the G0–G7 acceptance track and does not claim the technical Release completes those gates. No G0–G7 criterion or status was changed by this repair.
- Latest PR readback: first-paper PR #6 head `e446b8c…` has 7/7 successful checks but is CONFLICTING/DIRTY with no review; PR #3 head `1af2f86…` is BEHIND with 6/6 failed checks and no review. Robustness PR #12 head `9f5e0ac…` has 17/17 successful checks but REVIEW_REQUIRED; #11 head `aa564e4…` has 18/18 successful checks but REVIEW_REQUIRED; #1 head `8d52a10…` has 18/18 successful checks but is BEHIND and REVIEW_REQUIRED. No Kit PR is open.

## Local repair and test evidence

The local change set hardens Windows private observation signing ACL checks, uses safe bounded reads for manuscript staging and Git blob creation, rejects metadata changes between validation and staging, binds PDF parsing/hashing/bundling to the same byte snapshot, and makes source archive bytes independent of `core.autocrlf`. Product fixes are commits `885820d` and `2923c55`; Windows test portability is `260dc98`; deterministic archive fix is exact local commit `df04ae23f01ffa5b622997bd43ade50daf8caa70`. No GitHub PR head exists yet.

- Latest exact local Windows 11 build 26300 / CPython 3.12.10 / OpenSSL 3.5.6 full suite R219 at commit `df04ae23f01ffa5b622997bd43ade50daf8caa70`, with global `core.autocrlf=true`: 482 run, 462 PASS, 20 SKIP, 0 FAIL, 0 ERROR. The skips are 10 POSIX-only methods, 8 Windows symlink-privilege cases, and 2 opt-in symlink cases requiring `OPK_WINDOWS_SYMLINK_TESTS` plus privilege. Raw log SHA-256 `4b396ccfab46d67e29820029aef8117557468b37c8a89f207672a323802410af`; environment record is in the R219 evidence manifest. R220 software-release tests passed 14/14 including the `core.autocrlf` regression. R216 omitted OpenSSL from PATH; R214 used incompatible global bibtexparser. Both are preserved setup diagnostics and excluded.
- Local candidate-only `v1.0.1` package from `df04ae2…` passed finalize and verification, including RFC 3161, pinned CA, signed current CRL/full-chain revocation, SHA256SUMS and manifest. Copying all six assets to a clean local restore folder and verifying with proxies unset passed; the archive restored 524 source files, and release notes matched byte-for-byte. Source ZIP SHA-256 `2ce9b20499bf7480c843b7eca291bc812c27414696ea1cc105b68e93adfeb0b2`; manifest SHA-256 `fe67db48dec1caeb12e541dd5bb84044172c1c4775767e950d4aeafee0fdd0de`; TSA time `2026-11-30T03:03:52Z`. This is not a GitHub Release; no GitHub attestation or anonymous public readback exists, and `v1.0.1` is not approved for publication. Full hashes: [local candidate evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-local-df04ae2/).
- Focused PDF/publisher/hardening tests passed 28/28; first-paper publisher subset: 17 run, 16 passed, 1 Windows symlink-privilege skip. Prior full-run failures and corrected reruns are retained. Windows 11 is one local environment; no cross-OS claim follows.
- `compileall`, `git diff --check`, draft metadata validation, and `research_package.py --check` pass on the current worktree. Draft metadata validation reports six expected root-template placeholders and missing `paper/paper.pdf`; the approved manuscript is under `manuscripts/openpreprint-kit` and has its separate self-application workflow.
- The managed Codex Security diff scan did not complete because its service could not resolve this worktree as a non-bare Git repository with a resolvable HEAD. This is not reported as a clean security scan. Current main CodeQL success is pre-patch evidence only.

## Exact-source local verification added (2026-11-30, R204)

A clean Git clone of exact source `ea327f0e03f0482a12e2c88dc4199c8cb9ced143` was tested under Ubuntu 24.04.4 LTS on WSL2 (same physical PC; not independent host evidence). Python 3.12.3 full suite: 482 total, 470 PASS, 12 SKIP, 0 FAIL, 0 ERROR; the 12 skips are 2 optional external citation-validator tests and 10 Windows-only ACL/Win32/junction tests. Raw exact-clone log SHA-256 `7a4db4d12eb16c724a444641e8835ac1a207532a079345b764bf4d65c2b9d0e3`. A separate archive-derived diagnostic log had 2 CRLF-related failures and remains preserved, but is not the exact-clone run.

Python 3.10.19: 482 total, 463 PASS, 19 SKIP, 0 FAIL, 0 ERROR (2 optional citation validator + 7 optional Hypothesis property tests + 10 Windows-only tests). Its original exact-clone log was recovered from WSL temporary storage and retained with SHA-256 `d6015df958b2fc3196f083182f45b1b54fc5cae899bc57c674578037ff8227d0`. A separate temporary test copy had two CRLF-related launcher failures; the origin of that copy was not established. An exact Git clone passed. Candidate evidence and hashes are under [R204 evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-ea327f0/linux-wsl2-exact-ea327f0-r204/).

Lean 4.35.0 build and evaluation passed; vector regeneration had no diff; differential checks matched 33/33. These are local candidate results only. No macOS or hosted candidate-SHA CI was run.

The full WSL suites were rerun with the POSIX launcher integration guard on the `ea327f0` clone: Python 3.10.19, 482 total / 463 PASS / 19 SKIP / 0 FAIL / 0 ERROR (log SHA-256 `4cbc29a1eb2a9fc92bbeac7337a0b85808e8b13d1aa935436fed5ef4bc9a1ba0`); Python 3.12.3, 482 / 470 / 12 / 0 / 0 (log SHA-256 `c048c26f4090dc6bd2bf825a8ec1dffd39dea73d1251623d729aa1433745d72e`). Skip reasons are recorded in each raw log and the evidence README. WSL is the same physical host as Windows.
## Windows full-suite refresh (2026-11-30, R209–R220)

R219/R220 are the latest exact local runs and detailed above. Earlier R215/R217 logs are retained. R214 used global `bibtexparser 1.4.3` instead of locked 2.1.0 and produced failures/errors from the missing `parse_string` API; R216's 11 OpenSSL PATH setup errors are likewise diagnostic only. Both are excluded from acceptance. The passing R219 used the repository `.venv`, corrected process-local PATH, and `pip check` found no broken requirements.

## T-gate assessment

| Gate | State | Evidence boundary |
|---|---|---|
| T1 — required features | **PASS within tested scope** | All 9 mandatory exact-main CI jobs and candidate/offline-restore jobs passed; Windows SID/ACL regressions passed on Windows 3.10/3.12. See the post-PR #97 evidence record. |
| T2 — Python/OS matrix | **PASS** | Linux, Windows Server 2025 and macOS on Python 3.10/3.12. All 7 full-suite jobs ran 483 tests with 0 FAIL/ERROR; per-job SKIPs and reasons are in the evidence record. |
| T3 — no unresolved CRITICAL/HIGH defect | **UNKNOWN** | CodeQL ran successfully, but no full current-alert inventory or independent security audit was completed in this evidence pass. Passing CI/CodeQL is not a proof that no Critical/High defect exists. |
| T4 — integrity, RFC 3161, attestations, anonymous retrieval and restore | **PARTIAL** | Exact-main candidate hashes/manifest, pinned CA/current signed CRL chain, RFC 3161 and fresh-runner offline restore passed. There is no public Release, attestation, or anonymous asset readback for current source `790bf…`; existing immutable v1.0.0 evidence applies to older `ed0d79c…`. |
| T5 — Lean and differential vectors | **PASS** | Exact-main Lean build/kernel, no `sorry`/`admit`/axiom tactics, unchanged vector regeneration and differential checks passed on run `46487728751`. |
| T6 — release/version consistency | **BLOCKED for issuing current source as `v1.0.0`** | The requested tag is already immutable at older source `ed0d79c…`. The candidate-only `v1.0.1` value is not approval to publish a successor. |
| T7 — exact final main and distribution | **PASS for candidate-only distribution; NO-GO for public distribution** | Candidate run `46492271244` and fresh-runner restore bind to exact source `790bf…`; no public exact-source Release or anonymous readback exists. |

See [TECHNICAL_AUDIT_FINAL.md](TECHNICAL_AUDIT_FINAL.md), [TECHNICAL_ACCEPTANCE_FINAL.md](TECHNICAL_ACCEPTANCE_FINAL.md) and the [post-PR #97 technical audit](TECHNICAL_AUDIT_FOLLOWUP_2026-12-01-POST-PR97.md). G0–G7 remain unchanged and are not implied to PASS by a technical release.

## Account and operation boundary

GitHub writes for this update use the authorized `TAKAYASHIKIJUNYA` account, whose repository permission currently reads `write`. `Unjuno` and `TAKAYASHIKIJUNYA` are operated by the same owner; switching accounts is technical access only and receives no independent-review, audit, witness, or custody credit. This evidence update does not change settings or publish a Release.


</details>
