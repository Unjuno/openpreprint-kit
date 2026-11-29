# Issue #5 evidence update draft — 2026-11-30

This is prepared text for the Kit's Issue #5. It has **not** been posted. The available GitHub sidebar account is read-only for this repository; the authenticated CLI account is `Unjuno`, which the owner instructed Codex not to use.

---

## Technical repair evidence (local only; no gate promoted)

Base `main`: `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`.

Tested source commit: `2923c554e4d456da9828cf3de11fd859a2710de6` (local branch `codex/technical-audit-evidence-2026-11-30`; not pushed or hosted).

Windows 11 Home build 26300, CPython 3.12.10, OpenSSL 3.5.6, hash-locked dependencies:

- Full suite: 482 run, 461 passed, 21 skipped, 0 failures, 0 errors.
- Full log: `evidence/acceptance/technical-final-d709a38-2026-11-30/windows-full-suite-final-2026-11-30.log`.
- Full log SHA-256: `c7f51e6bbf289b36758b4e52aaaac71c9a1473a52f1d7ce4c2a8a182ae378884`.
- Focused PDF/publisher/hardening regressions: 28/28 passed; log SHA-256 `add34c99020dd4969cd4667668e8c383bb9e3024590b2a1e44a1574cbd159596`.
- Windows SID/DACL negative tests reject inherited broad read access, localized display-name variants with a broad-read SID, and unknown trustee SIDs before key creation. Safe protected DACL creation passes.
- PDF validation and staging now use bounded race-safe byte snapshots; a regression makes unsafe read rejection explicit.

The 21 local skips are listed with reasons in the raw test log and `local-repair-evidence.json`. They are platform-specific shell/POSIX permission tests or Windows symlink tests requiring privilege; their applicable hosted OS tests remain necessary.

Previous failed/intermediate test logs are retained and described in `local-repair-evidence.json`; they were not overwritten. The final clean run above supersedes them for this local tested source commit.

## Current release / gate boundary

- Existing immutable Kit `v1.0.0` remains untouched at Release ID `462307265`, source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`.
- Current local source has not been pushed, reviewed on GitHub, or tested by hosted CI. Candidate-only run `46296817234` targets old main and is stale for these repairs.
- Managed Codex Security diff scan remains BLOCKED; it did not produce a scan result.
- G0–G5 remain PARTIAL, G6–G7 remain BLOCKED, independence remains UNPROVEN. No G0–G7 status is promoted by this local test result.
- Technical release remains NO-GO. `v1.0.0` is already immutably occupied; do not retag or rewrite it.

Required next evidence: create and review a PR for `2923c554…`, run the required exact-head CI/security/formal matrix, merge through the authorized GitHub account, rerun checks on final `main`, then build a new source-bound candidate and verify its RFC 3161 token, attestation, anonymous assets, and offline restoration. Select an unoccupied release version and receive its explicit approval before publication.
