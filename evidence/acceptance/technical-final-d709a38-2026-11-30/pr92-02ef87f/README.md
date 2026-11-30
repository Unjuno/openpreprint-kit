# PR #92 exact-head regression evidence

Readback: 2026-11-30 UTC  
Repository: `Unjuno/openpreprint-kit`  
Base main: `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`  
PR #92 head: `02ef87f630cfb56aa69dbd844c01f7cbe4460250`  
PR URL: <https://github.com/Unjuno/openpreprint-kit/pull/92>

## Reproduced security defect and repair

Before the follow-up, a repository-relative hard link could name an external private file. The Windows `safe_read_bytes` probe returned the external sentinel through an in-repository alias. POSIX `openat`/`O_NOFOLLOW` had the same hard-link property. The reader now checks the opened file's link count and rejects any file with more than one link: `GetFileInformationByHandle.nNumberOfLinks` on Windows and `fstat().st_nlink` on POSIX. The regression creates an outside file, hard-links it into the repository tree, and requires the safe reader to reject it before returning bytes.

The regression passed in the exact PR-head CI on Ubuntu/Linux Python 3.12, Windows Python 3.10/3.12, and macOS Python 3.10/3.12. It also passed in the local Windows targeted suite (7/7).

## Exact-head hosted test results

All PR-associated checks listed by `gh pr checks 92` passed on this exact head. The full regression suites reported:

| Runner | Tests | PASS | SKIP | FAIL | ERROR | Skip explanation |
|---|---:|---:|---:|---:|---:|---|
| Ubuntu, Python 3.12 (`audit`) | 483 | 473 | 10 | 0 | 0 | Windows ACL, Win32 handle, and junction-specific tests; exercised by Windows CI. |
| Windows, Python 3.10 | 483 | 466 | 17 | 0 | 0 | 10 POSIX-only tests; 7 Hypothesis property tests (test-only dependency not installed in the 3.10 job; run by the 3.12 jobs). |
| Windows, Python 3.12 | 483 | 473 | 10 | 0 | 0 | POSIX-only file-mode and shell-launcher tests; run on POSIX CI. |
| macOS, Python 3.10 | 483 | 466 | 17 | 0 | 0 | 10 Windows-specific ACL/Win32/junction tests; 7 Hypothesis property tests not installed in the 3.10 job. |
| macOS, Python 3.12 | 483 | 473 | 10 | 0 | 0 | Windows-specific ACL/Win32/junction tests; exercised by Windows CI. |

The Python 3.10 full-suite jobs skip only the 7 Hypothesis property tests because the workflow installs that test-only dependency in Python 3.12 jobs. The Python 3.12 suites run those cases. The required standalone validation matrix also passed on Python 3.10 and 3.12.

| Workflow evidence | Run |
|---|---|
| Quality and reproducible source (Linux, Windows, macOS) | <https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935827> |
| Validate preprint draft (Python 3.10/3.12) | <https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935523> |
| Lean formal proofs | <https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935536> |
| CodeQL Python | <https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935645> |
| First-paper self-application, no publication | <https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935655> |
| Read-only published-paper verification and fresh offline restore | <https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935488> |

The managed Codex Security diff scan was attempted after its setup validator confirmed the exact base/head worktree, but scan startup returned the service error that Review changes requires a non-bare Git worktree with a resolvable HEAD. No scan result or clean-scan claim is recorded. CodeQL and full human-readable CI logs remain available from the linked GitHub runs.

## Local Windows 11 supplemental run

Windows 11 Home build 26300, CPython 3.12.10, OpenSSL 3.5.6, Git `core.autocrlf=true`:

- Full suite with Git for Windows OpenSSL directory prepended to process `PATH`: 483 tests, 463 PASS, 20 SKIP, 0 FAIL, 0 ERROR. Log SHA-256: `42b6080b34a1fe64c327be9020d94a9812b12cc53c164979ecac877c915f61bc`.
- The 20 skips were 10 POSIX-only tests, 8 Windows symlink tests skipped because this local user lacked symlink privilege, and 2 opt-in Windows symlink tests requiring `OPK_WINDOWS_SYMLINK_TESTS` plus privilege. The Windows CI runners passed the required matrix; optional symlink cases are governed by the test opt-in contract.
- The immediately preceding setup diagnostic omitted OpenSSL from PATH and ended with 309 tests, 16 SKIP and 11 `setUpClass` ERRORs because OpenSSL could not be launched. It is excluded from acceptance and retained with SHA-256 `8a73eff9b08c5b6c85fc232689f8e15bf8ce83ccb1420462451826fd9ad5a893`.
- After the POSIX link-count check was added, the focused Windows regression file passed 7/7, including the hard-link alias rejection.

The local full-suite run preceded the final POSIX-only `st_nlink` change. Exact final code was subsequently covered by the hosted Linux, Windows, and macOS runs above. This PR remains open and has no submitted human review; no main merge or Release is implied by these test results.
