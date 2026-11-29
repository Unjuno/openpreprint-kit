# OpenPreprint Kit v1.0.0 — post-publication correction

**Published:** 2026-11-29 11:44:21 UTC  
**Source commit:** [`ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`](https://github.com/Unjuno/openpreprint-kit/commit/ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25)  
**Release ID:** `462307265`  
**Immutable:** yes

This note corrects the stale wording in the immutable attached `RELEASE_NOTES_v1.0.0.md` asset and records a newly discovered defect. Although the release assets, timestamp, attestation and anonymous readback were verified after publication, the initial publish workflow run ended in failure while GitHub's attestation was still propagating. A later source review found a MEDIUM race in private-key cleanup in the released source. Technical acceptance is therefore **NO-GO**. A follow-up fix is being validated separately and is not part of the immutable Release. Evidence and per-asset digests are recorded in [`TECHNICAL_ACCEPTANCE_FINAL.md`](TECHNICAL_ACCEPTANCE_FINAL.md) and [`software-release-v1.0.0-2026-11-29`](../evidence/acceptance/software-release-v1.0.0-2026-11-29/README.md).

## Source distribution

- Asset: `openpreprint-kit-v1.0.0-source.zip`
- SHA-256: `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f`
- Manifest SHA-256: `bd7d28627644c2650acdc08bd00af0fbcef4f7f8e160f609c4ab7a62e49cca8b`
- RFC 3161 timestamp status: `VERIFIED`; timestamp `2026-11-29T11:43:22Z`; accuracy unspecified.
- GitHub signed release attestation: verified; it covers the exact tag/source commit and all six published assets.
- All six public assets were downloaded anonymously and matched their SHA-256 digests.

## Correction to the attached notes asset

The immutable attached `RELEASE_NOTES_v1.0.0.md` asset was generated from a pre-publication template and incorrectly begins by saying the notes are prepared and no Release has been issued. That sentence is stale. The Release is published and immutable. This Release Notes field is the correction; the six attested assets and tag are unchanged. The evidence ledger preserves the original asset and its digest and records this correction.

## Scope and assurance limits

This correction does **not** modify the immutable Release or any asset. It does **not** assert that the existing `v1.0.0` meets T1–T7; T1 fails on the published source, T3 remains unknown pending a complete review, and T6/T7 are partial. It does **not** assert that G0–G7 are all PASS, or that independent academic review, external security audit, independent custody, proof of authorship, scientific correctness or long-term preservation guarantees are complete. See [`V1_ACCEPTANCE.md`](V1_ACCEPTANCE.md), [`RELEASE_READINESS.md`](RELEASE_READINESS.md) and [Issue #5](https://github.com/Unjuno/openpreprint-kit/issues/5).
