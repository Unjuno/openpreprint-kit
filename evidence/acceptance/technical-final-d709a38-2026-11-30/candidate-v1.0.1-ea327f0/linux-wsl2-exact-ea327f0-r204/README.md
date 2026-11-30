# Linux/WSL exact-source verification evidence (R204)

Source commit: `ea327f0e03f0482a12e2c88dc4199c8cb9ced143`
Verification machine: Windows host with Ubuntu 24.04.4 LTS under WSL2 (same physical PC; not independent physical environment).
Python: 3.10.19 and 3.12.3. OpenSSL: 3.0.13. Lean: 4.35.0.
The passing full-suite runs used a clean exact Git clone and locked dependencies. Raw text logs below are preserved under `raw-logs/` and hashed in `SHA256SUMS`.

## Test results

- Python 3.10: 482 total; 463 passed, 19 skipped, 0 failed, 0 errors. Raw log: `raw-logs/opk-ea327f0-exact-py310.txt` (SHA-256 `d6015df958b2fc3196f083182f45b1b54fc5cae899bc57c674578037ff8227d0`). Skip breakdown: 2 optional external citation-validator tests; 7 optional Hypothesis property tests (Hypothesis is not included in the Python 3.10 optional dependency lock); 10 Windows-only ACL/Win32/junction tests.
- Python 3.12: 482 total; 470 passed, 12 skipped, 0 failed, 0 errors. Raw log: `raw-logs/opk-ea327f0-exact-py312.txt` (SHA-256 `7a4db4d12eb16c724a444641e8835ac1a207532a079345b764bf4d65c2b9d0e3`). Skip breakdown: 2 optional external citation-validator tests and 10 Windows-only tests; Hypothesis properties ran.

## Lean/formal checks

Lean 4.35.0 successfully built `OpenPreprintFormal` and `GeneratedVectors`; `lake env lean ModelEval.lean` succeeded; generated vectors produced no diff; differential check matched 33/33 cases. Raw logs are included below.

## Diagnostics retained

- `raw-logs/opk-ea327f0-py312-full.txt` is a different run against a Windows archive-derived tree. It had 2 failures because the launcher copy contained CRLF. It is not counted as the passing exact-clone run.
- `raw-logs/opk-ea327f0-full-exact-wsl-r205.txt` is a later clean-clone diagnostic started without the locked dependencies; it stopped at 204 discovered tests with 6 failures, 32 errors and 8 skips. The errors include absent optional/runtime dependencies, so this is not a valid full-suite result. The correct locked-dependency runs are the two logs explicitly labeled `exact-py310` and `exact-py312` above.
- The shell launcher declares Bash (`#!/usr/bin/env bash`), but `test_default_is_offline_plan` invokes it via `sh`. A focused execution of the five launcher tests using the declared Bash interpreter passed 5/5; this is a diagnostic and does not replace the unmodified full-suite result. Full-suite logs were obtained through the project workflow and retained separately.

This evidence covers local checks only. It does not establish hosted GitHub Actions at this candidate SHA, macOS execution, independent audit, or release/attestation verification.
