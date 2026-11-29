# WSL POSIX private-key regression evidence

- Source commit tested: `1387510d0689efd6aa21a6b5422323c83a09fc84` (PR #83 current head at this run).
- Runtime: Ubuntu 24.04.4 under WSL2 on the same physical Windows PC; Python 3.12.3; OpenSSL 3.0.13. The checkout and venv were on WSL ext4 under `/tmp`, so POSIX chmod/owner semantics were exercised rather than inferred from NTFS.
- Command: `python -m unittest discover -s tests -p test_private_seal.py -v` using an isolated venv with hash-locked dependencies.
- Result: 13 tests, 8 passed, 5 skipped, 0 failures/errors; exit code 0. The 5 skips are Windows-only ACL tests, which were exercised in the Windows suite.
- Raw log: [`private-seal-wsl.log`](private-seal-wsl.log), SHA-256 `401f99c755fdc24f20d8d05627385840a5dbab05109368e61f9b66438eae708c`.
- This WSL result is a distinct Linux runtime/filesystem check, **not an independent physical environment or auditor**. Hosted GitHub Linux/macOS checks remain authoritative for the full matrix.
