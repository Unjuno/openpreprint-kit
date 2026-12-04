# Operator handoffs — optional and historical assurance procedures

> **Project closeout basis:** use [practical acceptance and project closeout](../V1_ACCEPTANCE.md). The G0–G7 handoff packages below preserve earlier, higher-assurance tasks and evidence. They are not all required to use the existing software or to close this project. Do not report an optional exercise or independent review as completed unless it actually occurred.

## Current technical release

OpenPreprint Kit v1.0.1 is published and immutable (Release ID 465876998), bound to released source SHA eeb1c3a42bc0b8493a67e21a2f46bedc4092aea1. PR #105 merged the practical acceptance and closeout documentation; PR #106 refreshed the readback index. Issue #5 carries the current live main SHA and release evidence index.. The exact-source publication workflow succeeded; Issue #5 records the 9/9 PR checks and release verification evidence. Existing v1.0.0 (Release ID 462307265) is also immutable at a different source SHA. Neither release or tag may be moved, replaced, or reused.

## Historical G0–G7 status

Older Issue #5 entries record:

**G0 PARTIAL / G1 BLOCKED / G2 BLOCKED / G3 PARTIAL / G4 BLOCKED / G5 BLOCKED / G6 PARTIAL / G7 BLOCKED**

These are historical assurance-gate classifications, not a verdict that the existing v1.0.1 software is unusable. Independence remains **UNPROVEN** where no independent person was involved. A handoff package is a request for work, not proof that the work occurred.

Issue #5 remains an evidence index. Account switching between Unjuno and TAKAYASHIKIJUNYA is not independent review because both accounts have the same owner.

## Handoff procedures

| File | Use |
|---|---|
| [G1-owner-settings.md](G1-owner-settings.md) | Historical setup instructions; verify actual current settings before deciding G1. |
| [G2-optionA-publication.md](G2-optionA-publication.md) | Historical first-publication handoff; use Issue #5 for current Release inventory. |
| [G4-independent-observer.md](G4-independent-observer.md) | Optional independent observation procedure; do not claim independence without evidence. |
| [G5-custodian-handover.md](G5-custodian-handover.md) | Custodian procedure; apply the formal GitHub-only and offline-restore criteria. |
| [G6-human-review.md](G6-human-review.md) | Formal editorial/privacy decisions and exercise requirements. |
| [G6-human-review-handoff-2026-11-29.md](G6-human-review-handoff-2026-11-29.md) | Fixed-input package prepared for the human reviewer. |
| [G7-external-audit.md](G7-external-audit.md) | Optional external-audit procedure; apply the current formal G7 criteria. |

## Historical snapshot retained

The following 2026-11-29 handoff text is preserved as history. Its per-gate states differ from the newer Issue #5 master index and must not be used as current formal status.

<details>
<summary>Historical handoff text (2026-11-29 snapshot)</summary>

The two public paper repositories exist and declare the Kit as their template source:

- [openpreprint-kit-paper](https://github.com/Unjuno/openpreprint-kit-paper)
- [openpreprint-kit-robustness-eval](https://github.com/Unjuno/openpreprint-kit-robustness-eval)

Their live repository settings and all five currently published Immutable Releases are listed in the snapshot. Do not use older handoff text saying that the second repository or its Releases are missing.

- **G1 — PARTIAL:** template-derived public repositories and immutable setting are verified; the Kit and first-paper branch rules still require zero approving reviews, and first-paper admin enforcement is off.
- **G2 — PARTIAL:** five published Immutable Releases and 55 attested assets verify; owner confirmation against the full acceptance checklist remains.
- **G4 — PARTIAL:** owner-route observation packages for all four target versions exist and were technically reverified on the owner's Windows host. The owner has not yet accepted the package in Issue #5; the signing-key fingerprint was not confirmed through a separate channel, and independence remains UNPROVEN. An independent observer is an optional higher-assurance route, not a condition in the current acceptance table. See [G4 evidence and acceptance checklist](G4-independent-observer.md) and the [fixed-source gate table](../ACCEPTANCE_SNAPSHOT_2026-11-29.md#gate-status-and-remaining-conditions).
- **G5 — PARTIAL:** all four formal target ZIPs have fixed hashes and local offline-restore records, and hosted verification evidence covers the published releases. The required immutable mirror/retained copy and owner confirmation of retention and inspection responsibility remain outstanding. Independent custody is not claimed. See [G5 evidence and remaining conditions](G5-custodian-handover.md) and the [fixed-source gate table](../ACCEPTANCE_SNAPSHOT_2026-11-29.md#gate-status-and-remaining-conditions).
- **G6 — BLOCKED:** a real human must complete the editorial/privacy decision, review, synthetic correction exercise, and synthetic withdrawal exercise. See the [2026-11-29 handoff](G6-human-review-handoff-2026-11-29.md).
- **G7 — BLOCKED:** owner confirmation of fixed-SHA security/privacy assessment, lifecycle/recovery evidence, residual risks, and ongoing maintenance responsibility is still needed. External audit is optional under the current formal criteria and is not claimed.

Do not treat a handoff document as evidence that the requested human action occurred. Unjuno and TAKAYASHIKIJUNYA have the same owner; that activity can test technical paths but cannot be counted as independent human review/audit/custody.

</details>
