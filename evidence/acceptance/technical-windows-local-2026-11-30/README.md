# Windows local full-suite evidence — 2026-11-30

This is a local execution on the current physical PC, Windows 11, CPython 3.12.10, with dependencies installed from the repository's hash-locked build, runtime, and Hypothesis requirement files in a dedicated venv. OpenSSL 3.5.6 was supplied from the existing Git for Windows installation through a process-local PATH. No repository or system setting was changed.

The suite ran against Kit main `5f58457d4f2e058d740b5a1c05a535d08ab78441` plus the uncommitted, unmerged software-release workflow/version-input patch. The log predates the final step-order assertion added to `tests/test_software_release.py`; the focused 14-test `tests.test_software_release` suite was rerun after that final adjustment and passed 14/14.

Result: 473 tests, 453 passed, 20 skipped, 0 failed, 0 errors. The raw output is `windows-fullsuite.txt`, SHA-256 `809d88f7b94118d5560d1158be6fc65a2c50d02f4f3424c6aeed46e7824c61bb`.

All 20 skips are explicit in the raw log:

- 6 POSIX shell-launcher cases (`test_wrong_preview_pdf_is_rejected_before_authentication` plus five `test_first_paper_launcher` cases).
- 4 POSIX private-key directory/exclusive-create checks (`test_failed_exclusive_key_create_preserves_competing_key`, `test_posix_key_directory_with_broad_write_is_rejected_before_creation`, `test_posix_verify_rejects_key_directory_after_permissions_widen`, `test_verify_rejects_key_with_broad_read_permissions`).
- 8 symlink checks skipped because Windows symlink privilege was unavailable (citation validation, custody, first-paper publish/self-application, release bundle, renewal, research package).
- 2 Windows symlink-specific research tests skipped because `OPK_WINDOWS_SYMLINK_TESTS` was not enabled on a runner with symlink privilege.

The aggregate category count is 6 POSIX shell + 4 POSIX private-seal + 8 unavailable-symlink-privilege + 2 opt-in Windows symlink = 20. Applicable SID/DACL, localized trustee, broad inherited read ACE rejection, safe Windows ACL, and other Windows native tests ran in this Windows environment. This same-PC run is not a separate physical environment or independent audit.

This run predates the PR and is supplemental local evidence. Exact-main hosted CI for main `5f58457…` separately passed required checks 9/9; its matrix jobs reported 471 tests each with no failures/errors and per-runner platform skips. Do not aggregate the local result with hosted counts.
