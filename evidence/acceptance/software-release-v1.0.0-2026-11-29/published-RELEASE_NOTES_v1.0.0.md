# OpenPreprint Kit software v1.0.0

These are the prepared notes for the planned software-source release. A committed copy of this file is not an issued Release. It may be published only after T1–T7 pass on the exact source SHA and all required checks and approvals are recorded. When issued, the Git tag identifies that exact source commit; the attached ZIP is built with `git archive`; `software-manifest.json`, `SHA256SUMS`, and RFC 3161 sidecars identify and protect the source distribution.

This is a software release, separate from the immutable preprint Releases in `openpreprint-kit-paper` and `openpreprint-kit-robustness-eval`. Verify the GitHub release attestation with `gh release verify v1.0.0 --repo Unjuno/openpreprint-kit`, compare the downloaded software bundle with `SHA256SUMS`, and use an independently selected timestamp trust policy with `scripts/software_release.py verify`.

An issued Release records technical software acceptance only. It does not assert that the G0–G7 operational or scholarly assurance gates are all PASS. It is not an independent academic peer review, external security audit, proof of author identity, scientific correctness certification, or long-term preservation guarantee. The actual G0–G7 states and remaining risks are recorded in `docs/RELEASE_READINESS.md`.
