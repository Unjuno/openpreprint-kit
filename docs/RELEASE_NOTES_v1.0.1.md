# OpenPreprint Kit v1.0.1

Technical patch release for the OpenPreprint Kit software source.

## Changes

- Enforce protected Windows SID-based ACL checks for private observation signing keys.
- Use bounded safe file snapshots for manuscript staging, PDF validation, and Git blob creation so validated and published bytes remain the same.
- Reject manuscript metadata changes between validation and publication staging.
- Run the portable first-paper launcher source check on Windows while limiting POSIX shell integration tests to POSIX systems.

## Assurance scope

This software release does not claim independent academic peer review, an external security audit, independent custody, or long-term preservation. See `TECHNICAL_ACCEPTANCE_FINAL.md` and `RELEASE_READINESS.md` for measured platform results, skips, and remaining limits.
