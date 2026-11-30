# OpenPreprint Kit — technical software release policy

**Owner directive:** 2026-11-29, in the Codex task “OpenPreprint Kit — 技術完成・徹底鑑定・v1.0.0正式リリース指令”.

## Purpose and scope

This policy governs the technical release of the OpenPreprint Kit software as `v1.0.0`. It separates software behavior and distribution quality from the operational and scholarly assurance gates G0–G7. The owner explicitly directed that independent academic review, external security audit, independent custody, and long-term preservation guarantees remain visible as separate assurance work and do not indefinitely block a technically complete software release.

This is a prospective policy change. It does not retroactively rewrite prior test results, audit findings, release observations, or G0–G7 verdicts. G0–G7 requirements remain in [`V1_ACCEPTANCE.md`](V1_ACCEPTANCE.md); their recorded statuses must continue to reflect the evidence actually available. A technical release does not imply G0–G7 PASS, independent review, scientific validity, external security certification, or long-term availability.

## Required technical criteria

The `v1.0.0` technical release is eligible only when all seven criteria below are PASS on the exact release source and distribution:

| ID | Required result |
|---|---|
| T1 | All specified mandatory features are implemented and operate correctly. |
| T2 | Applicable mandatory tests pass for Python 3.10 and 3.12 on Windows, Linux, and macOS. Every skip has a recorded reason and is exercised in its applicable environment; a skip is not counted as a pass. |
| T3 | No known unresolved CRITICAL or HIGH defect remains, including in security boundaries, private-key handling, filesystem operations, publication, or revocation checking. |
| T4 | SHA-256, manifests, RFC 3161, X.509/CRL, immutable releases, attestations, anonymous retrieval, restoration, and rejection of invalid inputs behave as specified. |
| T5 | Lean formal checks pass and all existing Python differential vectors match. This is not a claim that the production Python implementation is fully formally verified. |
| T6 | Dependency locks, GitHub Actions, publication flow, distribution assets, and version numbers are consistent. |
| T7 | Required CI and distribution verification pass on the fixed final main SHA. |

Do not add new features or theorems to the acceptance scope unless necessary to resolve a mandatory defect. Do not mark a criterion PASS without its required evidence. Distinguish FAIL, UNKNOWN, and BLOCKED.

## Release procedure and claims

After T1–T7 pass on fixed main, the owner’s explicit release authorization may be used to integrate the final changes and publish the immutable release, provided required GitHub permissions and branch protections allow it. **The Kit's `v1.0.0` tag is already occupied by immutable Release ID `462307265` at source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. It cannot be reused, moved, or edited to identify another source.** The 2026-11-29 authorization to issue `v1.0.0` does not itself select a successor version. If the requested version is occupied, stop before publication and obtain explicit owner approval for an exact unused SemVer. Record the final main SHA, required CI run IDs, source archive hash, `SHA256SUMS`, signatures/attestations, Release ID, and anonymous download/byte verification. Do not modify existing immutable releases.

The release description must state that this is the technically completed software release and that independent security audit, academic peer review, and long-term preservation assurance remain incomplete when they have not been completed. Keep G0–G7 findings and residual risk visible in the final readiness and audit reports.

## Difference from the prior release criterion

Before this owner directive, `V1_ACCEPTANCE.md` treated G0–G7 as the sole release acceptance criteria. This policy adds T1–T7 as the controlling criterion for the software-only `v1.0.0` technical release. G0–G7 remain intact as operational and scholarly assurance criteria and are not waived or changed. The residual risk is that software may be released before independent review, external audit, independent custody, or long-term preservation is complete; the release notes and reports must state that limit plainly.
