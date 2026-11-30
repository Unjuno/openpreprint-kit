# OpenPreprint Kit v1.0.0 technical release evidence

Captured 2026-11-29. This evidence records the actual immutable Kit software release and the post-publication readback. It does not change the scholarly/operational G0–G7 ledger.

## Fixed source and CI

- **Linux/Python 3.10 exact-release run:** The published source ZIP SHA-256 `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f` was copied to WSL2 ext4 and tested on Ubuntu 24.04.4 / CPython 3.10.19 / OpenSSL 3.0.13: **464 total, 449 passed, 15 skipped, 0 failed, 0 errors**. Raw log `linux-3.10-wsl.log` SHA-256 `1510f9f07128525f65d2fbef8f1283a602896f20619cf434fd4cf5780f87255d`. The initial run with PATH missing the virtual environment's external validator tools is separately kept as `linux-3.10-wsl-initial.log`; corrected run above is the result. WSL2 is the same physical PC as Windows and is not independent audit or custody.

- Main/release source SHA: `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`.
- PR #83 merged at `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`.
- Main quality run `46257654866`: Windows 3.10 job `141329862980` **464 = 448 pass + 16 skip, 0 fail/error**; Windows 3.12 job `141329862514` **464 = 455 + 9, 0/0**; macOS 3.10 job `141329862526` **464 = 449 + 15, 0/0**; macOS 3.12 job `141329862264` **464 = 456 + 8, 0/0**; Ubuntu audit Python 3.12 job `141329862513` **464 = 456 + 8, 0/0**. All five full-suite logs are retained here.
- Main Validate run `46257654794` succeeded on Python 3.10/3.12. CodeQL Python run `46257654822`, Lean run `46257654801`, and first-paper self-application run `46257654850` succeeded on the same SHA. Main audit source artifact ID `15308702203`; its source ZIP SHA-256 was `7b56fb3cd02c61c7f0baaef037f6ab1abf690b087cbda099c3717cc9a3e825ff`.
- Skip reasons: Windows skips POSIX shell/permission tests; Python 3.10 also skips seven Hypothesis property tests because the optional test dependency is not installed on that interpreter under the lock policy. macOS and Linux skip Windows-only ACL/DACL and Win32/junction tests. The raw logs name every skipped test. Each platform-specific test category ran on its applicable platform; skips are not counted as passes.

For the WSL2/Python 3.10 run, the 15 skips were: seven optional Hypothesis property tests (dependency supports Python >=3.11) and eight Windows-only ACL/DACL plus Win32/junction tests. Those Windows-specific cases ran on the Windows matrix; Hypothesis ran on the Python 3.12 matrix. A skip is not a pass.

## Post-release private-key race fix regression (candidate only)

The following logs cover the follow-up working-tree fix; none of these source changes is part of immutable `v1.0.0`.

- Windows 11 / CPython 3.12.10 / OpenSSL 3.5.6: **466 total, 446 passed, 20 skipped, 0 failed, 0 errors**. Full log SHA-256 `b0972fe0a557185853f658dc9a20f20fa607437d82d4f7b716a928dd61b48b92` (`windows-current-race-fix-suite.log`).
- WSL2 Ubuntu 24.04.4 / CPython 3.10.19: **466 total, 450 passed, 16 skipped, 0 failed, 0 errors**. Full log SHA-256 `2bf6211a72030ba5ae21e93e9abe2b86a6fd47dabc52ff18ba5ce05ef692adea` (`linux-current-race-fix-suite.log`). The exact published ZIP was extracted on WSL ext4 and the four edited code/test/workflow files were overlaid from the follow-up working tree before the test run.
- Environment capture hashes: Windows `windows-current-race-fix-environment.txt` SHA-256 `58831e0f2d00d32b5ad510165f27944c9c95860094ac5d5220955b1ed2808c9e`; WSL `linux-current-race-fix-environment.txt` SHA-256 `b1eecfb97098c9390e00579f8eef55948eaabb0a07a8bf2219fb820ccfc20abd`.
- Windows focused `test_private_seal.py`: **15 total, 11 passed, 4 skipped, 0 failed/errors**. Full-suite log includes all details; the focused command output was observed in this session.
- WSL focused `test_private_seal.py`: **15 total, 9 passed, 6 Windows-only skips, 0 failed/errors**, log SHA-256 `3df704ad20e54980641e4f98811b9aa7a41c2956159fe033c524a1147caa6a36` (`linux-3.10-private-seal-race-regression.log`).

Windows full-suite skip inventory is 20: 10 POSIX-only tests (one owner shell-launcher case; five POSIX launcher integration cases; four POSIX key-mode/directory/collision checks), plus 10 symlink cases unavailable to this Windows token (`Windows symlink privilege unavailable` or the explicit `OPK_WINDOWS_SYMLINK_TESTS` opt-in). The full WSL run's 16 skips are seven optional Hypothesis tests (not installed on Python 3.10), six Windows DACL cases and three Windows junction/Win32 cases. The POSIX and portable symlink cases execute on WSL. This WSL distribution shares the same physical PC as Windows and is not an independent review or custody environment.

These local candidate results do not substitute for full hosted PR CI on the patched commit or exact-main CI after integration. CodeQL and other mandatory checks still need to run on the patch.

All files in this evidence directory are enumerated in `EVIDENCE-SHA256SUMS`; this manifest excludes itself. `SHA256SUMS` above remains the checksum file for the immutable published release assets and is not repurposed for the evidence package.

## Release candidate and timestamp

- Candidate-only run `46258270825` succeeded (`publish=false`): complete suite **464 tests, 456 passed, 8 skipped, 0 failed/errors**; exact-main check readback and public/immutable preflight passed; FreeTSA CA pin and signed current CRL checks passed; RFC 3161 manifest timestamp verified; a fresh runner restored and verified the bundle with network proxies unset.
- The publishing run was `46258497091`. The candidate was rebuilt and tested, then passed the same fresh offline restore gate before publication.
- TSA time: `2026-11-29T11:43:22Z`; verification result `VERIFIED`; policy OID `1.2.3.4.1`; pinned CA SHA-256 `2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438`; manifest SHA-256 `bd7d28627644c2650acdc08bd00af0fbcef4f7f8e160f609c4ab7a62e49cca8b`. Accuracy is unspecified; authorship and public availability are not proven by the timestamp. Signed current CRL/full-chain revocation checks passed.

## Published immutable Release

- Release: [`Unjuno/openpreprint-kit v1.0.0`](https://github.com/Unjuno/openpreprint-kit/releases/tag/v1.0.0), Release ID `462307265` (node ID `RE_kwDOVdBKBs4bjj_B`), published `2026-11-29T11:44:21Z`, `draft=false`, `immutable=true`.
- Tag resolves to exact main SHA `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`.
- Source ZIP: `openpreprint-kit-v1.0.0-source.zip`, 12,991,754 bytes, SHA-256 `c234c39e8c1e312e92f8dfbea82a294079235d283838503f3540227e96b09e4f`.
- Other immutable assets: `RELEASE_NOTES_v1.0.0.md` SHA-256 `fc5ad7bcedfdbb852c76073e385902c07708f8f97a8edc632ab39d6d0bd1c40e`; `SHA256SUMS` `ce9f4e4ce968da4ea7a3556d3f60d73b4d7263bf9b68ac004ee736709921f3a6`; `software-manifest.json` `bd7d28627644c2650acdc08bd00af0fbcef4f7f8e160f609c4ab7a62e49cca8b`; `timestamp.tsq` `fe1b5791f6c62b78cc6b3fd0325413462fd0eb964664036552dc45714f13128b`; `timestamp.tsr` `334fd5bb39e72c4c626718a5c73d096fc6f20dbb4d8794356c19f1b0c39e19f9`.
- GitHub's signed release attestation was eventually available and `gh release verify v1.0.0 --format json` returned exit 0. Verified identity SAN: `https://dotcom.releases.github.com`; attestation timestamp `2026-11-29T11:44:21Z`; predicate `https://in-toto.io/attestation/release/v0.2`; repository, tag, release ID, source SHA, and all six asset SHA-256 digests are in `release-attestation-verification.json`. All six individual `gh release verify-asset` commands passed; results are in `release-asset-attestation-verification.json`.
- The workflow's first immediate `gh release verify` call ran at `11:44:22Z` and returned `no attestations for tag` because GitHub had not finished creating the release attestation one second after publish. That job therefore concluded failure and did not run its anonymous readback step. No second publish or release mutation was attempted. After attestation propagation, the read-only verification commands succeeded. `anonymous-public-readback.json` is the recovery readback using `scripts/software_release.py verify-public`; it confirms `draft=false`, `immutable=true`, exact tag SHA and anonymous download SHA-256/size equality for all six assets. The initial failure is retained as `publish-attestation-step-initial.log` and the full masked Actions log ZIP.
- Fresh-runner offline restoration passed on run `46258497091`, job `141332998486`; `offline-verification.json` records the second-runner result. The candidate verification/test logs and all six release assets plus CA/CRL policy inputs are retained in this directory.

## Fresh anonymous readback (2026-11-30)

All six release assets were downloaded with `curl.exe` from their public release URLs while `GH_TOKEN` and `GITHUB_TOKEN` were empty. Their byte hashes and sizes matched the public release metadata. The downloaded bundle passed local `scripts/software_release.py verify` against version `v1.0.0`, source SHA `ed0d79c…`, pinned CA SHA-256 `2151b611…4438`, and signed current CRL; RFC 3161 signature/chain/revocation verification passed with OpenSSL 3.5.6. `gh release verify` separately succeeded for the GitHub attestation (read-only). Machine-readable record: [`anonymous-readback-2026-11-30.json`](anonymous-readback-2026-11-30.json). The fetched bytes were kept outside the repository workspace after verification; the evidence record preserves every digest and size.

## Release-notes correction

The committed `RELEASE_NOTES_v1.0.0.md` mistakenly retained the pre-publication template wording (“prepared notes”, “not an issued Release”) when the immutable asset was created. The asset itself and the signed attestation are preserved unchanged. This is a documentation defect in the immutable notes asset; do not represent the wording as corrected. The release page title, immutable metadata, tag, signature, assets, hashes, timestamp and anonymous byte readback are otherwise verified. A correction notice is recorded in the current repository readiness/audit report and Issue #5. This release-note discrepancy is retained as an explicit residual defect rather than hidden.

## Limits and separate assurances

The timestamp does not establish authorship or accuracy. This technical release does not establish independent academic review, external security audit, independent custody, long-term preservation, or G0–G7 completion. Same-owner accounts and AI are not counted as independent reviewers. Current G0–G7 states remain exactly as recorded in the formal acceptance ledger.
