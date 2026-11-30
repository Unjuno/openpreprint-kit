# OpenPreprint Kit v1.0.0 — current technical status and correction

**Existing immutable Release:** published 2026-11-29T11:44:21Z; Release ID `462307265`; tag/source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`.
**Current main at 2026-11-30 readback:** `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`.
**Local repair candidate:** branch `codex/technical-audit-evidence-2026-11-30`, based on that main; source fixes are commits `885820d` and `2923c55`; exact local Windows test correction commit `260dc98a319f0c68e65ce8e5f2f3f8be8d694619` remains unpushed.

This repository note is an addendum. It does not replace or modify the immutable Release or its attached six assets. The attached `RELEASE_NOTES_v1.0.0.md` remains byte-for-byte as published (SHA-256 `fc5ad7bcedfdbb852c76073e385902c07708f8f97a8edc632ab39d6d0bd1c40e`) and contains stale pre-publication wording.

## What is verified

- GitHub reports `v1.0.0` as public and immutable. Release attestation verification passes, and all six attached asset digests match the anonymous downloads.
- The source ZIP SHA-256 is `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f`. RFC 3161 timestamp verification, release asset integrity and offline restore passed for this existing version under the recorded trust policy.
- A MEDIUM private-key cleanup race exists in that published source: if this invocation loses an exclusive-create race, its exception cleanup could unlink the competing invocation's newly created key. The release is immutable and has not been changed.
- PR #85 fixed ownership-aware cleanup and added collision regressions. PR #86 corrected CodeQL action refs. Current main `d709a38…` had 9/9 required CI success before this local repair. Local repair commits `885820d` and `2923c55` further harden Windows key ACL checks and bind manuscript staging to safe snapshots; they are not yet in a GitHub PR or main.
- This turn freshly downloaded all six immutable Release assets without GitHub token variables, matched their published SHA-256 values, passed `gh release verify`, and passed local manifest plus RFC 3161/CA/CRL verification. The refreshed record is [`anonymous-readback-2026-11-30.json`](../evidence/acceptance/software-release-v1.0.0-2026-11-29/anonymous-readback-2026-11-30.json). It remains evidence for the older release source `ed0d79c…` only.
- Five paper Releases (paper v1/v2 and robustness-eval v1.0.0/v2.0.0/v2.0.1) passed read-only attestation, anonymous byte, citation, current-CRL RFC 3161 and fresh-runner offline restore in [run 46272231071](https://github.com/Unjuno/openpreprint-kit/actions/runs/46272231071). This run verifies paper Releases, not the Kit's current main distribution.

## Acceptance status

The immutable `v1.0.0` is published at `ed0d79c…` and its six assets reverified, but its attached release-notes asset still says the Release was not issued; the release page body records this discrepancy without altering the signed assets. The local post-release repair candidate has passing Windows R217 (482 total, 462 PASS, 20 SKIP, 0 FAIL/ERROR) and WSL 3.10/3.12 full suites plus local Lean/vector checks. Hosted CI on the repair SHA is pending. R216's missing-OpenSSL-PATH setup errors and R214's incompatible dependency errors are preserved as diagnostics and excluded from acceptance. A separate read-only AI adversarial review found no confirmed HIGH/CRITICAL in its stated scope; the managed Deep Scan could not start because the parent environment lacks a managed filesystem permission profile, and Windows NTFS hardlink alias behavior remains untested. Current T1/T2/T4 are PARTIAL, T3 UNKNOWN, T5 PASS locally, T6 FAIL for publishing this repair under the already occupied `v1.0.0` tag, and T7 BLOCKED pending PR/main. See [`TECHNICAL_ACCEPTANCE_FINAL.md`](TECHNICAL_ACCEPTANCE_FINAL.md) for the current gate decisions.

No claim is made that G0–G7 are all PASS, that the software has undergone independent security review or academic peer review, or that long-term preservation is guaranteed. Their formal criteria and last recorded statuses remain unchanged. The evidence directory and [`TECHNICAL_ACCEPTANCE_FINAL.md`](TECHNICAL_ACCEPTANCE_FINAL.md) contain the current fixed-source results and residual risks.

## Version constraint

GitHub's immutable release and tag already occupy `v1.0.0`; the repository preflight rejects existing tags/releases. A repaired source cannot be issued under the same immutable tag. A future patch release requires the owner to choose and authorize a new version, after which candidate generation, TSA verification, fresh offline restore, final CI and public byte readback must be repeated. The old tag and assets remain preserved.

The prior correction snapshot is retained in [`RELEASE_NOTES_v1.0.0_CORRECTION_PRE-2026-11-29-POSTFIX.md`](RELEASE_NOTES_v1.0.0_CORRECTION_PRE-2026-11-29-POSTFIX.md).

Latest repository readback: Kit main `d709a38…` has no open PR; first-paper PR #6 is conflicting with 7/7 checks passing and PR #3 has 6/6 failed checks; robustness-eval PR #12 has 17/17 checks passing but review is required, #11 has 18/18 passing but review is required, and #1 has 18/18 passing but is behind main and requires review. These are not Kit release evidence. Same-owner activity is not counted as independent review.
