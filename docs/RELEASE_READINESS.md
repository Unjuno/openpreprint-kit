# OpenPreprint Kit — Release Readiness

**Readback:** 2026-11-30 JST
**Kit main:** `5f58457d4f2e058d740b5a1c05a535d08ab78441`
**Existing immutable software Release:** `v1.0.0`, Release ID `462307265`, target `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`

## Current decision

**NO-GO for a new technical Release from current main.** The name `v1.0.0` is already an immutable Release of older source. Do not change it. Current main's required CI is green, but a complete security review has not finished (T3 UNKNOWN), and current Kit main has no timestamped versioned distribution verified through anonymous retrieval and restore (T4/T7 incomplete). A version-aware workflow patch has local tests only; it is not yet in a PR or main.

The requested `v1.0.0` cannot be republished. The owner must select and explicitly approve a different SemVer for the final Release. `v1.0.1` is an example only, not a selected or approved version.

## Technical gates

| Gate | Current state |
|---|---|
| T1 required features | PASS on current main; not the older immutable source |
| T2 Python/OS matrix | PASS on current main, 9/9 required contexts; 471 tests per hosted row |
| T3 no known CRITICAL/HIGH defect | UNKNOWN; whole-source security review incomplete |
| T4 integrity, timestamp, attestation, anonymous retrieval, restore | PARTIAL; paper workflow evidence passes, current Kit source distribution absent |
| T5 Lean/differential checks | PASS; Lean success, 33/33 vectors |
| T6 release/version consistency | FAIL for occupied `v1.0.0`; local fix is unmerged |
| T7 final SHA CI and distribution evidence | PARTIAL / NO-GO |

Local Windows 11 / CPython 3.12.10: 473 tests, 453 pass, 20 skip, 0 failures/errors on the work-in-progress patch snapshot, followed by 14/14 targeted tests after the final workflow ordering fix. Full raw run: [`evidence`](../evidence/acceptance/technical-windows-local-2026-11-30/README.md). Hosted exact-main results are separate and are the authoritative current-main CI evidence.

Paper self-application run [46286052049](https://github.com/Unjuno/openpreprint-kit-paper/actions/runs/46286052049) and live RFC 3161/fresh-runner restore run [46286073465](https://github.com/Unjuno/openpreprint-kit-paper/actions/runs/46286073465) passed on paper main `ecfc84d…`. They created no Release; their artifacts expire after 14 days. PDF byte reproducibility remains UNKNOWN.

## Existing state and remaining work

- Existing immutable Kit `v1.0.0` is Release ID `462307265`, source `ed0d79c…`; preserve it unchanged. It has a confirmed MEDIUM private-key cleanup race and stale notes asset. Current main includes the fix.
- Kit main has no open PRs. The release workflow/version patch is local and unmerged; focused suite passes 14/14. It requires review, PR CI, merge approval if requested by GitHub policy, and post-merge required CI.
- T3 requires a completed bounded security review. CodeQL and alert APIs are not a substitute; the Deep Scan did not complete because the host could not provide the required managed read-only worker profile.
- After the workflow fix is merged, select a new version, perform candidate-only build/TSA/fresh offline restore, recheck the exact candidate and all assets, then decide T1–T7. Publishing additionally requires explicit approval of that exact version and successful T1–T7.
- G0–G5 remain PARTIAL, G6–G7 BLOCKED and independence UNPROVEN as recorded in Issue #5 R202. Do not mark them PASS without the required evidence. Independent audit/review/custody remain separate assurances and are reported explicitly.

No Release was issued and no existing immutable Release was changed in this readback.
