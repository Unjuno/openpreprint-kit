# Noncanonical Windows test environment diagnostic

- Candidate code was unchanged from the later passing r2 run (`5b0e4a8`).
- Command mistakenly used the global interpreter instead of the repository's isolated locked venv.
- Environment readback: CPython 3.12.10, `bibtexparser 1.4.3` (the lock requires 2.1.0), and no OpenSSL CLI on `PATH`.
- Raw log: [`noncanonical-global-python-run.log`](noncanonical-global-python-run.log), SHA-256 `c706b577e889c59d0ecd5454a5a3bb7cd9b422c98a0095500b3706eae7a570db`.
- Result: 296 tests executed, 4 failures, 13 errors, 16 skips. Citation tests failed because the global parser lacks the locked `parse_string` API; crypto fixture setup failed because the OpenSSL CLI was absent. This was a noncanonical, misconfigured local environment and is preserved as a diagnostic, not as product PASS/FAIL evidence.
- Recovery: reran the complete suite with the locked `.venv-technical-20261129` and Git for Windows OpenSSL 3.5.6. See [`windows-full-suite-2026-11-29-r2`](../windows-full-suite-2026-11-29-r2/README.md): 464 total, 445 pass, 19 environmental skips, 0 failures/errors.
