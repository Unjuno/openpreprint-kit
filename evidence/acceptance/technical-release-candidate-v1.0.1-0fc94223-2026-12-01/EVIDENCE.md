# Evidence index — exact-main candidate 0fc9422

Readback date: 2026-12-01 JST. Kit main source commit: `0fc94223ef576971150833c34e0f7bf35a0230ac` (merged PR #94). The candidate workflow was dispatched against `main` at this exact SHA with publication disabled.

## GitHub workflow evidence

- Required validation: [run 46457470318](https://github.com/Unjuno/openpreprint-kit/actions/runs/46457470318) — Python 3.10 and 3.12 success.
- Quality and reproducible source: [run 46457470428](https://github.com/Unjuno/openpreprint-kit/actions/runs/46457470428) — audit, Windows 3.10/3.12, macOS 3.10/3.12 all success.
- CodeQL: [run 46457469534](https://github.com/Unjuno/openpreprint-kit/actions/runs/46457469534) — success; open Code Scanning alerts at readback: 0.
- Lean: [run 46457470344](https://github.com/Unjuno/openpreprint-kit/actions/runs/46457470344) — success; differential vectors 33/33 agree.
- First-paper self-application, no publication: [run 46459254115](https://github.com/Unjuno/openpreprint-kit/actions/runs/46459254115) — success. The JSON explicitly records `LOCAL_SELF_APPLICATION_ONLY`, no independent review/witness, no timestamp, and no release.
- Software-release candidate only: [run 46459262827](https://github.com/Unjuno/openpreprint-kit/actions/runs/46459262827) — candidate build and fresh offline verification success; publish job skipped because `publish=false`.

## Candidate bundle

- Candidate version label: `v1.0.1` (unpublished, untagged; it is only a candidate label).
- Exact source commit: `0fc94223ef576971150833c34e0f7bf35a0230ac`.
- Candidate artifact ID `15396714162`, 26,508,972 bytes; offline verification artifact ID `15398240698`, 26,573,848 bytes. Both Actions artifacts expire 2026-12-14 UTC; they are not long-term custody.
- Candidate test run: 483 tests, 473 passed, 10 skipped, 0 failed, 0 errors. The ten skips are Windows-only DACL/Win32/junction checks, which run in the Windows matrix.
- Source ZIP `openpreprint-kit-v1.0.1-source.zip`: 26,613,423 bytes; SHA-256 `8ae0c0557ea722ac22972318427b897cbc95af86a8735156bac029809686ee67`.
- `software-manifest.json` SHA-256 `4271306d75983bbde1945de4cf3eceaff3e21d5e0d25ac9cb5048deef2f1ceda`.
- RFC 3161 status `VERIFIED`; TSA statement time `2026-11-30T16:14:49Z`; pinned CA SHA-256 `2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438`; current signed CRLs and full-chain revocation checked.
- Fresh runner verification `PASS` at `2026-11-30T16:15:19Z`, with proxy-disabled network restoration. Candidate/offline verification JSONs and test log are included here; archive digest is also independently recomputed from the downloaded source ZIP.

## Release and gate boundary

The immutable Kit `v1.0.0` remains Release ID `462307265`, bound to source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. No existing Release/tag was modified. No `v1.0.1` tag or Release exists. This candidate has no GitHub Release attestation or anonymous public readback.

Formal Issue #5 states G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence remains UNPROVEN. The technical checks do not change those states or prove independent human review, external audit, custody, or long-term preservation.
