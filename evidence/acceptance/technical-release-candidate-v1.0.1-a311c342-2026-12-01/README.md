# Exact-main technical evidence — a311c342 (2026-12-01)

This evidence addendum is bound to Kit main source commit a311c34267c8138016e9543cad0f6240291a4002, the merge commit for PR #96. PR #96 contains documentation/evidence updates; this record also verifies the code already present in that tree.

## Required CI and test totals

All nine required checks succeeded on the exact source SHA:

| Run / job | Runtime | Total | PASS | SKIP | FAIL | ERROR |
|---|---|---:|---:|---:|---:|---:|
| [Validate 46479783193](https://github.com/Unjuno/openpreprint-kit/actions/runs/46479783193) | Ubuntu, Python 3.10 | 483 | 466 | 17 | 0 | 0 |
| same | Ubuntu, Python 3.12 | 483 | 473 | 10 | 0 | 0 |
| [Quality 46479783235](https://github.com/Unjuno/openpreprint-kit/actions/runs/46479783235) | Ubuntu audit, Python 3.12 | 483 | 473 | 10 | 0 | 0 |
| same | Windows, Python 3.10 | 483 | 466 | 17 | 0 | 0 |
| same | Windows, Python 3.12 | 483 | 473 | 10 | 0 | 0 |
| same | macOS, Python 3.10 | 483 | 466 | 17 | 0 | 0 |
| same | macOS, Python 3.12 | 483 | 473 | 10 | 0 | 0 |
| [Lean 46479783219](https://github.com/Unjuno/openpreprint-kit/actions/runs/46479783219) | Lean build and differential vectors | — | success | — | — | — |
| [CodeQL 46479783277](https://github.com/Unjuno/openpreprint-kit/actions/runs/46479783277) | Python code scan | — | success | — | — | — |

Skip reasons are explicit and platform-scoped. Each Python 3.10 job skips seven optional Hypothesis property cases because Hypothesis is not installed in the Python 3.10 job. Windows jobs skip ten POSIX-only launcher/permission cases; Ubuntu and macOS jobs skip ten Windows-only ACL/Win32/junction cases. The 3.12 jobs have only the ten OS-inapplicable skips. Those cases execute on their target OS. The full original logs are retained beside this file.

The Windows 3.12 log confirms successful execution of the inherited broad-read ACE rejection, localized trustee display-name resistance, unknown trustee SID rejection, and external hardlink alias rejection tests. Windows ACL test cases were not counted as skipped on Windows. The quality audit log includes the code test; its Windows-only cases are expected skips on Ubuntu.

Latest GitHub alert readback returned zero open Code Scanning alerts and zero open Dependabot alerts. This is automated evidence for the scanned scope and is not an external security audit.

## Candidate, timestamp and offline restore

[Candidate run 46481409008](https://github.com/Unjuno/openpreprint-kit/actions/runs/46481409008) completed successfully on the exact source SHA. build-candidate and the fresh-runner fresh-offline-verify jobs succeeded; publish was skipped because publish=false.

- Candidate source ZIP: 27,045,769 bytes; SHA-256 6b24c1bdc619ca218519708b4d097cfd1b0b9186476ac16f095c6a4e276f5de0.
- Manifest SHA-256: 3d9c4dc39b814c9afab58100d5e5e512b2586c0699e5483b98a4e63e52edf805.
- Six-asset candidate verification: PASS. RFC 3161 token: VERIFIED at 2026-11-30T18:12:22Z; pinned CA SHA-256 2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438; current signed CRLs and full-chain revocation checked.
- Fresh GitHub-hosted runner, with network proxies disabled: verification PASS, offline_source_restore=PASS, same archive and manifest hashes. The source commit and verification JSON agree with the build.
- Local Windows re-verification also passed using Git for Windows OpenSSL 3.5.6 added to the process-local PATH. The first attempt did not find openssl because it was absent from the inherited PATH; no source or trust file was changed. The corrected run matches the archive/manifest digests and verifies the timestamp and current revocation chain.

RFC 3161 provides no accuracy bound or authorship proof here. The verification records authorship=NOT_PROVEN and public_availability=NOT_PROVEN; a candidate-only workflow cannot establish public Release availability.

GitHub Actions candidate artifact IDs and upload digests from the original upload logs:

- Candidate artifact ID 15408810671, size 26,929,186 bytes, artifact archive SHA-256 9fbf2969f09db813ec47d826304dbd4c3d946ed857716956676a692105ced36d.
- Fresh-offline artifact ID 15406799579, size 27,003,993 bytes, artifact archive SHA-256 9c7daa305056b6efc597a7a659fb653e5d58ca81dfed048842c612c570413c49.

These are Actions artifact container digests, distinct from the source ZIP digest. Actions artifact retention is finite and does not establish independent long-term custody.

## Existing public Release

Read-only gh release verify v1.0.0 succeeded. Release ID 462307265 is immutable and targets source ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25, not this source SHA. Its six assets are attested and verify against their published digests, but it cannot attest to or distribute a311c342…. Its attached RELEASE_NOTES_v1.0.0.md contains a stale pre-publication sentence; the Release description records a correction. The immutable Release and tag were not changed.

## Acceptance boundaries

| Criterion | Result on this evidence | Boundary |
|---|---|---|
| T1 required behavior | PASS within exercised scope | Exact-source suite, publication workflow tests and Windows security regressions passed. |
| T2 Python/OS matrix | PASS | Python 3.10/3.12 on Ubuntu, Windows and macOS; all test totals and skips accounted. |
| T3 no known unresolved CRITICAL/HIGH defect | PASS within automated/tested scope | Zero open Code Scanning and Dependabot alerts; Windows SID/DACL and hardlink regressions passed. No external audit is claimed. |
| T4 integrity, RFC 3161, attestation, anonymous retrieval, restore | PARTIAL | Current-source manifest, timestamp, CRL/full chain, candidate and fresh offline restore passed. Public attestation and anonymous Release readback do not exist for this candidate. |
| T5 Lean/formal checks | PASS within checked scope | Exact-SHA hosted Lean workflow passed and 33/33 Python/Lean differential vectors matched. |
| T6 version and publication consistency | BLOCKED for current-source publication | The requested v1.0.0 tag is occupied by an immutable older source. v1.0.1 was only a candidate label; owner approval to publish that exact successor is not recorded. |
| T7 fixed SHA and candidate distribution | PASS for candidate-only distribution | Candidate, manifest, timestamp and fresh restore all bind to a311c342…. Public distribution remains incomplete under T4. |

The Kit's prior G0–G7 statuses are unchanged: G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence remains UNPROVEN. This technical report does not convert any gate to PASS. Independent academic review, human editorial/rights decisions, external audit, independent custody and long-term retention remain separate work.

## H / T / D / C / U record

- **H — Hypothesis:** source a311c342… can pass required CI, its full applicable Python/OS tests, exact-source candidate validation, RFC 3161 verification and fresh offline restore.
- **T — Test:** nine exact-SHA required checks; 483-test matrix across Ubuntu/Windows/macOS and Python 3.10/3.12; Windows ACL/hardlink regressions; candidate build, timestamp/trust verification, and proxy-disabled fresh-runner restoration.
- **D — Data:** all nine required checks succeeded; candidate and offline reports both state PASS with matching source and manifest hashes; publication job was skipped.
- **C — Counterexample:** any non-success required check, incorrect skip classification, changed asset/hash, invalid CRL/chain, offline mismatch, or accidental Release publication would falsify the claim. None occurred in this run.
- **U — Uncertainty:** no public Release/attestation for a311c342…, no exact-version owner approval for a successor, no proof of authorship or timestamp accuracy, and no independent human audit/custody or permanent-retention guarantee.

