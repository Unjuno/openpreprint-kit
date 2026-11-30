# Linux/WSL exact-source verification evidence (R204)

Source commit: `ea327f0e03f0482a12e2c88dc4199c8cb9ced143`
Verification machine: Windows host with Ubuntu 24.04.4 LTS under WSL2 (same physical PC; not independent physical environment).
Python: 3.10.19 and 3.12.3. OpenSSL: 3.0.13. Lean: 4.35.0.
The passing full-suite runs used a clean exact Git clone and locked dependencies. Raw text logs below are preserved under `raw-logs/` and hashed in `SHA256SUMS`.

## Test results

- Python 3.10: 482 total; 463 passed, 19 skipped, 0 failed, 0 errors. Raw log: `raw-logs/opk-ea327f0-exact-py310.txt` (SHA-256 `d6015df958b2fc3196f083182f45b1b54fc5cae899bc57c674578037ff8227d0`). Skip breakdown: 2 optional external citation-validator tests; 7 optional Hypothesis property tests (Hypothesis is not included in the Python 3.10 optional dependency lock); 10 Windows-only ACL/Win32/junction tests.
- Python 3.12: 482 total; 470 passed, 12 skipped, 0 failed, 0 errors. Raw log: `raw-logs/opk-ea327f0-exact-py312.txt` (SHA-256 `7a4db4d12eb16c724a444641e8835ac1a207532a079345b764bf4d65c2b9d0e3`). Skip breakdown: 2 optional external citation-validator tests and 10 Windows-only tests; Hypothesis properties ran. This full run predates the launcher-test-only adjustment below.

- Python 3.10 full rerun on the `ea327f0` clone with the POSIX launcher skip correction: 482 total; 463 passed, 19 skipped, 0 failed, 0 errors. Raw log: `raw-logs/opk-ea327f0-fixed-py310-wsl-r211.txt` (SHA-256 `4cbc29a1eb2a9fc92bbeac7337a0b85808e8b13d1aa935436fed5ef4bc9a1ba0`). Skips: 2 citation-validator, 7 optional Hypothesis, 10 Windows-only.

- Python 3.12 full rerun on the `ea327f0` clone with the POSIX launcher skip correction: 482 total; 470 passed, 12 skipped, 0 failed, 0 errors. Raw log: `raw-logs/opk-ea327f0-fixed-py312-wsl-r212.txt` (SHA-256 `c048c26f4090dc6bd2bf825a8ec1dffd39dea73d1251623d729aa1433745d72e`). Skips: 2 citation-validator and 10 Windows-only; Hypothesis properties ran.

- Windows R209 is retained as a historical run: 482 total; 461 passed, 21 skipped, 0 failed, 0 errors. Its class-level POSIX guard skipped one portable source-inspection test.
- Windows 11 Home build 26300 / repository `.venv` CPython 3.12.10 / OpenSSL 3.5.6, R215: 482 total; 462 passed, 20 skipped, 0 failed, 0 errors. Raw log: `raw-logs/windows-full-suite-r215.txt` (SHA-256 `631d83640ff5576e9106edde3f3ce479916f5aa0b1d1b0a4b70616093d90a1b3`); environment record: `raw-logs/windows-environment-r215.txt` (SHA-256 `6a84dfcd5cc878a457afbb7c07ad732becbe15cba1d365ecfa37d317c39dcbaf`). Skip breakdown: 10 POSIX-only tests and 10 symlink tests requiring Windows symlink privilege. Windows ACL tests ran, including broad/inherited SID rejection, localized display-name-resistant rejection, unknown SID rejection, and safe key creation.
- Windows R214 is an invalid-environment diagnostic, not product acceptance evidence: it used global CPython 3.12.10 with `bibtexparser 1.4.3`, while `requirements.lock` requires 2.1.0. Eight failures and eight errors cascaded from `bibtexparser.parse_string` being absent. Raw log: `raw-logs/windows-full-suite-r214-invalid-global-deps.txt` (SHA-256 `82d92c0cc4d8496b547b7654e9b84571247da83d20e58ff8a8f3756f824a6155`). R215 used the repository lock-derived venv; `pip check` reported no broken requirements.

## Launcher portability regression

`test_first_paper_launcher.py` contains four Bash integration tests that invoke `/bin/bash`; those four alone carry `skipUnless(os.name == "posix")`. The fifth test inspects fixed source inputs and trust pins, so it runs on Windows. WSL focused run passed 5/5; Windows focused R213 and full R215 each passed the portable assertion and skipped the four Bash tests. Full WSL 3.10/3.12 suites R211/R212 are retained above. Narrowing the decorator from class-level to four methods does not alter POSIX test execution.

## Lean/formal checks

Lean 4.35.0 successfully built `OpenPreprintFormal` and `GeneratedVectors`; `lake env lean ModelEval.lean` succeeded; generated vectors produced no diff; differential check matched 33/33 cases. Raw logs are included below.

## Diagnostics retained

- `raw-logs/opk-ea327f0-py312-full.txt` is a separate temporary-copy diagnostic. It had 2 launcher failures with CRLF line endings; the origin of that copy was not established. It is not counted as the passing exact-clone runs.
- `raw-logs/opk-ea327f0-full-exact-wsl-r205.txt` is a later clean-clone diagnostic started without the locked dependencies; it stopped at 204 discovered tests with 6 failures, 32 errors and 8 skips. The errors include absent optional/runtime dependencies, so this is not a valid full-suite result. The correct locked-dependency runs are the two logs explicitly labeled `exact-py310` and `exact-py312` above.
- The shell launcher declares Bash (`#!/usr/bin/env bash`), and its four integration tests invoke `/bin/bash`. Their POSIX-only skips are now attached only to those four methods; the source-input inspection test remains active on Windows. Focused and full-suite logs above show the relevant platform results.

This evidence covers local checks only. It does not establish hosted GitHub Actions at this candidate SHA, macOS execution, independent audit, or release/attestation verification.
