# OpenPreprint Kit — technical audit follow-up after PR #96 (2026-12-01)

## Result and fixed source

**Technical candidate: PASS within the tested scope. New public Release for this source: BLOCKED on the exact successor-version decision.** This addendum is bound to main commit a311c34267c8138016e9543cad0f6240291a4002, the merge commit for PR #96. PR #96 is documentation/evidence-only; the code under test is the code already in main at 0cac4ae27ba244bf48cc8de930d6ecd4554c33b2.

The existing Kit v1.0.0 Release ID 462307265 remains immutable at source ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25. It has been verified again, but it does not identify the current main source and cannot be reused. The candidate run used the unused SemVer label v1.0.1 with publish=false. No v1.0.1 tag or Release was created. The user authorized v1.0.0, which is already occupied; approval to publish a different exact version is not on record.

Complete machine reports, candidate digests, original workflow logs and their SHA-256 ledger are in [the exact-main evidence directory](../evidence/acceptance/technical-release-candidate-v1.0.1-a311c342-2026-12-01/README.md).

## FACT — integrated changes and exact-main checks

PR #96 head dc5e7e7d226a4021cb5df8d6fd3f3df893d081f4 was merged normally. Its merge commit is a311c34267c8138016e9543cad0f6240291a4002. Main has no open PR at this readback. The exact-main required checks passed 9/9:

- Validate run 46479783193: Ubuntu/Python 3.10 and 3.12, both successful.
- Quality run 46479783235: audit plus Windows and macOS regression on Python 3.10 and 3.12, all successful.
- Lean run 46479783219: success; Python and Lean agreed on 33/33 differential vectors.
- CodeQL Python run 46479783277: success.
- GitHub API readback: zero open Code Scanning alerts and zero open Dependabot alerts.

Every Python/OS test job ran 483 tests. Python 3.10 jobs recorded 466 PASS, 17 SKIP, zero FAIL and zero ERROR. Python 3.12 jobs recorded 473 PASS, 10 SKIP, zero FAIL and zero ERROR. The seven additional Python 3.10 skips are optional Hypothesis property cases because the Python 3.10 job does not install that test-only dependency. The other ten skips are OS-inapplicable tests: Windows skips POSIX-only tests; Ubuntu and macOS skip Windows ACL/Win32/junction tests. These cases ran on their applicable operating systems.

The Windows 3.12 exact-main log records PASS for inherited broad-read ACE rejection, localized trustee display names, unknown trustee SID rejection, and external hardlink alias rejection. The earlier statement that hardlink behavior remained unresolved is superseded by this exact-main code and test evidence: research reads reject files whose native link count is not one, and the Windows regression ran successfully. This closes that specific unknown within the tested behavior.

## FACT — candidate cryptography and restore

Candidate workflow [46481409008](https://github.com/Unjuno/openpreprint-kit/actions/runs/46481409008) completed successfully on a311c342…. Candidate build and fresh-runner offline verification passed; the publish job was skipped.

- Source ZIP: 27,045,769 bytes, SHA-256 6b24c1bdc619ca218519708b4d097cfd1b0b9186476ac16f095c6a4e276f5de0.
- software-manifest.json SHA-256: 3d9c4dc39b814c9afab58100d5e5e512b2586c0699e5483b98a4e63e52edf805.
- Six candidate assets verified. RFC 3161 status VERIFIED at 2026-11-30T18:12:22Z with pinned CA SHA-256 2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438; current signed CRLs and full-chain revocation checked.
- A fresh GitHub-hosted runner verified the same archive and manifest with network proxies disabled and reported offline_source_restore=PASS.
- A local Windows re-verification passed with Git for Windows OpenSSL 3.5.6 after adding that executable to the process-local PATH. The initial attempt was an environment setup diagnostic because OpenSSL was not in the inherited PATH; it was not a candidate or trust-validation failure.
- RFC 3161 records no accuracy bound and does not prove authorship or public availability. Actions artifacts have finite retention and are not independent long-term custody.

The current source does not yet have a public immutable Release, GitHub Release attestation or anonymous Release download. These are incomplete for current-source T4.

## T1–T7 assessment

| Criterion | State | Evidence boundary |
|---|---|---|
| T1 — required behavior | PASS within exercised scope | Exact-source CI, publication workflow tests and Windows security regressions pass. |
| T2 — Python and OS matrix | PASS | Ubuntu, Windows and macOS each run Python 3.10 and 3.12; every skip is accounted for by OS or optional-test dependency. |
| T3 — no known unresolved CRITICAL/HIGH defect | PASS within automated/tested scope | CodeQL and Dependabot open-alert readbacks are zero; targeted ACL, SID, hardlink, junction and publication regressions pass. This is not an external security audit or universal absence proof. |
| T4 — integrity, RFC 3161, attestation, anonymous retrieval, restore | PARTIAL | Candidate hashes, manifest, timestamp, pinned CA/current CRL chain, and fresh offline restore pass. Current-source public attestation and anonymous Release readback have not occurred. |
| T5 — Lean and differential vectors | PASS within checked scope | Exact-main Lean build passes and 33/33 differential vectors agree. |
| T6 — version and publication consistency | BLOCKED for current-source publication | Immutable v1.0.0 targets older source ed0d79c…. Candidate label v1.0.1 is not publication approval. |
| T7 — fixed source and candidate distribution | PASS for candidate-only distribution | Candidate artifacts and fresh restoration bind to a311c342…. Public distribution is incomplete under T4. |

## Related repository readback and human work

At this readback, first-paper main is ecfc84d56b7fd0714b7850fb797630999faa896f. PR #6 e446b8cce149020c04f28d3c8453e734b5d6c2da is DIRTY and PR #3 1af2f863f514931f1162ab5d3f2ad107f6a29774 is BEHIND. Robustness-eval main is 56ca4713d98b270975b7e790d2701b1f8a74e294; PR #12 9f5e0ace19c8c2d70f8ad3baeb98a3357444448c and PR #11 aa564e45a9001f9e7ca319dffc2d67a1f0997ace require review, and PR #1 8d52a1083a995b9036267337d0ea3a3c841697f4 is behind and requires review. They were not changed in this pass.

The formal G0–G7 statuses remain G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence is UNPROVEN. The accounts Unjuno and TAKAYASHIKIJUNYA are controlled by the same owner and are not independent reviewers or auditors. Human scholarly/editorial decisions, independent audit or witness, independent custody and long-term preservation remain separate assurance work.

## H / T / D / C / U

- **H:** exact source a311c342… passes its required automated checks, platform tests, candidate integrity checks and fresh offline restore.
- **T:** nine required exact-SHA checks, 483 tests per Python/OS job, platform-specific Windows ACL and hardlink regressions, candidate timestamp/trust verification and fresh proxy-disabled restore.
- **D:** all required checks succeeded; candidate and offline reports agree on source/archive/manifest identity; publication was skipped.
- **C:** any failed required check, unaccounted skip, mismatched archive or manifest, invalid timestamp/revocation chain, or failed offline restoration would falsify the candidate claim. None occurred in the recorded run.
- **U:** current-source public Release/attestation/anonymous readback, successor-version approval, authorship proof, timestamp accuracy, independent human assurance and permanent custody remain unproven or incomplete.

## Next release decision

The v1.0.0 Release already exists and cannot be replaced. To distribute this exact newer main source, the owner must approve the exact successor version, currently prepared only under candidate label v1.0.1, before the publish-enabled workflow can be run. No Release was published in this pass. Do not alter the existing immutable v1.0.0.

