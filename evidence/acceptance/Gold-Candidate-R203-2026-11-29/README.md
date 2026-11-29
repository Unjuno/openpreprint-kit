# Gold Candidate R203 verification record

Candidate ZIP: `outputs/Gold-Candidate-2026-11-29-R203-technical-audit-main-4442d40.zip` (operator workspace; not uploaded as a GitHub Release asset).

SHA-256: `e61d7e66e856bc183c3d177bbf79f42791962b4606c8689a8401ea51b0e4625d`.

Independent PowerShell `Get-FileHash -Algorithm SHA256` readback: recorded below in `verification.json`; sidecar matched the same digest. Python offline validation reported 336 ZIP members, 335 SHA256SUMS entries (correctly excluding SHA256SUMS itself), all listed file digests matched after extraction, CRC passed, and all 333 manifest input digests matched. No prior R200-R202 candidate was overwritten.

The candidate records fixed Kit main `4442d403fcc00a72c08534ca1b69451cd28cea71`, G0-G5 PARTIAL, G6-G7 BLOCKED, independence UNPROVEN, and NO-GO for reusing the occupied immutable v1.0.0.
