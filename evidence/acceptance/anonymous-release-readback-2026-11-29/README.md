# Immutable Release readback — 2026-11-29

**Readback timestamp:** 2026-11-29 JST. GitHub Releases were queried read-only. No Release, tag, asset, or repository setting was changed.

## Results

- 6 immutable Releases across 3 repositories, 61 assets total.
- GitHub Release attestation verification (`gh release verify`) passed for all six Releases when run sequentially. Two earlier concurrent verifier invocations failed to initialize Sigstore verifiers; their sequential reruns passed. Do not infer invalid attestations from the concurrent startup errors.
- Anonymous asset readback: **61/61** assets matched GitHub's attested `sha256` digest metadata; no Authorization header was sent for asset downloads. Details in `ANONYMOUS-BYTE-READBACK.tsv`.
- All six bundle `SHA256SUMS` sets matched. The five paper `research-assets.tar` archives were safely restored to temporary directories and every restored file matched `research-assets.json` (47 catalog entries across five versions). The Kit software source ZIP restored offline; its members had valid CRC, no traversal paths and no symlinks.
- On fixed Kit main `4442d403fcc00a72c08534ca1b69451cd28cea71`, read-only hosted workflow [46272231071](https://github.com/Unjuno/openpreprint-kit/actions/runs/46272231071) passed all 3 jobs. On the first fresh GitHub runner it checked all 55 paper-release assets anonymously, verified GitHub attestations, validated payloads/citations and RFC 3161 using a pinned FreeTSA CA plus a signed current CRL. A separate fresh GitHub-hosted runner restored five preservation archives with network proxies blocked, reran release/citation/TSA verification and byte-compared restored bundles. All five passed.
- This run validates the paper repositories, not the Kit software candidate on current main. Kit `v1.0.0` remains immutable on older source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`.

## Machine evidence

| File | SHA-256 |
|---|---|
| `ANONYMOUS-BYTE-READBACK.tsv` | `ca7ccab16ad11d91a9072e92fb03e3b78d615dda8f199c6d945ba1362d997385` |
| `RELEASE-READBACK.json` | see `FILE-HASHES.tsv` in the fixed-main evidence directory |
| `GH-RELEASE-VERIFY-SEQUENTIAL.log` | `4a3c8eb49e42d394cc68907128d38fd8cc076c34bb87b0eac07b25af5502b763` |
| `OFFLINE-RESTORE-RESULTS.tsv` | `4d7416975e0a7f03d9603a2f08e09ec933bd8db2da8bc7d16492ded3170bdb20` |
| `verify_offline_restores.py` | included alongside its results; rerun writes only to this evidence directory and temporary restore paths |
| `verify-published-releases-run-46272231071.log` | SHA-256 is included in the fixed-main evidence index |

The full GitHub workflow artifacts (6,552,772 bytes downloaded) are retained in the local Gold Candidate package. GitHub retention for the source artifacts is 14 days; they are not a long-term custodian.

## Scope limits

These checks prove current byte identity and successful verification under the selected trust policy at readback time. They do not prove public first-availability time, authorship, independent observation, independent custody, scientific validity, or future availability. The Kit v1.0.0 assets are cryptographically intact but correspond to an older source with a known MEDIUM cleanup race; current main is not yet distributed as a new Kit Release.
