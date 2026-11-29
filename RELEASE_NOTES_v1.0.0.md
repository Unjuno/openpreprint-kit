# OpenPreprint Kit software v1.0.0

This is the technically accepted software-source release of OpenPreprint Kit. Its Git tag identifies the exact source commit. The attached ZIP is built with `git archive`; `software-manifest.json`, `SHA256SUMS`, and the RFC 3161 timestamp sidecars identify and protect the source distribution.

This is a software release, separate from the immutable preprint Releases in `openpreprint-kit-paper` and `openpreprint-kit-robustness-eval`. Verify the GitHub release attestation with `gh release verify v1.0.0 --repo Unjuno/openpreprint-kit`, compare the downloaded software bundle with `SHA256SUMS`, and use an independently selected timestamp trust policy with `scripts/software_release.py verify`.

This Release records technical software acceptance only. It does not assert that the G0–G7 operational or scholarly assurance gates are all PASS. It is not an independent academic peer review, external security audit, proof of author identity, scientific correctness certification, or long-term preservation guarantee. The actual G0–G7 states and remaining risks are recorded in `docs/RELEASE_READINESS.md`.
