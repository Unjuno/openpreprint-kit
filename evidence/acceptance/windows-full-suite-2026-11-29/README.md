# Windows full-suite evidence — 2026-11-29

This raw log is from the local Windows 11 interactive host on exact working tree `a56f48e5f21e458c3ae6cb27b45f7feea03a5cd7`. It records the candidate after merging current main and the reviewed PR changes listed in the summary. The source changes were committed immediately after this run; the test tree matched that commit.

The result is 461 tests: 444 pass, 17 skip, 0 failures, 0 errors. The exact skip test IDs, reasons, applicable environments, and raw-log SHA-256 are recorded in `windows-full-suite-summary.json`.

This is local Windows evidence only. The ten privilege-dependent Windows symlink cases must pass on the GitHub Windows runner; POSIX shell and key-mode tests must run on Linux/macOS. The candidate has not yet passed GitHub CI on this SHA.
