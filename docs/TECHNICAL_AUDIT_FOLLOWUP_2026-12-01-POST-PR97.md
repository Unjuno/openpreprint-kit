# OpenPreprint Kit — technical audit follow-up after PR #97 (2026-12-01)

## Fixed scope and outcome

This evidence snapshot tests Kit `main` at `790bf5800a249ffa3ff7cb5df90a9b4e0b00093f`, after PR #97. The implementation tested is the exact committed tree; no local source edits were present. All nine required CI jobs succeeded. Candidate workflow [46492271244](https://github.com/Unjuno/openpreprint-kit/actions/runs/46492271244) built the exact source, verified RFC 3161/manifest/trust, and passed fresh-runner offline restore. Its publish job was skipped by `publish=false`.

**Technical candidate: PASS within measured scope. Public technical Release: NO-GO pending successor-version approval and missing public Release evidence.**

Full raw test log, machine verification JSON and all exact hashes are in [the evidence record](../evidence/acceptance/technical-release-candidate-v1.0.1-790bf580-2026-12-01/README.md).

The existing Kit `v1.0.0` Release (ID `462307265`) is immutable and targets `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. It was not altered. This source cannot be published under that occupied version. The candidate's `v1.0.1` label is not approval to publish a successor version.

## Exact-main CI and complete test accounting

Runs on the fixed SHA:

- Validate: [46487728623](https://github.com/Unjuno/openpreprint-kit/actions/runs/46487728623), Python 3.10 and 3.12.
- Lean: [46487728751](https://github.com/Unjuno/openpreprint-kit/actions/runs/46487728751), build/kernel check, no `sorry`/`admit`/axiom tactics, generated vectors unchanged, differential tests pass.
- CodeQL Python: [46487728908](https://github.com/Unjuno/openpreprint-kit/actions/runs/46487728908).
- Quality/OS regression: [46487729033](https://github.com/Unjuno/openpreprint-kit/actions/runs/46487729033), attempt 2; the first attempt's macOS runner was cancelled due to hosted runner capacity, and attempt 2 succeeded.

The two Validate jobs, three Audit/quality jobs and four OS/Python jobs together total 9/9 success. Each full-suite job ran 483 tests and had 0 failures and 0 errors:

| Runner and Python | Total | PASS | SKIP | FAIL | ERROR |
|---|---:|---:|---:|---:|---:|
| Linux 3.10 validation | 483 | 466 | 17 | 0 | 0 |
| Linux 3.12 validation | 483 | 473 | 10 | 0 | 0 |
| Linux 3.12 audit | 483 | 473 | 10 | 0 | 0 |
| Windows Server 2025 3.10 | 483 | 466 | 17 | 0 | 0 |
| Windows Server 2025 3.12 | 483 | 473 | 10 | 0 | 0 |
| macOS 3.10 | 483 | 466 | 17 | 0 | 0 |
| macOS 3.12 | 483 | 473 | 10 | 0 | 0 |

Skip accounting is explicit. Both Windows jobs skip five POSIX shell-launcher integration tests and five POSIX key-permission/directory/exclusive-create tests. Windows Python 3.10 additionally skips seven optional Hypothesis property tests because the locked workflow adds Hypothesis only on Python 3.12. The Linux/macOS Python 3.12 runs skip ten Windows-specific ACL/Win32/junction tests; Python 3.10 skips the same ten plus seven optional Hypothesis properties. These are inapplicable/optional checks and remain labeled SKIP.

Windows 3.12 raw logs confirm the localized-name-independent ACL regressions passed: broad SID read access rejected before signing, inherited broad-read ACE rejected before key creation, localized display names cannot bypass wide-read SID checks, unknown trustee SID rejected, unsafe key/key-directory ACL rejected, competing CREATE_NEW key preserved, and Windows safe-read/junction/Win32 cases passed. Windows 3.10 and 3.12 full suites both succeeded.

## Candidate cryptographic and offline verification

Candidate run [46492271244](https://github.com/Unjuno/openpreprint-kit/actions/runs/46492271244) succeeded in 1m51s on exact source `790bf…`. Build job `142107720055` and fresh offline restore job `142108707880` succeeded; publish job `142108902465` was skipped. The build verified the pinned TSA CA, current signed CRL/full chain, SHA-256 manifest, and RFC 3161 token; the second runner restored and verified the ZIP with network proxies disabled.

- Source ZIP SHA-256: `d2cec13c3832852b6581268ee65c22de1274ba66f72c2a75ad9519a1671c0c4e`.
- Manifest SHA-256: `84d194f64551c6bd4f74fd89fea1eeda62cb0b5c9065fad336fe33cbd4ef6d88`.
- Artifact ZIPs: 26,940,128 bytes / SHA-256 `33e412ed2eb1a32acb6ff14322ada8eb5b17d9000a5bec4469438d0c74550f32`; 27,021,213 bytes / SHA-256 `97a38762348802c926411f4369888471c5b3b0d323768c8825c63197b176f4c5`. Local downloads matched the GitHub artifact API digests.
- RFC 3161 status: VERIFIED; TSA-stated time `2026-11-30T19:11:43Z`; policy OID `1.2.3.4.1`; pinned CA SHA-256 `2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438`; current signed CRLs/full chain checked.
- Timestamp accuracy and authorship are not proven; no public Release availability or public attestation exists for this candidate.

## T1–T7 assessment

| Requirement | Result | Evidence boundary |
|---|---|---|
| T1 — required behavior | PASS within exercised scope | Nine exact-main jobs and 483-test full suites pass; security-sensitive Windows regressions pass. This is not a claim that an independent auditor has certified all behavior. |
| T2 — Python / OS matrix | PASS | Linux, Windows, macOS on Python 3.10/3.12; per-job PASS/SKIP counts above. |
| T3 — no unresolved CRITICAL/HIGH | UNKNOWN | CodeQL workflow ran successfully, but no complete current alert inventory or independent security audit is claimed here. CI and AI review alone cannot prove zero such defects. |
| T4 — hashes, manifest, RFC 3161, attestation, anonymous retrieval, restore | PARTIAL | Candidate hashes, timestamp, CA/CRL checks and fresh-runner offline restore pass. Current source has no immutable Release, GitHub attestation, or anonymous Release asset readback. Existing v1.0.0 evidence applies to older source only. |
| T5 — Lean / differential vectors | PASS | Exact-main Lean build/kernel checks and Python/Lean differential workflow passed; vector regeneration left the source unchanged. |
| T6 — release/version consistency | BLOCKED for v1.0.0 | Immutable v1.0.0 belongs to older SHA `ed0d79c…`; it cannot be reused. No v1.0.1 publication approval is implied by candidate-only selection. |
| T7 — fixed source and distribution | PASS for candidate-only source `790bf…`; NO-GO for public distribution | Candidate and fresh restore bind to exact main SHA. Public release/attestation and anonymous readback are absent. |

## Formal acceptance and remaining people

G0–G7 are unchanged: **G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence UNPROVEN.** Same-owner accounts do not satisfy independent review, audit, witness, or custody requirements.

The technical testing is substantially complete for this fixed source. A new public Release still requires (1) an owner-selected and explicitly approved unused version, because `v1.0.0` is immutable at an older commit; and (2) a separate publication authorization for that exact version. Public Release attestation and anonymous download/byte comparison must then be executed and recorded. Human assurance, independent custody and long-term preservation remain unmet operational work and are not marked PASS here.

## H/T/D/C/U record

- **H:** an exact-source candidate must pass protected-branch CI, required test matrix, cryptographic validation, offline restoration and strict tag/immutability checks without publishing a pre-approved version or reusing an immutable tag.
- **T:** main SHA `790bf…`; nine required CI jobs; seven full-suite job logs; candidate run `46492271244`; artifact downloads and local SHA-256 checks; candidate and fresh-runner JSON.
- **D:** all recorded technical workflows passed on this exact source; exact suite pass/skip totals are above; the publish job was skipped by design. Candidate source ZIP/manifest/TSA verification and fresh-runner offline restore passed.
- **C:** this finding would be falsified by a failed mandatory job, a mismatch between artifact API and downloaded bytes, a manifest/source SHA mismatch, invalid RFC 3161/CRL verification, a failed offline restore, or evidence that the existing immutable v1.0.0 targets this source.
- **U:** T3's zero-CRITICAL/HIGH claim, current-source public attestation and anonymous retrieval, TSA accuracy/authorship, independent human acceptance/custody, long-term preservation, and owner approval for a successor version remain unproven or incomplete.
