# OpenPreprint Kit — current technical audit readback (2026-12-01)

This dated addendum supersedes live-state statements in earlier technical audit, acceptance, and readiness reports. Earlier records remain in place as history. It does not change G0–G7 criteria or statuses.

## FACT — exact source, checks, and candidate

- Kit `main` is `d01aee6f0184b5d760cad56d6d5ceb2d2a00e05d`. PR #92 (hard-link alias rejection and regression) and docs-only PR #93 are merged. The merged main has no open Kit PRs.
- The mandatory main checks at this SHA are successful: Python validation 3.10/3.12 (run [46437383833](https://github.com/Unjuno/openpreprint-kit/actions/runs/46437383833)); CodeQL (run [46437384636](https://github.com/Unjuno/openpreprint-kit/actions/runs/46437384636)); Lean (run [46437384758](https://github.com/Unjuno/openpreprint-kit/actions/runs/46437384758)); and audit plus Windows/macOS regression at both Python versions (run [46437384582](https://github.com/Unjuno/openpreprint-kit/actions/runs/46437384582)). That is 9/9 required check jobs successful.
- Exact-main actual-paper self-application [46446831865](https://github.com/Unjuno/openpreprint-kit/actions/runs/46446831865) also succeeded after rebuilding the approved first paper from source and running the Kit against it. It retained a scoped candidate/test artifact only; no Release was published.
- Exact-main software candidate workflow [46442043129](https://github.com/Unjuno/openpreprint-kit/actions/runs/46442043129) passed `build-candidate` and `fresh-offline-verify`; the `publish` job was skipped by design (`publish=false`). The candidate was built from exact main `d01aee6…`, not from the older `v1.0.0` source.
- The candidate test step ran 483 tests: 473 passed, 10 skipped, 0 failed, 0 errors. Test log SHA-256: `f9401c2e004e8411894fb3b2928f2175cec3f101a8395a52fc915f3bc55cbacb`.
- Candidate source asset `openpreprint-kit-v1.0.1-source.zip`: 26,608,175 bytes; SHA-256 `d2a5d2ae3bf38f642c440fc45734ee12fee4699e1215c6673a093353f4579c70`. Manifest SHA-256 `cab63f1a18284da6fa55aa9496e42369953892eae52887634057b657eed8f670`; `SHA256SUMS` SHA-256 `9fe7eb12e4066fe589330ddbbe5d7ae7810d3ebd9be80e68d9852316bd7817e6`.
- Other candidate asset SHA-256 values: `RELEASE_NOTES_v1.0.1.md` `9828592ed2d5be99d7164bacbd97a79c7e929ba95de7912326eef797dc433013`; `timestamp.tsq` `87fce655208afb45be38b559c8f52085ec766fca22c8861ad3e4914bd03d1c45`; `timestamp.tsr` `1dbfd79b02b9ec6bfe496fb5eb59cab60a016c52e3ed4bd352afc8e3a7d8c018`.
- Candidate RFC 3161 verification is `VERIFIED`, timestamp `2026-11-30T14:45:45Z`, pinned CA SHA-256 `2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438`; current signed CRLs and full-chain revocation were checked. A fresh runner restored and verified the candidate with network proxies disabled (`offline_source_restore=PASS`) at `2026-11-30T14:46:17Z`. The machine-readable candidate and offline verification JSON hashes are respectively `3dafb48df34083fc481dbc1720a63d1c197a6e4e2fe251d170ff3dfb9de4fc73` and `90558121651066006400756f89487dc4015bdb814b6eb45bf915131bd7176731`.
- On 2026-12-01, the existing public `v1.0.0` assets were downloaded through unauthenticated HTTPS and all six bytes matched GitHub's published SHA-256 digests. `gh release verify v1.0.0` also verified the release attestation. This evidence applies only to Release ID `462307265`, immutable tag `v1.0.0`, source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. Its original attached release-notes asset still contains pre-publication wording; the GitHub Release notes field carries a correction, while the immutable assets remain unchanged.

| Existing public v1.0.0 asset | SHA-256 from anonymous download |
|---|---|
| `openpreprint-kit-v1.0.0-source.zip` | `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f` |
| `RELEASE_NOTES_v1.0.0.md` | `fc5ad7bcedfdbb852c76073e385902c07708f8f97a8edc632ab39d6d0bd1c40e` |
| `SHA256SUMS` | `ce9f4e4ce968da4ea7a3556d3f60d73b4d7263bf9b68ac004ee736709921f3a6` |
| `software-manifest.json` | `bd7d28627644c2650acdc08bd00af0fbcef4f7f8e160f609c4ab7a62e49cca8b` |
| `timestamp.tsq` | `fe1b5791f6c62b78cc6b3fd0325413462fd0eb964664036552dc45714f13128b` |
| `timestamp.tsr` | `334fd5bb39e72c4c626718a5c73d096fc6f20dbb4d8794356c19f1b0c39e19f9` |
- Current alert readback: zero open Code Scanning alerts and zero open Dependabot alerts. CodeQL completed successfully on the exact main SHA. This is automated coverage, not an independent security audit.

## T2 — test and skip accounting

All rows have 483 tests and 0 failures / 0 errors. Skips are classified as not applicable to that OS or as optional test-only Hypothesis coverage:

| Workflow job | PASS | SKIP | Exact skip reason |
|---|---:|---:|---|
| Ubuntu validation, Python 3.10 | 466 | 17 | 7 Hypothesis property tests (`hypothesis` is not installed in this optional 3.10 job) + 10 Windows-only ACL/Win32/junction tests |
| Ubuntu validation, Python 3.12 | 473 | 10 | 10 Windows-only ACL/Win32/junction tests |
| Ubuntu audit, Python 3.12 | 473 | 10 | 10 Windows-only ACL/Win32/junction tests |
| Windows regression, Python 3.10 | 466 | 17 | 7 Hypothesis property tests + 10 POSIX-only permission, exclusive-create, or shell-launcher tests |
| Windows regression, Python 3.12 | 473 | 10 | 10 POSIX-only permission, exclusive-create, or shell-launcher tests |
| macOS regression, Python 3.10 | 466 | 17 | 7 Hypothesis property tests + 10 Windows-only ACL/Win32/junction tests |
| macOS regression, Python 3.12 | 473 | 10 | 10 Windows-only ACL/Win32/junction tests |
| Software candidate, Ubuntu Python 3.12 | 473 | 10 | 10 Windows-only ACL/Win32/junction tests |

The 7 Hypothesis tests run in the Python 3.12 jobs. Windows DACL, localized-trustee SID, unknown-SID, exclusive-create, Win32 handle, and junction regressions run in the Windows matrix; the POSIX permission and launcher cases run on Linux/macOS. The no-failure status does not mean each OS ran platform-exclusive tests owned by another OS.

## FAIL / UNKNOWN / BLOCKED — version and publication boundary

- The requested `v1.0.0` tag is already immutable and points to `ed0d79c…`, not the current repaired main `d01aee6…`. It cannot be recreated, retagged, or modified. This is **FAIL for publishing the repaired source as v1.0.0**.
- `v1.0.1` is only a candidate label in the successful workflow. No v1.0.1 tag or Release exists, and publication was intentionally skipped. The previous authorization named v1.0.0; changing to another public SemVer needs the owner's explicit approval for that exact version.
- No GitHub attestation, immutable public Release, or anonymous byte readback exists yet for the repaired `d01aee6…` source. The old v1.0.0 public proof cannot be transferred to newer bytes.
- The candidate workflow artifacts expire `2026-12-14T14:45:45Z` / `2026-12-14T14:46:18Z`. They prove this run and exact candidate while available; they are not independent custody or long-term retention.
- The current `v1.0.1` candidate asset hashes are tied to `d01aee6…`. A docs PR merged after the candidate run changes main and therefore requires a new exact-main CI and candidate run before publication.

## T1–T7 assessment

| Gate | Result | Evidence boundary |
|---|---|---|
| T1 — required technical features | **PASS within tested scope** | PR #92 hard-link alias fix and regression are in main; exact-main software suite and required CI pass. Not a proof of all possible behaviors. |
| T2 — required Python/OS matrix | **PASS** | Exact-main Linux, Windows, and macOS checks passed for Python 3.10/3.12. Skip reasons and executing OS are listed above. |
| T3 — no known unresolved CRITICAL/HIGH defect | **PASS for known automated/reviewed findings** | The reproduced hard-link flaw is fixed; no open Code Scanning or Dependabot alerts. The managed external security scan did not complete and no independent human audit is claimed. |
| T4 — hashes, manifest, RFC 3161, attestation, anonymous retrieval, restore | **PARTIAL** | The exact-main candidate's six-asset bundle, pinned TSA validation, current CRL/full chain and fresh offline restore pass. Those bytes have no Release attestation or anonymous public readback. Existing v1.0.0 evidence is for older source. |
| T5 — Lean and differential vectors | **PASS within checked scope** | Exact-main Lean check passed. This does not claim full implementation-level formal verification. |
| T6 — dependency, workflow, asset and version consistency | **FAIL for requested v1.0.0 update** | The immutable tag is occupied by older source; the candidate's v1.0.1 version is not owner-approved for publication. |
| T7 — fixed main SHA and distribution candidate | **PASS for candidate build/restore** | Exact main SHA `d01aee6…` was packaged and independently restored by a fresh GitHub runner. Publication/readback remain part of T4 and require an approved free version. |

**Decision: NO-GO for issuing the repaired source as `v1.0.0`.** The old immutable v1.0.0 remains published and verified for its own source. Technical candidate evidence for d01aee6… is complete through candidate build and fresh offline restore; public successor issuance is blocked by the occupied tag and requires exact-version owner approval.

## Other repository readback (not Kit acceptance evidence)

- `openpreprint-kit-paper` main: `ecfc84d56b7fd0714b7850fb797630999faa896f`. PR #6 (`e446b8c…`) has 7/7 checks passing, zero reviews, and is conflicting/dirty. PR #3 (`1af2f86…`) is behind, has six failing checks, and zero reviews.
- `openpreprint-kit-robustness-eval` main: `56ca4713d98b270975b7e790d2701b1f8a74e294`. PR #12 (`9f5e0ac…`) has 17/17 checks passing, PR #11 (`aa564e4…`) has 18/18 passing, and PR #1 (`8d52a10…`) has 18/18 passing but is behind. All three have zero submitted reviews and GitHub reports a review is required. No PR in either paper repository was merged by this readback.

## G0–G7 and H/T/D/C/U

The formal Issue #5 gate statuses remain G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence remains UNPROVEN. A technical candidate or Release does not turn these into PASS. The two GitHub accounts are operated by the same owner and receive no independent-review, audit, observation, or custody credit.

- **H (hypothesis):** the exact-main distribution can be built and verified from its declared source without network access during restoration.
- **T (test):** exact main SHA; CI runs 46437383833 / 46437384582 / 46437384636 / 46437384758; software candidate run 46442043129; 483 tests; RFC 3161 pinned CA/current CRL; fresh-runner proxy-disabled restore; public v1.0.0 asset digest readback.
- **D (data):** candidate archive SHA `d2a5d2ae…`; manifest SHA `cab63f1a…`; timestamp VERIFIED; fresh offline restore PASS; candidate publication skipped; public v1.0.0 remains bound to `ed0d79c…`.
- **C (counterexample):** publishing these repaired bytes under v1.0.0 would misidentify the source behind an immutable tag; reporting the old release's attestation as evidence for d01aee6… would be false.
- **U (uncertainty):** independent human audit and custody, long-term retention, TSA accuracy, authorship and earliest public availability are not established. The managed scan did not complete; workflow artifacts expire after 14 days.

## BLOCKED next action

Before a repaired-source public Release can be issued, the owner must select and explicitly approve the exact unused version (for example `v1.0.1`). Then rerun all required checks and the candidate workflow on the final main SHA, publish only that approved version, anonymously retrieve every asset, verify its attestation and hashes, restore offline, and append immutable-release evidence. Do not alter or reuse existing v1.0.0.
