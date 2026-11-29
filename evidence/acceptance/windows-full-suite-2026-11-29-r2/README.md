# Windows full-suite evidence (candidate r2)

- Candidate source commit: `5b0e4a87836a9a249e1b6cb4be909785aed5d3a2`.
- Host: Microsoft Windows 11 Home, build 26300.
- Runtime: CPython 3.12.10 in `.venv-technical-20261129`; locked runtime/build/Hypothesis requirements installed. OpenSSL CLI 3.5.6 from Git for Windows was added to `PATH` for this process.
- Command: `python -m unittest discover -s tests -v` (run with the locked venv interpreter).
- Result: 464 tests; 445 passed, 19 skipped, 0 failed, 0 errors; process exit code 0; elapsed 753.613 seconds.
- Raw log: [`windows-full-suite.log`](windows-full-suite.log), SHA-256 `ef63e38fcd11716de6e3d5d5a7914f019f6edc8d97eb91338902602bb80c6c54`.

## Skip inventory

Every skip below is environmental and is **not** counted as a pass.

- Windows symlink privilege unavailable (10): `test_bibtex_symlink_is_rejected`; `test_audit_rejects_symlink`; `test_pdf_symlink_rejected`; `test_symlinked_target_does_not_escape_or_get_overwritten`; `test_symlink_pdf_is_refused`; `test_symlink_is_rejected` (release); `test_unknown_files_and_links_rejected`; `test_safe_read_rejects_leaf_symlink`; `test_symlinked_dataset_is_rejected`; `test_symlink_evidence_is_rejected`. These are applicable to a runner with symlink creation privileges; hosted Windows CI must provide that evidence.
- POSIX shell launcher integration (6): `test_wrong_preview_pdf_is_rejected_before_authentication`; `test_auth_failure_does_not_start_work`; `test_default_is_offline_plan`; `test_fixed_inputs_and_trust_are_explicit`; `test_shell_syntax`; `test_unknown_flag_rejected`. Run in Linux/macOS CI.
- POSIX private-key directory/key mode (3): `test_posix_key_directory_with_broad_write_is_rejected_before_creation`; `test_posix_verify_rejects_key_directory_after_permissions_widen`; `test_verify_rejects_key_with_broad_read_permissions`. Run in Linux/macOS CI.

The run validates only this Windows host/interpreter. It does not substitute for the required hosted Windows/macOS/Linux Python 3.10/3.12 matrix or exact-main validation.
