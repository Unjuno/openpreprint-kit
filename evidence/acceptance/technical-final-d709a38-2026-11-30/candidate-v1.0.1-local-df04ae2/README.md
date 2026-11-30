# Local technical candidate — build, timestamp, and offline restore

This local-only candidate is built from exact source commit `df04ae23f01ffa5b622997bd43ade50daf8caa70` on `codex/technical-audit-evidence-2026-11-30`. The provisional label `v1.0.1` is not owner-approved for publication. No GitHub Release or attestation was created. Existing immutable `v1.0.0` was not modified.

## Windows tests

R219 ran 482 tests on Windows 11 Home build 26300 / CPython 3.12.10 / OpenSSL 3.5.6: 462 PASS, 20 SKIP, 0 FAIL, 0 ERROR. The global Git setting `core.autocrlf=true` was active. The software release builder now runs `git -c core.autocrlf=false archive`. Its fixture forces `core.autocrlf=true` and checks that the release-notes asset equals its copy inside the archive byte-for-byte. The focused software release module R220 passed 14/14. R219 and R220 raw logs are kept here. The exact skip list/reasons are in the R219 log and `candidate-evidence.json`: 10 POSIX-only, 8 Windows symlink privilege unavailable, and 2 opt-in symlink privilege tests.

## Local package evidence

The six-asset v1.0.1 candidate was built, stamped, finalized, and locally verified on source commit `df04ae2…`. RFC 3161 signature, pinned CA, and signed current CRL/full-chain revocation checks passed. The source ZIP SHA-256 is `2ce9b20499bf7480c843b7eca291bc812c27414696ea1cc105b68e93adfeb0b2`; manifest SHA-256 is `fe67db48dec1caeb12e541dd5bb84044172c1c4775767e950d4aeafee0fdd0de`. TSA statement time: `2026-11-30T03:03:52+00:00`; timestamp accuracy and authorship are not established. All six asset SHA-256 values and sizes are in `release-candidate-verification.json`.

A clean local restore directory received only the six assets plus the pinned CA/current CRL. With HTTP/HTTPS/ALL proxy variables unset, `software_release.py verify` returned PASS and the source ZIP extracted to 524 regular files. The release-notes asset matched the embedded note exactly, and sampled archived text matched the exact Git blobs. This is one local Windows machine, not a second runner or independent host.

Hosted exact-SHA CI, macOS, Windows Python 3.10, a fresh GitHub runner, immutable Release, GitHub attestation, and anonymous public readback remain unverified.
