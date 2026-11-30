# OpenPreprint Kit — technical audit (2026-11-30)

> **Latest readback (2026-12-01, after PR #97):** exact main is `790bf5800a249ffa3ff7cb5df90a9b4e0b00093f`. All nine required CI jobs and the `publish=false` candidate build/fresh-runner offline restore succeeded. Windows 3.10/3.12 logs show the SID, localized trustee, inherited DACL and key-file rejection regressions passing. Exact matrix totals/SKIPs, candidate and artifact hashes, RFC 3161/CRL evidence, T1–T7 determinations, and G0–G7 boundary are in [the post-PR #97 technical audit](TECHNICAL_AUDIT_FOLLOWUP_2026-12-01-POST-PR97.md). Existing immutable v1.0.0 is bound to older source `ed0d79c…` and was not modified.

## Historical scope and fixed basis (2026-11-30; superseded by post-PR #96 follow-up)

This is a bounded engineering audit for a technical software release, governed by [TECHNICAL_RELEASE_POLICY_2026-11-29.md](TECHNICAL_RELEASE_POLICY_2026-11-29.md). The Kit's live `main` was read as `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`. The local repair branch is based on that exact SHA. This report does not rewrite or PASS any G0–G7 gate in [V1_ACCEPTANCE.md](V1_ACCEPTANCE.md).

The immutable Kit `v1.0.0` already exists as Release ID `462307265`, targeting `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. It remains unchanged. The existing tag cannot identify a different source revision. The latest candidate-only workflow run `46296817234` built candidate `v1.0.1` from the old `d709a38` tree, verified RFC 3161 evidence and a fresh-runner offline restore, and skipped publication. Its artifacts expire 2026-12-13. The new local fixes invalidate that candidate as evidence for the new tree.

## Findings and repairs

### F-01 — manuscript directory copy could follow a Windows junction race

The self-application and publication staging paths used `shutil.copytree` after a one-time symlink check. A Windows junction could redirect a research tree after validation and cause files outside the manuscript root to be staged. The publisher then safely read from its own staging directory, which could no longer distinguish tainted bytes.

**Repair:** manuscript staging now enumerates regular files without following symlinks/junctions, applies file-count and aggregate-byte limits, and reopens every input via `research_package.safe_read_bytes` immediately before copying. The same helper is used in both first-paper paths and the generic manuscript publisher. Generic publication re-parses staged metadata and rejects a difference from the metadata previously approved. The first-paper path rechecks the approved author, license, version and supplementary license in staged bytes.

**Regression evidence:** safe nested-file copy passed; a deterministic Windows junction swap between enumeration and safe-read was rejected, and the outside sentinel was absent from staging. An earlier Windows suite on product source commit `2923c554e4d456da9828cf3de11fd859a2710de6` recorded 482 run, 461 passed, 21 skipped, 0 failures/errors (log SHA-256 `c7f51e6bbf289b36758b4e52aaaac71c9a1473a52f1d7ce4c2a8a182ae378884`). The latest exact local Windows run is R217 on commit `260dc98a319f0c68e65ce8e5f2f3f8be8d694619`; see the dedicated section below for its corrected skip accounting.

### F-02 — publication Git blob creation reopened a staged path unsafely

The first-paper publisher used `Path.read_bytes()` after a separate containment check. A parent could be swapped for a junction between the check and open.

**Repair:** Git blobs are now created from bounded `safe_read_bytes` snapshots. A deterministic parent-junction swap regression confirmed no blob API call occurred and no outside sentinel was transmitted.

### F-03 — private observation signing key permissions were not enforced

The observation signing path could invoke OpenSSL without checking private key directory/file ACL or mode, despite private-seal controls.

**Repair:** observation signing validates root containment, protected Windows SID-based DACL and parent directory, or POSIX owner-only permissions before signing. Tests include a safe Windows protected DACL, a broad `BUILTIN\Users` SID read grant rejected before signature generation, and a safe POSIX key. Windows ACL fixtures in the evidence verifier were tightened to model the required DACL.

**Targeted evidence:** 11/11 evidence verification tests passed; 76 related release/package/publisher/observation/hardening tests gave 71 PASS, 5 environment-specific SKIP, 0 FAIL, 0 ERROR before the final manuscript staging regressions. A later work-in-progress full run completed 480/480 execution outcomes (459 PASS, 21 SKIP, zero failures/errors); see the exact-scope caveat above and [local repair evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/LOCAL_REPAIR_README.md).

### F-04 — PDF validation and publication staging reopened different bytes

PDF preflight used a check-then-open path operation, while first-paper and generic publisher staging opened the PDF again after validation. A raced parent junction or replaced file could cause the parser, report hash and staged artifact to refer to different bytes.

**Repair:** `inspect_pdf()` now reads a bounded snapshot through `research_package.safe_read_bytes`. First-paper self-application and publication parse and stage that same byte snapshot; the report hashes that snapshot. Generic publication revalidates its staged bytes and checks them against the owner-retained fingerprint before continuing. A regression confirms reparse-point read failure stops PDF validation.

The earlier complete local Windows suite on product commit `2923c554e4d456da9828cf3de11fd859a2710de6` recorded 482 run, 461 passed, 21 skipped, zero failures/errors. The latest R219 run on exact local commit `df04ae23f01ffa5b622997bd43ade50daf8caa70` is the current Windows acceptance result below. This is one local Windows environment and not cross-OS or hosted evidence. See [local repair evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/LOCAL_REPAIR_README.md).

### F-05 — source archive bytes depended on global Git line-ending configuration

**Finding:** with Git for Windows `core.autocrlf=true`, `git archive` converted tracked text files to CRLF while the release-note asset, read from the fixed commit with `git show`, remained LF. The source ZIP and separate release-note asset were semantically equal after newline normalization, but not byte-identical; source archive output also depended on caller Git configuration.

**Repair:** `software_release.py` now runs `git -c core.autocrlf=false archive`. The software-release fixture explicitly sets `core.autocrlf=true` and asserts that the archive's release-note file is byte-identical to the separate asset.

**Regression evidence:** exact local source `df04ae23f01ffa5b622997bd43ade50daf8caa70`; R219 full suite 482 total / 462 PASS / 20 SKIP / 0 FAIL / 0 ERROR, and R220 software-release module 14/14 PASS. The repaired candidate's notes asset and archived source file matched byte-for-byte. See [R219 evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-local-df04ae2/).

## Exact-source Linux and Lean verification (R204)

A clean exact-source Git clone of `ea327f0e03f0482a12e2c88dc4199c8cb9ced143` was tested in Ubuntu 24.04.4 LTS under WSL2 (same physical PC as Windows). Python 3.12.3: 482 total, 470 PASS, 12 SKIP, 0 FAIL, 0 ERROR. The skips were 2 optional external citation validator checks and 10 Windows-only checks. Exact-clone log SHA-256: `7a4db4d12eb16c724a444641e8835ac1a207532a079345b764bf4d65c2b9d0e3`.

Python 3.10.19: 482 total, 463 PASS, 19 SKIP, 0 failures/errors. Its 19 skips comprise 2 external citation-validator, 7 optional Hypothesis tests, and 10 Windows-only checks. Exact-clone raw log SHA-256: `d6015df958b2fc3196f083182f45b1b54fc5cae899bc57c674578037ff8227d0`. A separate temporary test-copy diagnostic had two CRLF-related launcher failures; the copy origin was not established. It remains preserved and is not counted as exact-source passing evidence.

Lean 4.35.0 built `OpenPreprintFormal` and `GeneratedVectors`; `lake env lean ModelEval.lean` succeeded; vector regeneration caused no diff; differential check matched 33/33. Evidence logs and SHA256SUMS: [R204 evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-ea327f0/linux-wsl2-exact-ea327f0-r204/).
## Windows full-suite and archive reproducibility verification (R213–R220)

R217 is retained as the prior Windows run before F-05. The latest R219 tested exact commit `df04ae23f01ffa5b622997bd43ade50daf8caa70` on Windows 11 Home build 26300 / repository `.venv` CPython 3.12.10 / OpenSSL 3.5.6 with global Git `core.autocrlf=true`: 482 total, 462 PASS, 20 SKIP, 0 FAIL, 0 ERROR (632.976 seconds). Raw log SHA-256 `4b396ccfab46d67e29820029aef8117557468b37c8a89f207672a323802410af`; the environment record SHA-256 is recorded in the R219 manifest. The 20 skips comprise 10 POSIX-only tests, 8 Windows symlink-privilege skips, and 2 opt-in Windows symlink tests requiring `OPK_WINDOWS_SYMLINK_TESTS` plus symlink privilege. `pip check` reported no broken requirements.

R220 reran the software-release module: 14 tests / 14 PASS / 0 SKIP / 0 FAIL / 0 ERROR. Its forced `core.autocrlf=true` fixture verified byte identity between the notes asset, archived notes, and commit blob. R216's earlier launch omitted Git for Windows' OpenSSL directory from process PATH and ended 308 tests / 281 PASS / 16 SKIP / 0 FAIL / 11 ERROR; it is preserved as a setup diagnostic and excluded from acceptance. R214's separate incompatible `bibtexparser 1.4.3` failures/errors are also diagnostic only. Earlier R213/R218 focused launcher logs and R211/R212 WSL logs are retained. See [the local R219 evidence folder](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-local-df04ae2/).

The repaired local `v1.0.1` candidate from `df04ae2…` was built and finalized as a local artifact only. It passed RFC 3161 signature, pinned CA, signed current CRL/full-chain revocation, SHA256SUMS and manifest verification, plus proxy-disabled verification after six assets were copied into a clean restore directory. Its source ZIP SHA-256 is `2ce9b20499bf7480c843b7eca291bc812c27414696ea1cc105b68e93adfeb0b2`, manifest SHA-256 `fe67db48dec1caeb12e541dd5bb84044172c1c4775767e950d4aeafee0fdd0de`; timestamp statement time `2026-11-30T03:03:52Z`. Authorship and public availability are not established. The candidate was not uploaded, has no GitHub attestation or immutable Release, and `v1.0.1` remains an unapproved local label. Artifact digests and offline restore results are in the R219 evidence ledger.

## Open findings / limits

1. The managed Codex Security diff scan previously failed to resolve the worktree HEAD. A new Deep Scan setup validated, but discovery did not start because the parent environment lacks the managed filesystem permission profile required by its read-only worker. No automated scan result is claimed.
2. A separate read-only AI adversarial review covered private sealing/observation ACLs, safe manuscript reads/staging, timestamp chain/revocation, release publication, and relevant tests; it found no confirmed HIGH/CRITICAL in that scope. It noted Windows NTFS hardlink-alias behavior was not dynamically resolved. This AI review is not an independent human audit or an automated scan.
3. The repair has not yet run on GitHub Actions, macOS, or Windows Python 3.10. Local Windows 3.12 R219 and WSL 3.10/3.12 suites pass; WSL and Windows share one physical host. Existing main CI 9/9 and candidate run `46296817234` target older code.
4. The immutable `v1.0.0` is published at older source `ed0d79c…`; this audit freshly verified its GitHub attestation, six anonymous assets, manifest, timestamp and CA/CRL chain. Its attached `RELEASE_NOTES_v1.0.0.md` still incorrectly says no Release has issued. The release page body records the discrepancy, but the immutable note asset cannot be changed. A fixed candidate cannot reuse the occupied tag.
5. Issue #5 latest body reports G0 PARTIAL, G1 BLOCKED, G2 BLOCKED, G3 PARTIAL, G4 BLOCKED, G5 BLOCKED, G6 PARTIAL, G7 BLOCKED; independence remains UNPROVEN. Technical release evidence does not complete these gates.

## H / T / D / C / U record

- **H — falsifiable requirement:** manuscript staging must stay within the selected tree; validation and publication must use the same bytes; source ZIP bytes must be independent of global `core.autocrlf` and byte-match tracked source text and the notes asset.
- **T — tests:** Windows race/ACL regressions; R219 full Windows suite; R220 forced-`core.autocrlf=true` archive regression; local bundle signature/CRL verification and proxy-disabled restore; required exact-head GitHub OS/Python matrices and fresh-runner release candidate after PR.
- **D — observed decision:** F-01–F-05 fixes, Windows R219 and WSL Python 3.10/3.12 suites, and local candidate cryptographic/offline checks pass. Full-source acceptance is not PASS because hosted matrices, automated scan and final exact-main candidate evidence remain outstanding. Local Lean/vector checks pass.
- **C — failure modes:** junction replacement during enumeration/read, broad key ACL, validated metadata replacement, `core.autocrlf` source mutation, missing OpenSSL on PATH, timestamp trust mismatch, and immutable tag collision.
- **U — uncertainty:** a single local Windows host does not establish OS/runner independence. AI code review and CodeQL on old main do not prove zero unresolved HIGH defects; managed scan did not start. Windows NTFS hardlink behavior remains untested. RFC 3161 time is the TSA statement time; no accuracy or authorship claim follows from it.

## Historical decision (2026-11-30; superseded by post-PR #96 follow-up)

**Technical v1.0.0 release: NO-GO on the evidence currently available.** Do not publish from this branch. The repaired code must be reviewed through a PR, pass exact-head required CI, and produce a new candidate/fresh offline verification; version selection is blocked by the already occupied immutable `v1.0.0` tag.
