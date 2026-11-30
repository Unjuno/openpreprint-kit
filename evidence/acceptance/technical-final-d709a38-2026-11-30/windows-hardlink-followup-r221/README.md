# Windows hard-link boundary follow-up — R221

Run date: 2026-11-30 JST  
Repository: `Unjuno/openpreprint-kit`  
Base PR head: `0524cc46ac156384d8eb35686208230fd0b0574b`  
Working tree included the Windows hard-link guard and regression test; the later POSIX `st_nlink` guard was added after this full-suite run. The focused seven-test regression file was rerun after that cross-platform change and passed 7/7 on Windows. Exact-final-source CI on the updated PR head is still required.

## Environment and result

- Windows 11 Home, build 26300
- CPython 3.12.10 (`.venv`)
- OpenSSL 3.5.6
- Git `core.autocrlf=true`
- Command: `python -m unittest discover -s tests -v`, with `C:\Program Files\Git\usr\bin` prepended to the process `PATH`
- Full suite: 483 tests, 463 PASS, 20 SKIP, 0 FAIL, 0 ERROR; 1,347.348 seconds
- Follow-up targeted suite after the portable guard was added: 7 tests, 7 PASS, 0 SKIP, 0 FAIL, 0 ERROR

The hard-link regression creates an external file, adds a hard-link alias under the repository, and verifies that the safe reader rejects it before returning the private bytes. The implementation checks `nNumberOfLinks` from `GetFileInformationByHandle` on Windows and `st_nlink` from the opened descriptor on POSIX. When the platform cannot establish a single link, it fails closed.

## Skip accounting

| Count | Classification | Reason and coverage |
|---:|---|---|
| 10 | Required cross-platform tests, not applicable on Windows | POSIX file-mode/exclusive-create tests and POSIX shell-launcher tests; these must run in the Linux/macOS CI jobs. |
| 8 | Required Windows symlink tests, unavailable in this local account | Windows symbolic-link privilege is unavailable. Junction/reparse-point regressions ran; the exact hosted Windows CI must be checked separately. |
| 2 | Optional Windows symlink tests | Require both `OPK_WINDOWS_SYMLINK_TESTS` and Windows symlink privilege. They are optional by the test contract. |

No test failures or errors occurred in R221. The preceding setup diagnostic is retained separately: its 11 class setup errors resulted from OpenSSL not being present on `PATH`; the rerun above supplied the installed Git for Windows OpenSSL directory. The diagnostic is not counted as acceptance evidence.

## Log hashes

- `windows-full-suite.txt`: SHA-256 `42b6080b34a1fe64c327be9020d94a9812b12cc53c164979ecac877c915f61bc`
- `windows-full-suite-openssl-path-diagnostic.txt`: SHA-256 `8a73eff9b08c5b6c85fc232689f8e15bf8ce83ccb1420462451826fd9ad5a893`
