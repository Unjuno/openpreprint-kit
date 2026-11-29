# Technical candidate evidence — Kit `d709a38`

Readback date: 2026-11-30 JST. Target: `Unjuno/openpreprint-kit` main commit `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`.

This record is for a **candidate-only** run. It does not claim a new public Kit Release. The `publish` input was `false`, and the publish job was skipped.

## Exact-main CI and test results

All nine expected checks on `d709a38b83827ee0a7bf56a53c114cfe0326b9ea` succeeded: validate 3.10/3.12, audit, Lean, Windows 3.10/3.12, macOS 3.10/3.12, and CodeQL Python. Run IDs and per-run test counts are in `candidate-evidence.json`. Every matrix row ran 473 tests, with zero failures and zero errors.

| Runner | Python | Passed | Skipped | Why those tests skip |
|---|---:|---:|---:|---|
| Ubuntu validate | 3.12 | 464 | 9 | The 9 Windows-only cases below. |
| Ubuntu validate | 3.10 | 457 | 16 | 9 Windows-only plus 7 Hypothesis property tests; Hypothesis is an optional test-only dependency installed in 3.12 jobs. |
| Ubuntu audit | 3.12 | 464 | 9 | The 9 Windows-only cases below. |
| macOS 15 | 3.12 | 464 | 9 | The 9 Windows-only cases below. |
| macOS 15 | 3.10 | 457 | 16 | 9 Windows-only plus 7 Hypothesis property tests. |
| Windows Server 2025 | 3.12 | 463 | 10 | 6 POSIX launcher/shell cases and 4 POSIX private-key mode/collision cases. |
| Windows Server 2025 | 3.10 | 456 | 17 | 6 POSIX launcher/shell, 4 POSIX private-key mode/collision, and 7 Hypothesis property cases. |

The Windows-only cases are:

- `test_inherited_broad_read_ace_is_rejected_before_key_creation`
- `test_localized_group_display_names_cannot_bypass_wide_read_sid`
- `test_unknown_trustee_sid_is_rejected_before_key_creation`
- `test_windows_create_collision_preserves_competing_key`
- `test_windows_verify_rejects_key_directory_with_broad_read_sid`
- `test_windows_verify_rejects_key_with_broad_read_sid`
- `test_safe_read_rejects_ancestor_junction`
- `test_win32_api_declares_pointer_safe_signatures`
- `test_win32_missing_file_reports_open_failure_not_containment`

These execute in the Windows matrix. The POSIX-only cases are `test_wrong_preview_pdf_is_rejected_before_authentication`, the five `test_first_paper_launcher` shell integration/syntax tests, and `test_failed_exclusive_key_create_preserves_competing_key`, `test_posix_key_directory_with_broad_write_is_rejected_before_creation`, `test_posix_verify_rejects_key_directory_after_permissions_widen`, and `test_verify_rejects_key_with_broad_read_permissions`. These run in POSIX jobs.

The seven Python 3.10 Hypothesis skips are `test_unique_object_rejects_any_duplicate_key`, `test_receipt_digest_binds_data_and_signature`, `test_repository_validation_properties`, `test_safe_https_properties`, `test_preflight_matches_state_model`, `test_bibtex_normalization_is_idempotent`, and `test_hex_sha256_pattern_is_exact`. They run when the optional Hypothesis test dependency is installed in the Python 3.12 matrix.

## Candidate bundle

Actions run [46296817234](https://github.com/Unjuno/openpreprint-kit/actions/runs/46296817234) succeeded on the fixed main SHA with `release_version=v1.0.1`, `publish=false`. The candidate job produced a six-asset software bundle; a fresh Ubuntu runner verified it with network proxies disabled and restored the source ZIP. The workflow artifacts are retained for 14 days, expiring 2026-12-13.

| Asset | SHA-256 |
|---|---|
| `openpreprint-kit-v1.0.1-source.zip` | `ff7cfd6f31d54039b206ca378055e18a167e16bc8860de44a5b2ba586b883176` |
| `RELEASE_NOTES_v1.0.1.md` | `9828592ed2d5be99d7164bacbd97a79c7e929ba95de7912326eef797dc433013` |
| `software-manifest.json` | `5a80b35d21906e17f0013b4bf7d0de14d8f808dbb44a159a4447dc728ef91ac8` |
| `SHA256SUMS` | `ab23ba222fa5225cb05069c879f00b9d43efb7134a7176bd1173deb2dc2e7d10` |
| `timestamp.tsq` | `83b85615b8adcdb37afda4bd21efaf100be9d3433c5f20efa24a4062d94e8d3a` |
| `timestamp.tsr` | `847437f4c8c8ad9bb2881870330dd692fe21519e30e8e804378ba2e89d831218` |

The signed RFC 3161 token verifies against the supplied pinned CA and current full-chain CRL, with policy OID `1.2.3.4.1`, at TSA time `2026-11-29T18:44:52Z`. Authorship and public availability are explicitly **not proven** by this timestamp. Fresh-runner offline verification passed; ZIP CRC passed (536 members), and 466 source files were restored.

Local Windows 11 Home build 26300 / CPython 3.12.10 / OpenSSL 3.5.6 readback also passed after adding the already-installed Git for Windows OpenSSL directory to the process PATH. `test_timestamp.py` passed 26/26. `test_private_seal.py` passed 11/11 Windows-applicable tests; 4 POSIX-only cases skipped, with 0 failures/errors. The initial local attempt without OpenSSL on PATH failed with `WinError 2`; that environmental failure is preserved in `offline-verify-no-openssl.log`, and the corrected run is preserved separately. This is one PC, not an independent physical environment.

Raw logs and verifier JSON are next to this README. Their SHA-256 values are in `SHA256SUMS`.

## Existing immutable `v1.0.0`

The Kit already has immutable public Release `v1.0.0`, Release ID `462307265`, targeting `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`, rather than current main. `gh release verify` passed. All six assets were downloaded over public URLs without an Authorization header and matched their API SHA-256 digests and sizes. The current verifier also accepted that release's manifest, archive, `SHA256SUMS`, RFC 3161 response and trust policy. Its source is older than current main and contains the previously identified MEDIUM private-key cleanup race. The immutable Release is preserved unchanged.

`v1.0.1` was used solely as an unused candidate version; this run did not create its tag or publish a Release. Final version selection and publication remain subject to the exact-version approval and all technical gates. Formal G0–G7 criteria and ledger state are unchanged.
