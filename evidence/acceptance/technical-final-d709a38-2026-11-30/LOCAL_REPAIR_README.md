# Local repair verification — 2026-11-30

**Scope:** Windows local tests for the unmerged Kit repair branch based on `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`. This is development evidence. It is not final release acceptance, hosted CI, an independent review, or an external audit.

Environment: Windows 11 Home build 26300, CPython 3.12.10, OpenSSL 3.5.6.

## Current-tree focused regression results

- `tests/test_first_paper_publish.py`: 17 run, 16 passed, 1 symlink-privilege skip, 0 failures/errors. The passing set includes a Windows junction replacement between directory enumeration and secure byte reading; the outside sentinel was not copied. It also confirms staged first-paper metadata is checked against the approved author/license/version.
- `tests/test_publish_manuscript_preflight.py`: 4/4 passed, including metadata replacement rejection after initial validation.
- `git diff --check`: PASS on the current worktree.

Logs and SHA-256 pins are recorded in `local-repair-evidence.json`.
Copyable Issue #5 update text is in `ISSUE_5_COMMENT_DRAFT.md`; it was prepared locally but not posted because the sidebar account is read-only for this repository and the owner forbids use of `Unjuno` credentials.

## Full local Windows suite

Tested source commit: `2923c554e4d456da9828cf3de11fd859a2710de6`, based on `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`. The final full Windows run completed **482 total / 461 pass / 21 skip / 0 fail / 0 error**. The raw log is `windows-full-suite-final-2026-11-30.log`; SHA-256: `c7f51e6bbf289b36758b4e52aaaac71c9a1473a52f1d7ce4c2a8a182ae378884`. The exact 21 skip test names and explanations are also included in `local-repair-evidence.json`.

A prior final-tree attempt reported 7 failures/errors. Those raw results remain in `windows-full-suite-final-885820d-locked.log`; the fixes were rerun in the clean final suite. The prior no-lock environment failure and 481-test pre-final run are preserved as intermediate evidence. This Windows 11 result is not a substitute for exact-head GitHub Actions on Windows Server, Linux, macOS, Python 3.10 and 3.12.

The 21 skips are environment-specific: POSIX shell/permission tests are not applicable on Windows, and symlink tests requiring Windows symlink privilege could not run under this local token. The corresponding platform-specific suites remain required in their applicable CI environments.

## Changes exercised

1. Windows observation signing now checks the key's SID-based DACL and protected parent directory before OpenSSL reads the key. Broad `BUILTIN\Users` read access is rejected; a safe protected DACL remains a positive control.
2. Manuscript staging reopens bounded bytes through `safe_read_bytes` and rejects link/reparse races. Tree copies share aggregate file-count and byte limits.
3. Generic publication refuses a preprint metadata change between validation and staging.
4. Release PDF validation, first-paper self-application, and publisher staging now parse and stage the same bounded byte snapshot. The report hashes the bytes actually staged, and generic publication verifies the staged bytes against the owner-retained fingerprint.

## Local technical candidate (not published)

Source commit `3ccf5efeb890da6935801305da82f683a142b4fe` was packaged as a local-only `v1.0.1` candidate because the immutable `v1.0.0` tag is already attached to older source. The candidate bundle verified with the pinned TSA CA and signed current CRL. TSA statement time: `2026-11-29T21:12:10Z`; RFC 3161 accuracy remains unknown, and authorship/public availability are not proven. Archive SHA-256 `532da8e189610df070d9b29968beb96bf731d33ff248023bba921a7f5200803e`; manifest SHA-256 `9cc4937a6d4c8ddc069ebbe0d18bbe7631816983fd8ee38c787255833adddcc5`. With proxy variables removed, local verification passed and the source ZIP restored to a temporary directory with CRC and required-file checks (566 members). The bundle was not uploaded, tagged, or published; this version is not approved for release. GitHub attestation and anonymous readback were not performed.

## Next proof boundary

The patch still needs a PR, required hosted checks on its exact head, post-merge required checks on the final main SHA, and an exact-SHA candidate build plus fresh-runner offline verification. The previous candidate run 46296817234 and its TSA artifact target the old `d709a38` source and do not verify these repairs.
