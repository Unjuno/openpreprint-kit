# OpenPreprint Kit — exact-main technical audit update (2026-12-01)

This report records the post-PR #94 technical readback on exact Kit `main` SHA `0fc94223ef576971150833c34e0f7bf35a0230ac`. It supersedes older live-state summaries for the Kit repository while retaining them as historical records. It does not modify G0–G7 criteria or statuses.

## FACT — merge, CI, self-application, candidate

- PR #94 was merged. Kit `main` is `0fc94223ef576971150833c34e0f7bf35a0230ac`; open Kit PRs at readback: 0.
- Exact-main required workflows all succeeded: validation [46457470318](https://github.com/Unjuno/openpreprint-kit/actions/runs/46457470318), quality and reproducible source [46457470428](https://github.com/Unjuno/openpreprint-kit/actions/runs/46457470428), CodeQL [46457469534](https://github.com/Unjuno/openpreprint-kit/actions/runs/46457469534), Lean [46457470344](https://github.com/Unjuno/openpreprint-kit/actions/runs/46457470344). The Quality workflow's audit plus Windows 3.10/3.12 and macOS 3.10/3.12 jobs passed: 9/9 required check jobs across four workflows.
- CodeQL workflow succeeded; open Code Scanning alerts: 0. Open Dependabot alerts: 0. This is automated evidence, not a human external audit.
- The Lean workflow regenerated vectors without repository changes and reported `33/33 vectors agree across Python and Lean`.
- Actual first-paper self-application [46459254115](https://github.com/Unjuno/openpreprint-kit/actions/runs/46459254115) passed and did not publish. Its artifact explicitly limits itself to local self-application, reports no independent review/witness, no timestamp, and no Release.
- Exact-main candidate workflow [46459262827](https://github.com/Unjuno/openpreprint-kit/actions/runs/46459262827) passed candidate build and fresh-runner offline verification. Its `publish` job was skipped intentionally (`publish=false`).

## T2 — full required test and skip accounting

All shown runs executed 483 tests, with 0 failures and 0 errors. PASS is calculated as total minus skips; skips are not counted as passes.

| Exact-main job | PASS | SKIP | Skip reason |
|---|---:|---:|---|
| Validate Python 3.10 | 466 | 17 | 7 optional Hypothesis property tests absent from the 3.10 job; 10 Windows-only ACL/Win32/junction tests |
| Validate Python 3.12 | 473 | 10 | 10 Windows-only ACL/Win32/junction tests |
| Quality audit Python 3.12 | 473 | 10 | 10 Windows-only ACL/Win32/junction tests |
| Windows regression Python 3.10 | 466 | 17 | 7 optional Hypothesis property tests; 10 POSIX-only permission/exclusive-create/shell-launcher tests |
| Windows regression Python 3.12 | 473 | 10 | 10 POSIX-only permission/exclusive-create/shell-launcher tests |
| macOS regression Python 3.10 | 466 | 17 | 7 optional Hypothesis property tests; 10 Windows-only ACL/Win32/junction tests |
| macOS regression Python 3.12 | 473 | 10 | 10 Windows-only ACL/Win32/junction tests |
| Candidate Ubuntu Python 3.12 | 473 | 10 | 10 Windows-only ACL/Win32/junction tests |

Hypothesis property cases execute on Python 3.12 jobs. Windows-specific DACL, localized trustee display-name/SID, unknown SID, exclusive-create, Win32 handle and junction tests execute on Windows jobs. POSIX-specific permission/launcher tests execute on Linux/macOS jobs. Every skip is platform- or optional-dependency-specific; no failing mandatory case was skipped.

## T1–T7 decision on this SHA

| Gate | Result | Evidence boundary |
|---|---|---|
| T1 — specified technical features | **PASS within exercised scope** | Exact-main suite, required CI, self-application and release/offline candidate workflow succeeded. This is not proof of every possible input or behavior. |
| T2 — applicable Python/OS test matrix | **PASS** | The exact-main required Windows/Linux/macOS and Python 3.10/3.12 matrix passed; all skips and their execution environment are above. |
| T3 — no known unresolved CRITICAL/HIGH defects | **PASS within current automated and recorded-finding scope** | CodeQL succeeded; current Code Scanning and Dependabot open-alert counts are 0; recent fixes are covered by regression tests. No external human security audit is claimed, and a scanner cannot prove absence of all defects. |
| T4 — hashes, manifest, RFC 3161, X.509/CRL, attestation, anonymous retrieval and restore | **PARTIAL** | Candidate ZIP, manifest, six-asset checksums, pinned CA/current signed CRL/full-chain revocation, RFC 3161 and fresh-runner proxy-disabled restore passed. Candidate has no public Release attestation or anonymous public readback. |
| T5 — Lean and Python differential vectors | **PASS within checked scope** | Exact-main Lean job passed; generated repository remained clean and 33/33 vectors agreed. |
| T6 — release/version consistency | **FAIL for issuing this source as `v1.0.0`** | Immutable `v1.0.0` already exists and identifies older source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. It cannot be reused, retagged or altered. `v1.0.1` is untagged and remains an unapproved candidate label. |
| T7 — fixed main SHA and candidate distribution | **PASS for candidate SHA `0fc94223…`** | Candidate and fresh offline verification are tied to the exact source SHA. The report/evidence PR itself will advance main, so its resulting main requires a new exact-SHA candidate before any publication. |

## Candidate evidence

- Candidate `v1.0.1` source ZIP: 26,613,423 bytes; SHA-256 `8ae0c0557ea722ac22972318427b897cbc95af86a8735156bac029809686ee67`.
- `software-manifest.json` SHA-256: `4271306d75983bbde1945de4cf3eceaff3e21d5e0d25ac9cb5048deef2f1ceda`.
- Candidate unit test log SHA-256: `09d12bfb94777abbd065c098c1f7742b672a3e0d3c7b1a60f67db8a0d0dfc75b`.
- Candidate verification JSON SHA-256: `19c5b1c869731b573baa5402c46567ae1df82373ae0bbd0ce6cb79de59542400`; fresh offline verification JSON SHA-256: `886879c7aa26596fbc17d8bc7b050b9c7da22fef29fbed301236c2890b7eaa1e`.
- RFC 3161 result `VERIFIED`, TSA statement time `2026-11-30T16:14:49Z`; pinned CA SHA-256 `2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438`; current signed CRLs and full-chain revocation checked. Fresh runner restored and reverified at `2026-11-30T16:15:19Z` with proxy-disabled network.
- Candidate artifact ID `15396714162` (26,508,972 bytes); offline artifact ID `15398240698` (26,573,848 bytes). GitHub reports both expire 2026-12-14 UTC, so they are not durable or independent custody.
- Machine-readable verification JSONs, test log, self-application JSON/output and an evidence index are in [`evidence/acceptance/technical-release-candidate-v1.0.1-0fc94223-2026-12-01/`](../evidence/acceptance/technical-release-candidate-v1.0.1-0fc94223-2026-12-01/). `EVIDENCE-SHA256SUMS` records local digests for the retained files. The 26 MB source ZIP remains a GitHub Actions artifact; its SHA-256 is recorded above.

## Formal acceptance and release boundary

Issue #5 remains the formal G0–G7 ledger. Its recorded states are **G0 PARTIAL / G1 BLOCKED / G2 BLOCKED / G3 PARTIAL / G4 BLOCKED / G5 BLOCKED / G6 PARTIAL / G7 BLOCKED**, with independence **UNPROVEN**. The two accounts are operated by one owner and are not independent reviewers, auditors, witnesses or custodians. No formal G0–G7 state is changed by this technical report.

The existing immutable Kit Release is `v1.0.0`, Release ID `462307265`, source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. The sole Release inventory entry remains that version; no v1.0.1 tag/ref or Release exists. No Release was created, and the old immutable Release was not modified.

**Decision:** `v1.0.0` cannot be reissued for the repaired source. T4 remains PARTIAL without public attestation/readback, and T6 FAILS for this exact version, so a new software Release is NO-GO. To issue an updated technical release, the owner must approve a specific unused version (for example `v1.0.1`) after reviewing this evidence. If this documentation PR is merged, rerun required checks and candidate creation on the resulting exact main SHA before release.

## H / T / D / C / U

- **H:** a fixed main source can build, timestamp and survive clean offline restoration while applicable matrix tests pass.
- **T:** four exact-main required workflows; 483-test job logs and skip reasons; self-application; candidate build; RFC 3161 validation with pinned CA/current CRLs; fresh-runner restore with network proxies disabled; Lean differential check.
- **D:** source SHA `0fc94223ef576971150833c34e0f7bf35a0230ac`; candidate ZIP SHA `8ae0c0557ea722ac22972318427b897cbc95af86a8735156bac029809686ee67`; test log/verification digests above; all required run conclusions success.
- **C:** occupied immutable v1.0.0 tag proves a retag/replacement would misidentify source; candidate workflow explicitly skipped publication, so no attestation or anonymous release readback is inferred.
- **U:** no independent human audit/review/custody, long-term retention, author identity, TSA accuracy bound or earliest public-availability proof. Current hosted artifacts expire 2026-12-14. These limits do not alter the unchanged G0–G7 statuses.
