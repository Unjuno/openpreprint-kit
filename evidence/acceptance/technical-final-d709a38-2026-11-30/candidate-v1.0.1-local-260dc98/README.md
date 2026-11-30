# Local Windows regression evidence — R217

Target local source: `260dc98a319f0c68e65ce8e5f2f3f8be8d694619` on `codex/technical-audit-evidence-2026-11-30`. Product-code fixes are from `885820d` and `2923c55`; the exact source commit adds the test-only POSIX skip decorator correction so the portable launcher-source check executes on Windows.

Environment: Windows 11 Home build 26300, repository `.venv`, CPython 3.12.10, OpenSSL 3.5.6 from Git for Windows. `pip check` reported no broken requirements. Full suite command: `python -m unittest discover -s tests -v`, with repository root in `PYTHONPATH` and `C:\Program Files\Git\usr\bin` added to process `PATH`.

R217 result: 482 tests, 462 PASS, 20 SKIP, 0 FAIL, 0 ERROR, 601.719 seconds. Skips are fully enumerated in the raw log:

- 10 POSIX-only tests: shell launcher integration (4), shell-launcher-specific preview rejection (1), and POSIX key mode / exclusive create / directory permission tests (5). POSIX tests execute on the Linux test environment.
- 8 Windows symlink tests skipped because symlink privilege was unavailable.
- 2 Windows symlink tests require `OPK_WINDOWS_SYMLINK_TESTS` plus symlink privilege and were not enabled.

R218 focused launcher run: 5 tests, 1 PASS, 4 expected POSIX-only SKIP. It confirms the portable source inspection remains active on Windows.

The preceding R216 full-suite attempt is retained as a setup diagnostic only: OpenSSL was missing from process `PATH`; 308 tests ran, 281 passed, 16 skipped, 0 failed, 11 errored during setup. R217 corrected the path and passed. R214's separate global dependency mismatch is documented in the main report and its preserved log. Neither failed diagnostic is included in R217 acceptance counts.

This is one local Windows machine. It does not prove macOS, Windows Python 3.10, independent-host, or GitHub Actions results. No PR was created and no Release was issued.
