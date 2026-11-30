# OpenPreprint Kit — technical audit (2026-11-30)

## Scope and fixed basis

This is a bounded engineering audit for a technical software release, governed by [TECHNICAL_RELEASE_POLICY_2026-11-29.md](TECHNICAL_RELEASE_POLICY_2026-11-29.md). The Kit's live `main` was read as `d709a38b83827ee0a7bf56a53c114cfe0326b9ea`. The local repair branch is based on that exact SHA. This report does not rewrite or PASS any G0–G7 gate in [V1_ACCEPTANCE.md](V1_ACCEPTANCE.md).

The immutable Kit `v1.0.0` already exists as Release ID `462307265`, targeting `ed0d79c368ca4a8a0c6d3a175608d2a5a5612e25`. It remains unchanged. The existing tag cannot identify a different source revision. The latest candidate-only workflow run `46296817234` built candidate `v1.0.1` from the old `d709a38` tree, verified RFC 3161 evidence and a fresh-runner offline restore, and skipped publication. Its artifacts expire 2026-12-13. The new local fixes invalidate that candidate as evidence for the new tree.

## Findings and repairs

### F-01 — manuscript directory copy could follow a Windows junction race

The self-application and publication staging paths used `shutil.copytree` after a one-time symlink check. A Windows junction could redirect a research tree after validation and cause files outside the manuscript root to be staged. The publisher then safely read from its own staging directory, which could no longer distinguish tainted bytes.

**Repair:** manuscript staging now enumerates regular files without following symlinks/junctions, applies file-count and aggregate-byte limits, and reopens every input via `research_package.safe_read_bytes` immediately before copying. The same helper is used in both first-paper paths and the generic manuscript publisher. Generic publication re-parses staged metadata and rejects a difference from the metadata previously approved. The first-paper path rechecks the approved author, license, version and supplementary license in staged bytes.

**Regression evidence:** safe nested-file copy passed; a deterministic Windows junction swap between enumeration and safe-read was rejected, and the outside sentinel was absent from staging. Final local Windows 11 build 26300 / CPython 3.12.10 / OpenSSL 3.5.6 full suite: 482 run, 461 passed, 21 skipped, 0 failures/errors on tested source commit `2923c554e4d456da9828cf3de11fd859a2710de6`. Log SHA-256: `c7f51e6bbf289b36758b4e52aaaac71c9a1473a52f1d7ce4c2a8a182ae378884`. The exact skip names and reasons are in that raw log and the JSON evidence ledger. Focused PDF/publisher/hardening regressions: 28/28 passed.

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

The complete local Windows suite passed on commit `2923c554e4d456da9828cf3de11fd859a2710de6`: 482 run, 461 passed, 21 skipped, zero failures/errors. This is one local Windows environment and not cross-OS or hosted evidence. See [local repair evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/LOCAL_REPAIR_README.md).

## Exact-source Linux and Lean verification (R204)

A clean exact-source Git clone of `ea327f0e03f0482a12e2c88dc4199c8cb9ced143` was tested in Ubuntu 24.04.4 LTS under WSL2 (same physical PC as Windows). Python 3.12.3: 482 total, 470 PASS, 12 SKIP, 0 FAIL, 0 ERROR. The skips were 2 optional external citation validator checks and 10 Windows-only checks. Exact-clone log SHA-256: `7a4db4d12eb16c724a444641e8835ac1a207532a079345b764bf4d65c2b9d0e3`.

Python 3.10.19: 482 total, 463 PASS, 19 SKIP, 0 failures/errors. Its 19 skips comprise 2 external citation-validator, 7 optional Hypothesis tests, and 10 Windows-only checks. Exact-clone raw log SHA-256: `d6015df958b2fc3196f083182f45b1b54fc5cae899bc57c674578037ff8227d0`. A separate archive-derived diagnostic had two CRLF-related launcher failures and remains preserved; it is not counted as exact-source passing evidence.

Lean 4.35.0 built `OpenPreprintFormal` and `GeneratedVectors`; `lake env lean ModelEval.lean` succeeded; vector regeneration caused no diff; differential check matched 33/33. Evidence logs and SHA256SUMS: [R204 evidence](../evidence/acceptance/technical-final-d709a38-2026-11-30/candidate-v1.0.1-ea327f0/linux-wsl2-exact-ea327f0-r204/).
## Open findings / limits

1. The managed Codex Security diff scan did not run: its service rejected the worktree because it could not resolve a non-bare Git `HEAD`. Per the security tool's operating instructions, this was not replaced with a shell-authored scan result. Manual review and repository CodeQL evidence are separate; no claim of completed automated independent security assessment is made.
2. The fixed code has not yet run on GitHub Actions or macOS. Local Linux evidence exists on WSL2 for Python 3.12 (same physical machine as Windows). A local source candidate was timestamped and restored offline at `3ccf5ef…`, but this is not hosted CI, an attestation, public immutable release, or anonymous readback. The successful 9/9 main checks and candidate run `46296817234` target pre-fix `d709a38`.
3. The 482-test local Windows suite completed. Windows 11 is one physical environment and does not substitute for hosted Windows Server/macOS/Linux runs; 21 local tests were skipped for documented platform/privilege reasons.
4. The source tag `v1.0.0` is occupied by an immutable older build. A new release needs a new version and explicit owner approval of that exact version. No tag or Release was created by this audit.
5. Issue #5 currently records G0–G5 PARTIAL and G6–G7 BLOCKED, with independence UNPROVEN. Technical fixes do not complete G0–G7.

## H / T / D / C / U record

- **H — falsifiable requirement:** manuscript files copied into a publication stage must be regular, bounded files under the selected manuscript tree; a raced junction must never stage or transmit bytes from outside.
- **T — tests:** Windows focused staging regressions and publisher integration; Windows full suite; after PR creation, GitHub Python 3.10/3.12 and Windows/Linux/macOS required matrices; exact-SHA candidate build and fresh offline restore.
- **D — observed decision:** F-01/F-02/F-03/F-04 repairs and the full Windows suite pass locally. Full-source acceptance is not yet PASS because hosted matrices, managed scan, and final exact-main candidate evidence remain outstanding. Local WSL Python 3.10/3.12 and Lean checks pass.
- **C — failure modes:** junction replacement during enumeration/read, wide key ACL, replacement of validated metadata, missing OpenSSL on PATH, timestamp trust mismatch, and immutable tag collision.
- **U — uncertainty:** a single local Windows host does not establish OS/runner independence. CodeQL success on the old main SHA and the incomplete managed scan do not establish zero unresolved HIGH defects on the repaired tree. RFC 3161 time is the TSA statement time; no accuracy or authorship claim follows from it.

## Decision

**Technical v1.0.0 release: NO-GO on the evidence currently available.** Do not publish from this branch. The repaired code must be reviewed through a PR, pass exact-head required CI, and produce a new candidate/fresh offline verification; version selection is blocked by the already occupied immutable `v1.0.0` tag.
