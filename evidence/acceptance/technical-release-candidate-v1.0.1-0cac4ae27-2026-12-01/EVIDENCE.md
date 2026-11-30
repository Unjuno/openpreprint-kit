# Exact-main technical evidence index (2026-12-01)

Kit source SHA: `0cac4ae27ba244bf48cc8de930d6ecd4554c33b2`. This directory contains the raw hosted logs and machine-readable reports for the unpublished `v1.0.1`-labelled candidate. `EVIDENCE-SHA256SUMS` covers every file in this directory except itself.

## GitHub Actions runs

- Main validation: [46468972543](https://github.com/Unjuno/openpreprint-kit/actions/runs/46468972543).
- Main quality, Windows/macOS regression, and audit: [46468972722](https://github.com/Unjuno/openpreprint-kit/actions/runs/46468972722).
- Main CodeQL: [46468972508](https://github.com/Unjuno/openpreprint-kit/actions/runs/46468972508).
- Main Lean: [46468973471](https://github.com/Unjuno/openpreprint-kit/actions/runs/46468973471).
- Software candidate build and fresh offline verification: [46470501523](https://github.com/Unjuno/openpreprint-kit/actions/runs/46470501523), publication disabled.
- First-paper local self-application: [46471962062](https://github.com/Unjuno/openpreprint-kit/actions/runs/46471962062), no Release.
- First-paper RFC 3161 timestamp and separate runner verification: [46472012648](https://github.com/Unjuno/openpreprint-kit/actions/runs/46472012648), no Release.

## Contents

- `main-ci-logs/`: original logs downloaded from the exact-main validation, quality, CodeQL and Lean runs.
- `software-release-tests.txt`: full 483-test candidate job output; 473 passed, 10 platform-inapplicable Windows-only tests skipped, 0 failures and 0 errors.
- `software-candidate-verification.json`, `offline-verification.json`: candidate and fresh-runner reports. Both bind archive SHA-256 `5f360ad0f531048244d437368223b198e1fe87e99647a680806d1f2f8f1ee383` and manifest SHA-256 `f3d489eb0003af0ca44ba3dc5270c8e1dad837334b5f3cc60bd1226cdf02257c`.
- `candidate-assets/`: detached release note, checksums, manifest, RFC 3161 request/response, and the pinned CA, CRL and trust policy. The 26,635,675-byte source ZIP is stored in the local Gold Candidate package, not duplicated in the Git evidence tree; its hash is recorded above and in the manifest.
- `self-application/`: exact-main self-application report and test output. It reports local-only scope, four negative cases rejected, no independent witness, no timestamp, and no Release.
- `paper-timestamp/`: timestamp and fresh-runner reports for the approved manuscript. They explicitly do not prove authorship, public availability, independent operator, or long-term retention.

The Actions artifacts expire after their configured 14-day retention. Committing these downloaded logs preserves the evidence in this repository; it does not create independent custody or a permanent external archive.
