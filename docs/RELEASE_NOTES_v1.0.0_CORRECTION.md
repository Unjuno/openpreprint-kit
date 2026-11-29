# OpenPreprint Kit v1.0.0 — current technical status and correction

**Existing immutable Release:** published 2026-11-29T11:44:21Z; Release ID `462307265`; tag/source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`.
**Fixed current main:** `4442d403fcc00a72c08534ca1b69451cd28cea71`.

This repository note is an addendum. It does not replace or modify the immutable Release or its attached six assets. The attached `RELEASE_NOTES_v1.0.0.md` remains byte-for-byte as published (SHA-256 `fc5ad7bcedfdbb852c76073e385902c07708f8f97a8edc632ab39d6d0bd1c40e`) and contains stale pre-publication wording.

## What is verified

- GitHub reports `v1.0.0` as public and immutable. Release attestation verification passes, and all six attached asset digests match the anonymous downloads.
- The source ZIP SHA-256 is `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f`. RFC 3161 timestamp verification, release asset integrity and offline restore passed for this existing version under the recorded trust policy.
- A MEDIUM private-key cleanup race exists in that published source: if this invocation loses an exclusive-create race, its exception cleanup could unlink the competing invocation's newly created key. The release is immutable and has not been changed.
- PR #85 fixed ownership-aware cleanup and added collision regressions. PR #86 corrected CodeQL action refs. Fixed current main `4442d403…` has 9/9 required CI success and 466 test cases per matrix job, with zero failures/errors. Lean and all 33 Python/Lean differential vectors passed.
- Five paper Releases (paper v1/v2 and robustness-eval v1.0.0/v2.0.0/v2.0.1) passed read-only attestation, anonymous byte, citation, current-CRL RFC 3161 and fresh-runner offline restore in [run 46272231071](https://github.com/Unjuno/openpreprint-kit/actions/runs/46272231071). This run verifies paper Releases, not the Kit's current main distribution.

## Acceptance status

The existing immutable v1.0.0 does not represent current main and fails current technical acceptance. T1's race is fixed on main; T2 and T5 pass for the source candidate; T3 remains UNKNOWN because whole-repository security review is incomplete; T4 is partial because the cryptographically verified Kit distribution is the older source; T6 fails because the workflow hard-codes an already occupied version; T7 is partial because there is no distribution matching current main. Overall technical release status: **NO-GO for the requested v1.0.0 as a current-source release**.

No claim is made that G0–G7 are all PASS, that the software has undergone independent security review or academic peer review, or that long-term preservation is guaranteed. Their formal criteria and last recorded statuses remain unchanged. The evidence directory and [`TECHNICAL_ACCEPTANCE_FINAL.md`](TECHNICAL_ACCEPTANCE_FINAL.md) contain the current fixed-source results and residual risks.

## Version constraint

GitHub's immutable release and tag already occupy `v1.0.0`; the repository preflight rejects existing tags/releases. A repaired source cannot be issued under the same immutable tag. A future patch release requires the owner to choose and authorize a new version, after which candidate generation, TSA verification, fresh offline restore, final CI and public byte readback must be repeated. The old tag and assets remain preserved.

The prior correction snapshot is retained in [`RELEASE_NOTES_v1.0.0_CORRECTION_PRE-2026-11-29-POSTFIX.md`](RELEASE_NOTES_v1.0.0_CORRECTION_PRE-2026-11-29-POSTFIX.md).

The second-paper robustness-eval PR #12 has 17 successful checks and a local Windows full test run of 452/435 passed/17 skipped/0 failed/0 errors. The change remains open and requires review; it is not merged into the Kit or paper main. Same-owner local execution is not independent review.
