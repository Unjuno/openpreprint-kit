# G1 owner settings and reuse — current action package

**Readback date:** 2026-12-04 JST. Current settings below were read from GitHub after the approved settings updates. This package records current configuration; it does not claim that current readback alone proves when the settings first became effective.

## Controlling acceptance condition

G1 in [`V1_ACCEPTANCE.md`](../V1_ACCEPTANCE.md) requires an enabled template, two distinct public paper repositories derived from it, and readback of immutable-release settings, protected branches, required CI, and required human review. The owner controls both `Unjuno` and `TAKAYASHIKIJUNYA`; activity from both accounts is technical workflow evidence only. Independence remains `UNPROVEN` and is not treated as a substitute for the required review rule.

## Current GitHub readback

| Target | Current readback | Evidence source |
|---|---|---|
| `Unjuno/openpreprint-kit` | Public; template enabled; immutable releases enabled. Active `protect-main` ruleset (ID `27207738`) requires PRs, **1 approving review**, strict `validate (3.10)`, `validate (3.12)`, and `audit`, plus deletion and non-fast-forward blocks. | `GET /repos/Unjuno/openpreprint-kit`; `/immutable-releases`; `/rulesets/27207738` |
| `Unjuno/openpreprint-kit-paper` | Public; template source is `Unjuno/openpreprint-kit`; immutable releases enabled. `main` requires **1 approving review**, strict `validate (3.10)`, `validate (3.12)`, and `audit`; administrator enforcement is enabled. | `GET /repos/Unjuno/openpreprint-kit-paper`; `/immutable-releases`; `/branches/main/protection` |
| `Unjuno/openpreprint-kit-robustness-eval` | Public; template source is `Unjuno/openpreprint-kit`; immutable releases enabled. `main` requires **1 approving review**, strict `audit`, CodeQL Python, Lean, macOS, Windows 3.12, and validate 3.10/3.12; administrator enforcement is enabled. | `GET /repos/Unjuno/openpreprint-kit-robustness-eval`; `/immutable-releases`; `/branches/main/protection` |

The readback was performed against Kit main `6e14a920e568f8734465235ce74090385b8deb57`. Both paper repositories are distinct public repositories generated from the Kit template. `TAKAYASHIKIJUNYA` has effective `write` permission on all three repositories; both GitHub accounts have the same owner and are not represented as independent reviewers. The Kit repository's legacy branch-protection endpoint returns 404 because its default branch is protected by the active ruleset above; the ruleset response is authoritative.

All three repositories currently report immutable releases enabled, and the four formal paper Releases are published and immutable. The current API readback does not expose the date the setting was enabled. Confirm the prior-to-publication timing from contemporaneous records if that timing is required for the G1 determination; do not infer it from today's value alone.

## Gate status and remaining owner confirmation

The previous configuration deficiency (zero required approvals on Kit and first-paper) is resolved in current settings. The formal G1 status remains **PARTIAL** pending owner acceptance of this complete readback and evidence that the required settings were in place at the required time relative to the formal paper publications. This is a bounded evidence/acceptance gap, not a current zero-review configuration gap.

Record the exact settings readback and owner decision in Issue #5. Preserve every existing immutable Release. Do not treat same-owner account activity as independent review.

## Explicit non-claims

- A 404 from the legacy Kit branch-protection endpoint is not evidence that the Kit branch is unprotected; its active ruleset is the authoritative readback.
- Same-owner account switching does not supply an independent reviewer.
- Current `immutable-releases.enabled=true` does not by itself establish when the setting was enabled.
- Repository settings and CI success do not establish human editorial review or completion of G6.
- No existing Release is modified by this package; no formal Kit software Release is created by this package.
