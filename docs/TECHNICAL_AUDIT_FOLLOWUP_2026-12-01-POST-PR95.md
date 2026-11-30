# OpenPreprint Kit — technical audit follow-up after PR #95 (2026-12-01)

## Decision and fixed identity

**Technical candidate status: CANDIDATE VERIFIED; software Release decision: NO-GO for the requested `v1.0.0` identity.** This report is bound to Kit `main` commit `0cac4ae27ba244bf48cc8de930d6ecd4554c33b2`, the merge commit for PR #95. The latest readback found no open Kit PRs. PR #95 head `08db4d0d228f4ebad182c81a17c8509d0ab39d61` was merged through the normal path after all required checks succeeded.

The repository already contains public immutable Kit `v1.0.0`, Release ID `462307265`, targeting `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. It remains unchanged. The exact-main workflow built and verified a **candidate labelled `v1.0.1` only**; it created no tag or Release, and its publish job was skipped. Publishing that candidate requires approval of the exact new version and release operation. It cannot be substituted for the user-requested `v1.0.0` without changing the requested release identity.

Detailed machine-readable evidence and raw logs are in [`evidence/acceptance/technical-release-candidate-v1.0.1-0cac4ae27-2026-12-01/`](../evidence/acceptance/technical-release-candidate-v1.0.1-0cac4ae27-2026-12-01/). The folder contains a SHA-256 ledger. The full source ZIP is retained in the local Gold Candidate package; its exact digest and size are recorded below and in the candidate manifest.

## FACT — exact-source checks and outputs

### Required CI and test accounting

All nine required jobs succeeded on exact main `0cac4ae27ba244bf48cc8de930d6ecd4554c33b2`:

| Workflow/job | Run | Python / OS | Total | PASS | SKIP | FAIL | ERROR |
|---|---:|---|---:|---:|---:|---:|---:|
| Validate | [46468972543](https://github.com/Unjuno/openpreprint-kit/actions/runs/46468972543) | 3.10 / Ubuntu | 483 | 466 | 17 | 0 | 0 |
| Validate | same | 3.12 / Ubuntu | 483 | 473 | 10 | 0 | 0 |
| Quality audit | [46468972722](https://github.com/Unjuno/openpreprint-kit/actions/runs/46468972722) | 3.12 / Ubuntu | 483 | 473 | 10 | 0 | 0 |
| Regression | same | 3.10 / Windows | 483 | 466 | 17 | 0 | 0 |
| Regression | same | 3.12 / Windows | 483 | 473 | 10 | 0 | 0 |
| Regression | same | 3.10 / macOS | 483 | 466 | 17 | 0 | 0 |
| Regression | same | 3.12 / macOS | 483 | 473 | 10 | 0 | 0 |
| CodeQL Python | [46468972508](https://github.com/Unjuno/openpreprint-kit/actions/runs/46468972508) | hosted scan | — | success | — | 0 alerts reported at latest readback | — |
| Lean formal proofs | [46468973471](https://github.com/Unjuno/openpreprint-kit/actions/runs/46468973471) | hosted build | — | success | — | — | — |

Skip accounting is per Python/OS job. Python 3.10 jobs skip seven optional Hypothesis property cases because the Python 3.10 dependency set does not install Hypothesis. Linux/macOS skip ten Windows-only ACL/Win32/junction tests; Windows runs those tests. Windows skips ten POSIX permission/launcher tests; Linux/macOS run them. No required behavior is represented as passed solely because it was skipped. The original hosted logs are retained in `main-ci-logs/`.

### Candidate, timestamp, and self-application

- Candidate workflow [46470501523](https://github.com/Unjuno/openpreprint-kit/actions/runs/46470501523) completed successfully on the fixed main SHA. Candidate build and fresh-runner offline verification succeeded; publication was explicitly disabled and the publish job was skipped.
- Candidate source archive: 26,635,675 bytes; SHA-256 `5f360ad0f531048244d437368223b198e1fe87e99647a680806d1f2f8f1ee383`.
- Candidate `software-manifest.json` SHA-256: `f3d489eb0003af0ca44ba3dc5270c8e1dad837334b5f3cc60bd1226cdf02257c`. The manifest binds source SHA `0cac4ae…` and candidate version `v1.0.1`.
- Six-asset candidate verification and fresh offline verification both report PASS and agree on source archive and manifest digests. RFC 3161 status is VERIFIED at `2026-11-30T17:13:14Z`; pinned CA SHA-256 is `2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438`; current signed CRLs and full-chain revocation were checked. TSA accuracy and authorship are not established by the token.
- First-paper self-application [46471962062](https://github.com/Unjuno/openpreprint-kit/actions/runs/46471962062) passed on the same source. Four negative inputs (changed manifest, changed PDF, changed research data, missing citation) were rejected. The report scopes this to local self-application; no Release, timestamp, independent witness, or independent review is claimed.
- First-paper live timestamp and fresh-runner verification [46472012648](https://github.com/Unjuno/openpreprint-kit/actions/runs/46472012648) succeeded. RFC 3161 status VERIFIED at `2026-11-30T17:20:53Z`; manifest SHA-256 `ca12ad617157db253ebb4621bb6c64559ca0c742677f9ee10467e17a5db7d751`; preservation ZIP SHA-256 `22ec833dbdb0896d349bf35ac03900b8706419b3283f401a266a828f2a32fb8b`. The fresh verification states authorship/public availability are not proven, independent operator is not verified, and long-term retention is not established.
- Actions artifacts use finite 14-day retention. They are not independent long-term custody.

### Security and release inventory

At the current readback, the repository had zero open Code Scanning alerts and zero Dependabot alerts. CodeQL workflow succeeded on the exact SHA. This supports the recorded automated finding scope only; no external human audit is claimed. The Windows SID/DACL, localized trustee, unknown SID rejection, junction, and Win32 regression cases ran in the Windows matrix. No same-owner account switch is counted as independent review.

The immutable `v1.0.0` Release was not altered. It remains bound to older source `ed0d79c…`, so it cannot identify the current source. The current candidate has no public GitHub attestation, public immutable Release, or anonymous Release re-download; those T4 properties therefore remain incomplete for this source.

## Related repositories and open PR inventory (read-only, 2026-12-01)

These projects supply demonstration papers, but their states do not change the Kit's exact-main test results above. All open PR heads and review/merge conditions were reread:

- First-paper repo main: `ecfc84d56b7fd0714b7850fb797630999faa896f`; immutable `v1` and `v2` Releases remain. PR #6 [`e446b8c…`](https://github.com/Unjuno/openpreprint-kit-paper/pull/6) is DIRTY; its checks passed in prior recorded runs, but it has no review decision. PR #3 [`1af2f86…`](https://github.com/Unjuno/openpreprint-kit-paper/pull/3) is BEHIND and its latest runs failed; it has no review decision. Neither is merged.
- Robustness-eval repo main: `56ca4713d98b270975b7e790d2701b1f8a74e294`; immutable `v1.0.0`, `v2.0.0`, and `v2.0.1` Releases remain, plus an old v1 draft. PR #12 [`9f5e0ac…`](https://github.com/Unjuno/openpreprint-kit-robustness-eval/pull/12) is REVIEW_REQUIRED; PR #11 [`aa564e4…`](https://github.com/Unjuno/openpreprint-kit-robustness-eval/pull/11) is REVIEW_REQUIRED; PR #1 [`8d52a10…`](https://github.com/Unjuno/openpreprint-kit-robustness-eval/pull/1) is BEHIND and REVIEW_REQUIRED. Their checks have recorded successes, but no applicable review is present. None was merged or modified during this readback.
- The visible robustness-eval release creation page was not submitted: it selected already-used `v2.0.1` and showed a duplicate-tag warning. No release operation was performed there.

Those PRs concern the paper repositories and are not required CI for the Kit main SHA. Their reviews remain unresolved and do not become independent review by switching between accounts controlled by the same owner.

## T1–T7 technical acceptance

| Criterion | Result | Evidence boundary |
|---|---|---|
| T1 — required behavior | **PASS within exercised scope** | Exact-main CI, Windows security regressions, self-application, negative input rejection, candidate verification and restore passed. This is not proof for every possible input. |
| T2 — Python 3.10/3.12 and OS matrix | **PASS** | Applicable Ubuntu, Windows and macOS jobs succeeded; all 483-test counts and skips are accounted above. |
| T3 — no known unresolved CRITICAL/HIGH defect | **PASS within current recorded and automated scope** | Exact-main CodeQL succeeded, current automated alert readback was zero, and security regressions passed. No claim of independent external audit. |
| T4 — integrity, timestamp, attestation, anonymous retrieval, restore and rejection | **PARTIAL** | Candidate hashes, manifest, RFC 3161, X.509/CRL checks, offline restore and negative cases passed. The current source is not publicly released, so its public attestation and anonymous retrieval have not occurred. The existing immutable release is for older source. |
| T5 — Lean and differential vectors | **PASS within checked scope** | Exact-main Lean CI passed; repository-recorded Python/Lean differential vectors match 33/33. This does not prove the production implementation formally correct. |
| T6 — dependency, Actions, publication and version consistency | **FAIL for issuing the requested `v1.0.0` at this source** | `v1.0.0` is occupied by an immutable Release at a different source. Candidate `v1.0.1` passed unused-version preflight but is not public and is not a replacement for the requested version. |
| T7 — fixed main SHA and candidate distribution | **PASS for candidate build and fresh offline verification** | Main CI, candidate build, and fresh-runner restore are bound to exact SHA `0cac4ae…`. Public distribution verification for this source is not complete. |

## FAIL / UNKNOWN / BLOCKED

- **FAIL:** The requested release identity `v1.0.0` cannot be applied to the current source because its immutable tag/release already points to a different SHA. Reuse or replacement is forbidden.
- **UNKNOWN:** No independent human security audit, scholarly review, independent custodian, or long-term retention guarantee has been demonstrated. The Actions artifacts expire.
- **BLOCKED:** Publishing a successor version requires owner approval of its exact version and publication. The existing authorization specified `v1.0.0`, which is already occupied; it does not silently authorize a different public version. Independent operational and scholarly G0–G7 work remains separate.
- **No reproduced Critical/High defect:** none was identified by the cited current automated checks and regression suite; this statement is limited to those scopes and is not a universal absence proof.

## G0–G7 boundary

Issue #5 continues to be the operational acceptance ledger. This technical update does not edit G0–G7 requirements or turn any gate PASS. The last checked formal states remain G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence remains UNPROVEN. Two GitHub accounts controlled by the same owner are not independent reviewers, auditors, witnesses, or custodians.

## H / T / D / C / U falsifiable record

- **H (hypothesis):** the exact main source can build a self-consistent candidate, pass applicable CI, verify its timestamp/trust chain, reject modified inputs, and restore offline; public Release identity and attestation are a separate check.
- **T (test):** fixed source SHA `0cac4ae…`; 483-test Python/OS matrix; CodeQL; Lean and 33 differential vectors; candidate build; six-asset manifest; RFC 3161 and current CRLs; fresh-runner proxy-disabled restore; self-application with four negative cases; live paper timestamp/fresh verification.
- **D (data):** all nine required jobs succeeded; applicable test jobs had zero FAIL/ERROR and recorded SKIPs; candidate and fresh restore were PASS with archive hash `5f360ad…`; first-paper selftest and live timestamp workflows succeeded. No current-source Release, public attestation, or anonymous public retrieval exists.
- **C (counterexample):** a duplicate or wrong tag, differing source SHA, changed archive/manifest/PDF/research data, missing citation, invalid timestamp chain, or offline byte mismatch would falsify the candidate claim. The version collision already falsifies eligibility to publish this source as the requested `v1.0.0`.
- **U (uncertainty):** full adversarial input coverage, independent human audit, human scholarly review, independent custody, permanent retention, and current-source public distribution remain unproven. The timestamp reports no accuracy bound or authorship proof.

## Release decision

**NO-GO for publishing the current source as `v1.0.0`.** Preserve the existing immutable Release. The technical candidate is reproducible and verified within the scope above; the exact requested version is irrecoverably occupied by the older source. Do not publish a different version without its explicit approval. Keep G0–G7 states unchanged.
