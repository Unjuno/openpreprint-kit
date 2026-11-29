# Exact main test evidence

- Repository: `Unjuno/openpreprint-kit`
- Exact source commit: `4442d403fcc00a72c08534ca1b69451cd28cea71`
- PR #86 correction commit: `b9733bcaa51956a4dedef84c6ab020990f36bf18`; merged by squash as main commit above.
- Main push CI: Quality run [46268957233](https://github.com/Unjuno/openpreprint-kit/actions/runs/46268957233), Validate [46268957384](https://github.com/Unjuno/openpreprint-kit/actions/runs/46268957384), Lean [46268957237](https://github.com/Unjuno/openpreprint-kit/actions/runs/46268957237), CodeQL Python [46268957259](https://github.com/Unjuno/openpreprint-kit/actions/runs/46268957259); all completed SUCCESS.
- Main check contexts: audit, validate 3.10/3.12, Windows 3.10/3.12, macOS 3.10/3.12, Lean, CodeQL Python: 9/9 SUCCESS.
- Quality matrix: 466 tests in every environment, 0 failures, 0 errors. Windows 3.10 449 passed / 17 skipped; Windows 3.12 456 / 10; macOS 3.10 450 / 16; macOS 3.12 457 / 9; Ubuntu 24.04 / Python 3.12 457 / 9.
- Exact-main local WSL2: Ubuntu 24.04.4 / Python 3.10.19 / OpenSSL 3.0.13 on the same physical PC as Windows, Linux ext4 clone pinned to the exact SHA; 466 tests, 448 passed, 18 skipped, 0 failures, 0 errors. The 18 skips are 9 Windows-only DACL/junction/Win32 tests, 7 optional Hypothesis checks not installed for Python 3.10 under the lock policy, and 2 external citation-validator tests unavailable in this local environment. The hosted Ubuntu 3.12 audit installed those validators and ran 466 / 457 / 9 / 0 / 0.
- Windows/macOS skip breakdown is in `skip-lines.txt`: Windows skips are POSIX-only cases (10), plus 7 Hypothesis skips only on Python 3.10. macOS skips are nine Windows-only DACL/junction/Win32 tests, plus 7 Hypothesis skips on Python 3.10.
- Source artifact from Quality run: artifact ID `25945386`, name `tested-source-4442d403fcc00a72c08534ca1b69451cd28cea71` (Actions retention 14 days). `openpreprint-kit-source.zip` SHA-256 `75631c7fe4a8a3da0581e6bbf1ef549945b13f830be314e276573c4c64a06def`.
- GitHub alert API readback at 2026-11-29: Code Scanning 0 open, Dependabot 0 open, Secret Scanning 0 open (each endpoint returned HTTP 200 and `[]`). This is not a complete security audit.
- Codex Security Deep Scan was attempted for this exact source but did not start because its read-only worker requires a managed filesystem permission profile unavailable to this task environment. Therefore no Deep Scan result is claimed. Manual source review covered `private_seal.py`, `timestamp.py`, `software_release.py`, `preserve.py`, `research_package.py`, `preflight.py`, `github_mirror.py`, plus workflow permissions/redirect guards; this was not an external audit or exhaustive review.
- Two invalid WSL setup attempts are preserved under `setup-attempts-invalid-environment/` and explicitly excluded: the first omitted hash-locked packages; the second ran Windows CRLF checkout under WSL and failed two shell-syntax tests. The final valid result is from a fresh Linux ext4 clone and locked environment.
- WSL and Windows are on the same physical PC; they are separate OS executions but not independent environments, reviewers, or custodians.

### Same-main acceptance-suite reruns

- `G3-current-main-negative-2026-11-29-r2/` reruns the fixed 23-judgment negative suite against these exact current-main scripts: 23 PASS, zero false accepts, ten expected rejection-reason assertions. It used the immutable first-paper v1 input bundle, no network TSA calls, and no GitHub writes. The first incomplete local attempt is excluded and described in its execution record.
- `../G4-owner-observation-2026-11-29/owner-cli-recheck-r2-2026-11-29/` freshly verifies each of the four formal observation records. All four report signature, source RFC 3161 and observation RFC 3161 as VERIFIED. The automation-generated key remains non-human, and owner acceptance is pending.
- Current-main G3 execution record SHA-256: `0d12f33b4f11db9ce9b336f47e623826d0956cbf06d399aacf868a6e2cbb6173`; result SHA-256: `e0c88568ddd76b66cfde98d00d240a5c9744c6d29e87b806fc8d581e5146ff24`; raw log SHA-256: `3516bd1ed1f59db46976b77bec988422c4797b825723c75ad15f0d7808ebf0d4`.
- G4 fresh recheck result SHA-256: `2c6165eace81fab525cb28c342064f28c06643681584cb9a044a560370d28bbd`; raw log SHA-256: `07d2736ed8b605877e07f8ac1232e899bdfed20eb767433d63ca89c9868a4432`. The policy pin was `7a92c225…`, CA pin `2151b611…`, and CRL SHA-256 `13d85acc…`; a deliberately wrong-CA test fixture was not used as trust material.

## Read-only immutable Release and fresh restore readback (2026-11-29)

- Run [46272231071](https://github.com/Unjuno/openpreprint-kit/actions/runs/46272231071) was dispatched against exact Kit main `4442d403fcc00a72c08534ca1b69451cd28cea71`; all three jobs succeeded. It is read-only and did not create/modify a Release.
- The first fresh GitHub runner verified five paper Releases: 55 anonymous asset downloads, GitHub attestation checks, full release payload and citation validation, pinned FreeTSA CA, signed current CRL, and RFC 3161 checks for each version. It created and SHA-indexed preservation ZIPs.
- A second fresh GitHub runner restored all five preservation ZIPs with HTTP(S) proxies set to an unreachable loopback address, repeated release/citation/TSA checks, and byte-compared every restored bundle. Five of five passed.
- Local anonymous readback covered all six Releases including Kit v1.0.0: 61/61 asset digests matched; all six `SHA256SUMS` sets passed; five research TAR catalogs fully restored. The Kit release ZIP restored offline.
- Local WSL environment was read directly: Ubuntu 24.04.4, CPython 3.10.19, OpenSSL 3.0.13, Git 2.43.0, WSL2 kernel. The exact-main source archive (Actions artifact ID `25945386`; SHA-256 `75631c7fe4a8a3da0581e6bbf1ef549945b13f830be314e276573c4c64a06def`) passed offline ZIP integrity/path validation: 495 members, 431 files restored.
- Current GitHub main snapshots: Kit `4442d403fcc00a72c08534ca1b69451cd28cea71`; paper `213bb9541c9f0b50383a758e5d24ff6dbaa260cb`; robustness-eval `56ca4713d98b270975b7e790d2701b1f8a74e294`. Open PR states are preserved in `open-pull-requests-readback.json`; its SHA-256 is `bc7c43b7505c69cc4135bcf526f5e55c6ac2c0544973c0e011f72a15dd48047e`.
- `verify-published-releases-run-46272231071/` contains the downloaded short-lived workflow artifacts and raw log locally. The first-runner report validates only the five paper releases; it does not fix the old source in the Kit's immutable v1.0.0.

### Updated file hashes

| File | SHA-256 |
|---|---|
| `MAIN-SOURCE-OFFLINE-RESTORE.json` | `db111d5090bc4cae7c16c0c0006a915e7be550ea45af5286d19361883dfea933` |
| `wsl-environment.txt` | `b0fdc637c3a4d4a06e0c3e9afe0e5329de2aee6972956925b69dfb412ead87a9` |
| `OFFLINE-RESTORE-RESULTS.tsv` | `4d7416975e0a7f03d9603a2f08e09ec933bd8db2da8bc7d16492ded3170bdb20` |
| `GH-RELEASE-VERIFY-SEQUENTIAL.log` | `4a3c8eb49e42d394cc68907128d38fd8cc076c34bb87b0eac07b25af5502b763` |
| `verify-published-releases-run-46272231071.log` | `0202a977c10a844282809726a4e2376b0289f57882803a45273a7839b7667ba5` |

These logs supplement the existing matrix evidence; they do not establish independent custody or external audit.
