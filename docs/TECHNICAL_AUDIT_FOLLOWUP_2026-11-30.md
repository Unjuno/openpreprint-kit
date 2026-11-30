# Technical audit follow-up — PR #92 and merged main

Readback: 2026-11-30 UTC. This follow-up supersedes earlier live-state statements in the final audit, acceptance, and readiness reports. Historical test records remain unchanged. It records the repaired implementation, PR checks, main merge, and the incomplete exact-main rerun. A new Kit Release has not been made.

## Fixed source and current GitHub state

- Kit `main` is merge commit `cf59442a1b2bd33c59cfd25b69ccead00ed0f37e` (PR #92, merged 2026-11-30 13:31:25 UTC). The merge tree `838ede2bd1224f867ac9f6ba3f5753a8dc31cd8e` is byte-for-byte the same Git tree as PR head `02b5e2d12f1306dc874c5d96ac75e5eab22f3dfd`; implementation commit `02ef87f630cfb56aa69dbd844c01f7cbe4460250` is included.
- PR #92 exact-head checks all passed, including the 483-test OS matrix, CodeQL, Lean, self-application, and fresh offline restore. The final push-event duplicate macOS 3.12 job also passed after Runner delay.
- On merge SHA `cf59442…`, Validate Python 3.10/3.12, CodeQL, Lean, self-application, Windows 3.10/3.12, Linux audit, and macOS 3.12 passed. Main macOS 3.10 was initially cancelled before a runner was assigned (no job log); a retry remains queued. It is not counted as a pass. The exact PR tree's macOS 3.10 job did pass.
- At current live readback, open GitHub Dependabot alerts: 0; open Code Scanning alerts: 0. The managed Codex Security diff scan did not start; zero GitHub alerts do not establish an independent audit.
- The exact-head tests and reason-specific skip ledger are recorded in [PR #92 regression evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/pr92-02ef87f/README.md). PR run IDs: [quality and OS regression 46425783844](https://github.com/Unjuno/openpreprint-kit/actions/runs/46425783844), [Python validation 46425784061](https://github.com/Unjuno/openpreprint-kit/actions/runs/46425784061), [Lean 46425783951](https://github.com/Unjuno/openpreprint-kit/actions/runs/46425783951), [CodeQL Python 46425783946](https://github.com/Unjuno/openpreprint-kit/actions/runs/46425783946), [self-application 46425783942](https://github.com/Unjuno/openpreprint-kit/actions/runs/46425783942), and [published-paper retrieval/fresh offline restore 46425783964](https://github.com/Unjuno/openpreprint-kit/actions/runs/46425783964). All are successful for the PR head.
- Existing immutable Kit `v1.0.0`, Release ID `462307265`, targets older source `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. It remains unchanged and cannot be reused. The old candidate-only run `46296817234` is based on `d709a38…` and is not evidence for the repair.

## Security defect found and repaired

During manual review of the safe research-file boundary, an external private file was hard-linked to a repository-relative alias. On Windows, the pre-fix `safe_read_bytes` accepted that alias and returned the sentinel contents. POSIX `O_NOFOLLOW` likewise prevents symlink traversal but does not distinguish a file with another hard-link name.

The fix checks the opened file's link count and rejects multiple hard links: `GetFileInformationByHandle` on Windows and `fstat` on POSIX. The regression passed on Ubuntu, Windows 3.10/3.12, and macOS 3.10/3.12 in the exact PR-head matrix. The managed Codex Security setup validator accepted the worktree, but the scan failed at startup with “Review changes requires a non-bare Git worktree with a resolvable HEAD.” It is **not completed**, not clean. GitHub Code Scanning and Dependabot currently report zero open alerts. No independent human security audit is claimed.

## Exact PR-tree test results

| Environment | Total | PASS | SKIP | FAIL | ERROR |
|---|---:|---:|---:|---:|---:|
| Ubuntu Linux, CPython 3.12 full suite | 483 | 473 | 10 | 0 | 0 |
| Windows, CPython 3.10 full suite | 483 | 466 | 17 | 0 | 0 |
| Windows, CPython 3.12 full suite | 483 | 473 | 10 | 0 | 0 |
| macOS, CPython 3.10 full suite | 483 | 466 | 17 | 0 | 0 |
| macOS, CPython 3.12 full suite | 483 | 473 | 10 | 0 | 0 |

The 10 Windows 3.12 skips are POSIX-only checks. The 10 Linux/macOS skips are Windows ACL, Win32 handle, and junction-specific checks. The additional 7 skips in Python 3.10 are Hypothesis property tests; that test-only dependency is installed in the Python 3.12 jobs. Linux validation separately passed Python 3.10 and 3.12. Local Windows R221 ran 483 tests: 463 PASS, 20 SKIP, 0 FAIL, 0 ERROR; 8 symlink cases lacked local privilege and 2 opt-in symlink cases required `OPK_WINDOWS_SYMLINK_TESTS` plus privilege. Its log SHA-256 is `42b6080b34a1fe64c327be9020d94a9812b12cc53c164979ecac877c915f61bc`. An earlier setup diagnostic omitted OpenSSL from PATH and produced 11 setup errors; it is retained but excluded.

## Technical gates T1–T7

| Gate | Result | Evidence and boundary |
|---|---|---|
| T1 — required technical features | **PASS on PR tree** | Hard-link, staging, PDF, release-bundle and self-application regressions passed; main has the same tree. |
| T2 — applicable OS/Python matrix | **PASS on PR tree; main retry pending** | Exact PR tree passed Ubuntu, Windows, and macOS full-suite matrix, plus Python 3.10/3.12 validation. On main SHA, macOS 3.10 retry is still queued; all other listed main jobs passed. |
| T3 — no known unresolved CRITICAL/HIGH defects | **PASS for known findings in reviewed scope** | Reproduced hard-link flaw is fixed; zero open Dependabot and Code Scanning alerts. Managed scan did not start; no independent human audit is claimed. |
| T4 — integrity, RFC 3161, attestations, anonymous download, offline restore | **PARTIAL** | First-paper self-application, published-paper verification, and fresh offline restore passed. A Kit candidate from final main, its attestation, anonymous asset readback, and restore have not yet been produced. |
| T5 — Lean and differential vectors | **PASS on PR tree** | Hosted Lean passed on PR head and main. Prior local 33/33 differential record remains supplemental. |
| T6 — dependency/workflow/asset/version consistency | **FAIL for reusing v1.0.0** | The immutable version already identifies older code. No successor version has been selected for publication. |
| T7 — fixed final main SHA and distribution | **PARTIAL / pending** | PR #92 is merged and main SHA is fixed, but the main macOS 3.10 retry and exact-main candidate workflow/readback are incomplete. |

**Technical Release decision: NO-GO pending completion of the main retry and candidate proof.** The requested `v1.0.0` cannot represent the repaired tree because that immutable tag is occupied. No existing Release was modified and no new Release was published.

## G0–G7 and residual work

Issue #5 remains the formal G0–G7 acceptance record. At its last body readback, G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED, independence UNPROVEN. This technical report does not change any gate or criterion. Academic review, external audit, independent observation/custody, and long-term preservation remain separate assurance work.

**FACT:** PR #92 merged; main is `cf59442…`; the repaired tree passed the exact PR CI matrix; most main SHA checks passed.
**FAIL:** the existing immutable `v1.0.0` cannot be reused for the repaired source.
**UNKNOWN:** no independent external security audit; the managed diff scan did not start.
**BLOCKED:** main macOS 3.10 retry is queued; final-main candidate/attestation/anonymous download/offline restore are absent; successor SemVer selection remains unapproved.
