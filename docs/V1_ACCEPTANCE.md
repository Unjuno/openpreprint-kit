# OpenPreprint Kit — practical acceptance and project closeout

**Scope:** This document defines a proportionate, project-specific check for whether the already-published OpenPreprint Kit is usable for its documented purpose and can be closed out. It is not a universal preprint, security, archival, or academic standard.

**Revision requested by the repository owner on 2026-12-04:** replace the former mandatory G0–G7 assurance ladder as the project-closeout test. The previous text is preserved at [`archive/V1_ACCEPTANCE_G0-G7_2026-11-21.md`](archive/V1_ACCEPTANCE_G0-G7_2026-11-21.md). Its history does not prove who drafted it or that the owner personally approved every item: GitHub attributes the relevant commits and PR #60 merge to the `Unjuno` account, while PR #60's body claims owner approval and no separate human approval review is recorded. The owner has said they do not recall creating that process. Do not treat that prior claim as established personal authorization.

## What “usable and complete enough” means here

The project is usable when the released tool can complete its main job—package research materials, bind them to hashes and timestamp evidence, verify the package, reject a clearly invalid/tampered case, and preserve/restore a published package—and the operator can understand the limits. Project closeout does not promise continued maintenance, a service-level guarantee, academic peer review, a complete security audit, authorship verification, or ten-year availability.

The Kit's v1.0.0 and v1.0.1 software Releases already exist and are immutable. This document does not authorize a replacement, retag, or new software Release.

## Practical acceptance checklist

| Check | Pass when | Evidence to keep |
|---|---|---|
| 1. Released artifact identity | The chosen existing Release is public and immutable; its tag resolves to the recorded source SHA; Release attestation and asset hashes verify. | Release URL/ID, source SHA, verification output, asset manifest and SHA-256. |
| 2. Main user workflow | A representative paper/research package can be prepared and validated; timestamp evidence can be checked under a stated trust policy; the resulting published package can be downloaded and verified. | Exact source/release identity, commands or workflow URL, report, environment and outcome. Existing successful self-application and Release records may be reused. |
| 3. Basic failure safety | At least representative altered-content and wrong-trust cases are rejected. Record the actual negative cases; there is no fixed universal quota. | Case, expected result, actual result and log or test link. |
| 4. Recovery | At least one published preservation bundle can be restored without relying on a live GitHub download during restoration, and the restored bytes match the recorded digest. | Bundle SHA-256, restore environment, network condition and comparison result. Existing successful 4/4 restore evidence may be reused. |
| 5. Operator understanding | Short instructions explain preparation, verification, publication/preservation, recovery, and the limits below. | Link to the quickstart/runbook and this closeout record. |
| 6. Owner closeout | The owner says the demonstrated capability is sufficient for the project's stated purpose and accepts the listed limits. | Dated owner statement or recorded issue comment. No separate account or independent reviewer is required. |

A failure in a core workflow, a mismatch in a published digest/attestation, acceptance of a clearly tampered package, exposure of a secret, or a known release-blocking critical/high defect means **NOT READY** until addressed. Missing optional assurance evidence means **READY WITH LIMITS** when the practical checklist above passes; it is not automatically a product failure.

## Operating choices for this project

### Settings (historical state)

Check and record the settings that can be observed now. Do not make proving an unavailable historical GitHub settings snapshot a retrospective blocker. If publication-time settings cannot be reconstructed, state that limitation; do not infer the old setting from today's value.

### Preservation records

Use an event-based record for each publication/preservation operation; no monthly mirror inspection is assumed. Record the approval reference, repository/tag/source SHA, Release ID, asset and manifest hashes, RFC 3161 token/report hash and verification result, workflow/run URL, and restore result when a restore is performed.

For tamper evidence, place the receipt and its checksum in an immutable Release and timestamp the receipt/manifest digest. An Issue comment may index the receipt but is editable/deletable. A timestamp proves that the digest was submitted under the selected TSA policy by the TSA time; it does not prove authorship, public availability, or protection against compromise of the GitHub account.

### Editorial and privacy procedures

For this project's closeout, prepare a clear procedure for rights, publication consent, conflicts of interest, privacy, corrections and withdrawal. Do not invent a reviewer or claim an exercise occurred if it did not. Actual editorial decisions and exercises are publication-specific operational work; they are not prerequisites for saying the software itself is usable. A real publication must still obtain whatever rights/consent and editorial decisions apply to that publication.

### Security and lifecycle limits

Keep the security and lifecycle test results and known risks visible. A zero-alert snapshot is not proof of zero vulnerabilities. A verified RFC 3161 token does not prove authorship or public availability, and TSA accuracy may be unspecified. The current renewal path cannot rescue an original proof after it has expired or become invalid; renewal needs to happen while the old proof is still trustworthy. A real CA migration/live renewal and long-term availability are not claimed unless separately demonstrated.

An external audit, independent custody, fixed monthly schedule, large fixed negative-test quota, two-repository/four-version publication matrix, and live correction/withdrawal exercises are optional higher-assurance work for projects that need those claims. They are not universal requirements for practical use or project closeout here.

## Current project result

The existing v1.0.1 Release is immutable and its source/attestation verification is recorded. The preservation-only `preservation-2026-12-04` Release has 8/8 anonymously downloaded asset hashes matched and 4/4 offline restores passed. The recorded Windows lifecycle run against v1.0.1 source was 68 PASS, 1 environment-related SKIP, 0 FAIL and 0 ERROR. These support practical usability for the stated scope; see [Release Readiness](RELEASE_READINESS.md), [Issue #5](https://github.com/Unjuno/openpreprint-kit/issues/5), and the dated owner closeout record.

**Project decision:** `READY WITH LIMITS` for documented GitHub-based preprint packaging, verification and preservation. The current source does not claim independent review, scientific correctness, authorship proof, complete security certification, live TSA migration, or long-term availability. The project may be closed without continuing the old G0–G7 checklist. Reopen work only for a concrete defect, a new required capability, or a stronger assurance claim the owner actually wants.

## Scope changes

The archived G0–G7 table remains available as a historical record. It is not the acceptance authority for this practical closeout after this revision is merged. No past test result, release, or evidence is rewritten by this change.
