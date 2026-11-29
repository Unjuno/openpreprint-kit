# OpenPreprint Kit software {{VERSION}}

This immutable software Release identifies the exact source commit recorded in `software-manifest.json`. The attached ZIP was built from that commit with `git archive`. `SHA256SUMS` and the RFC 3161 sidecars identify and protect this source distribution.

This is a software release, separate from the immutable preprint Releases in `openpreprint-kit-paper` and `openpreprint-kit-robustness-eval`. Verify the GitHub release attestation with `gh release verify {{VERSION}} --repo Unjuno/openpreprint-kit`, compare the downloaded software bundle with `SHA256SUMS`, and verify the timestamp with the versioned notes and an independently selected trust policy.

This Release records technical software acceptance for its exact source and assets. It does not assert that the G0–G7 operational or scholarly assurance gates are all PASS. It is not an independent academic peer review, external security audit, proof of author identity, scientific correctness certification, or long-term preservation guarantee. The actual G0–G7 states and remaining risks are recorded in `docs/RELEASE_READINESS.md`.
