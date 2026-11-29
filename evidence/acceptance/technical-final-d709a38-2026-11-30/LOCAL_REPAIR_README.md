# Local repair verification — 2026-11-30

**Scope:** Windows local tests for the unmerged Kit repair branch based on `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`. This is development evidence. It is not final release acceptance, hosted CI, an independent review, or an external audit.

Environment: Windows 11 Home build 26300, CPython 3.12.10, OpenSSL 3.5.6.

## Current-tree focused regression results

- `tests/test_first_paper_publish.py`: 17 run, 16 passed, 1 symlink-privilege skip, 0 failures/errors. The passing set includes a Windows junction replacement between directory enumeration and secure byte reading; the outside sentinel was not copied. It also confirms staged first-paper metadata is checked against the approved author/license/version.
- `tests/test_publish_manuscript_preflight.py`: 4/4 passed, including metadata replacement rejection after initial validation.
- `git diff --check`: PASS on the current worktree.

Logs and SHA-256 pins are recorded in `local-repair-evidence.json`.

## Full work-in-progress suite

The full Windows run completed **480 total / 459 pass / 21 skip / 0 fail / 0 error**. The exact 21 skip test names and explanations are in the JSON ledger. That test run began before the final aggregate size cap, bounded generic metadata read, and last first-paper staged-metadata regression were added. Therefore the full-suite count is retained as an honest intermediate snapshot; the affected final-tree publisher suites above were rerun after those changes. This local result is not a substitute for exact-head GitHub Actions on Windows, Linux, macOS, Python 3.10 and 3.12.

The 21 skips are environment-specific: POSIX shell/permission tests are not applicable on Windows, and symlink tests requiring Windows symlink privilege could not run under this local token. The corresponding platform-specific suites remain required in their applicable CI environments.

## Changes exercised

1. Windows observation signing now checks the key's SID-based DACL and protected parent directory before OpenSSL reads the key. Broad `BUILTIN\Users` read access is rejected; a safe protected DACL remains a positive control.
2. Manuscript staging reopens bounded bytes through `safe_read_bytes` and rejects link/reparse races. Tree copies share aggregate file-count and byte limits.
3. Generic publication refuses a preprint metadata change between validation and staging.
4. Release PDF validation now hashes and parses the same bounded byte snapshot before placing it in the bundle.

## Next proof boundary

The patch still needs a PR, required hosted checks on its exact head, post-merge required checks on the final main SHA, and an exact-SHA candidate build plus fresh-runner offline verification. The previous candidate run 46296817234 and its TSA artifact target the old `d709a38` source and do not verify these repairs.
