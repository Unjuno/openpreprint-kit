# Technical audit follow-up — PR #92

Readback: 2026-11-30 UTC. This follow-up supersedes earlier live-state statements in the final audit, acceptance, and readiness reports. Historical test records remain unchanged. The implementation under test is source commit `02ef87f630cfb56aa69dbd844c01f7cbe4460250`; this report/evidence update is documentation-only and causes CI to rerun on its resulting PR head.

## Fixed source and live state

- Kit `main` remains `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`.
- At implementation readback, PR #92 was open at head `02ef87f630cfb56aa69dbd844c01f7cbe4460250`, based on that main. It was mergeable, had no submitted review, and was not yet merged. This follow-up adds only audit/evidence documentation; the new PR head and CI status must be read back after push.
- All PR-associated checks for the implementation head returned by `gh pr checks 92` were green. No branch-protection rule currently requires an approval.
- The independent workflow evidence and test skip ledger are recorded in [PR #92 regression evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/pr92-02ef87f/README.md).
- No new Kit Release was made. Existing immutable Kit `v1.0.0` Release ID `462307265` still targets `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. It cannot be reused or modified to point at the repaired source.

## Security defect found and repaired

During manual review of the safe research-file boundary, an external private file was hard-linked to a repository-relative alias. On Windows, the pre-fix `safe_read_bytes` accepted that alias and returned the sentinel contents. POSIX `O_NOFOLLOW` likewise prevents symlink traversal but does not distinguish a file with another hard-link name.

The exact PR head checks the opened file's link count and rejects multiple hard links: `GetFileInformationByHandle` on Windows and `fstat` on POSIX. The same negative case passed on Ubuntu, Windows 3.10/3.12, and macOS 3.10/3.12 exact-head full-suite jobs. No unresolved HIGH/CRITICAL finding is known in the reviewed patch scope. This is an AI engineering review plus automated CI/CodeQL, not an independent human security audit.

The Codex Security setup validator accepted the exact worktree and base/head, but the managed diff scan again failed at startup with: “Review changes requires a non-bare Git worktree with a resolvable HEAD.” It is recorded as **not completed**, not as a clean scan. CodeQL Python passed on the exact head.

## Exact-head test results

| Exact PR-head environment | Total | PASS | SKIP | FAIL | ERROR |
|---|---:|---:|---:|---:|---:|
| Ubuntu Linux, CPython 3.12 full suite | 483 | 473 | 10 | 0 | 0 |
| Windows, CPython 3.10 full suite | 483 | 466 | 17 | 0 | 0 |
| Windows, CPython 3.12 full suite | 483 | 473 | 10 | 0 | 0 |
| macOS, CPython 3.10 full suite | 483 | 466 | 17 | 0 | 0 |
| macOS, CPython 3.12 full suite | 483 | 473 | 10 | 0 | 0 |

All five full-suite jobs reported 0 failures and 0 errors. Linux ran the full audit at Python 3.12; the Linux validation workflow separately passed at Python 3.10 and 3.12. The 10 skips on Windows 3.12 are POSIX-specific checks; the 10 skips on Linux/macOS are Windows ACL, Win32 handle, and junction checks. The extra 7 skips in Python 3.10 are Hypothesis property tests because that test-only dependency is installed for Python 3.12, where those tests run. Local Windows R221 additionally skipped 8 symbolic-link cases due to missing local privilege and 2 opt-in symlink cases; its reason-specific ledger is in the linked evidence README.

Exact-head workflows: [quality and OS regression](https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935827), [Python validation](https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935523), [Lean](https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935536), [CodeQL Python](https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935645), [first-paper self-application](https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935655), and [read-only published-paper verification/fresh offline restore](https://github.com/Unjuno/openpreprint-kit/actions/runs/46422935488). All completed successfully.

Local Windows 11 Home build 26300 / CPython 3.12.10 / OpenSSL 3.5.6 full suite ran 483 tests: 463 PASS, 20 SKIP, 0 FAIL, 0 ERROR, with `core.autocrlf=true`. The log SHA-256 is `42b6080b34a1fe64c327be9020d94a9812b12cc53c164979ecac877c915f61bc`. That full run preceded the final POSIX-only `st_nlink` addition; the final code subsequently passed all hosted platform/Python jobs and a local 7/7 focused regression rerun. An earlier local setup run omitted OpenSSL from PATH and produced 11 class-setup errors; it is retained as a setup diagnostic and excluded.

## Current T1–T7 decision

| Gate | Result | Reason |
|---|---|---|
| T1 — required technical features | **PASS on PR candidate** | Security, staging, PDF, release-bundle, self-application and regression checks pass on exact PR head; final main verification remains part of T7. |
| T2 — applicable OS/Python matrix | **PASS on PR candidate** | Exact-head Ubuntu, Windows and macOS suites passed; Python 3.10/3.12 validation and Windows/macOS regression jobs passed. Skip accounting is above. |
| T3 — no known unresolved CRITICAL/HIGH defects | **PASS for known findings in reviewed scope** | The reproduced hard-link read boundary defect is fixed and regression-tested; no open CRITICAL/HIGH issue is known. Managed scan did not start, and no independent human audit is claimed. |
| T4 — integrity, RFC 3161, attestations, anonymous download, offline restore | **PARTIAL** | Exact-head self-application and fresh offline restore for the already-published paper pass. A Kit release candidate from the final merged main, its attestation, anonymous asset readback and clean offline restore do not yet exist. |
| T5 — Lean and differential vectors | **PASS on PR candidate** | Hosted Lean workflow passed on exact PR head; prior local 33/33 differential record remains supplemental. |
| T6 — dependency/workflow/asset/version consistency | **FAIL for requested v1.0.0** | That exact immutable tag already points to older source. A new version is required; no alternate SemVer has been approved. |
| T7 — fixed final main SHA and distribution | **BLOCKED** | PR #92 is not merged and no exact-final-main Kit candidate package/readback exists. |

**Technical Release decision: NO-GO for a new Release at this time.** The above PASS results apply to the PR candidate only, not to main or a published successor Release. The version collision is not resolved by rewriting the existing immutable release.

## Gates and residual work

Issue #5 remains the G0–G7 acceptance record. Its latest body still records G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED, and independence UNPROVEN. This follow-up changes none of those statuses or criteria. It records technical evidence only.

FACT: exact PR-head CI passed and the hard-link defect was reproduced and fixed.  
FAIL: the requested `v1.0.0` cannot represent the repaired code because that immutable tag is occupied.  
UNKNOWN: no independent external security audit or human code review is recorded; the managed security scan did not start.  
BLOCKED: merge and exact-main candidate/readback remain; the owner must select an unused version before issuing a successor Release.

No PR merge, tag creation, Release publication, or modification to existing immutable Releases has occurred as of this readback.
