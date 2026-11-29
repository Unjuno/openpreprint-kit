# OpenPreprint Kit — Technical Audit

**State:** candidate audit; not a release authorization.
**Readback date:** 2026-11-29 JST.
**Fixed main before candidate changes:** `39346736ce91371b957ddbfa9b045cbe9409494f`.
**Evidence candidate:** PR #80 head `89095e03583722e529aa2ad9a69b780b775e2978`.
**Release status:** no Kit `v1.0.0` Release exists.

This report evaluates the Kit software against [`TECHNICAL_RELEASE_POLICY_2026-11-29.md`](TECHNICAL_RELEASE_POLICY_2026-11-29.md). G0–G7 remain separate and retain the statuses recorded in [`RELEASE_READINESS.md`](RELEASE_READINESS.md). This is an owner-directed engineering audit, not an independent human security audit, academic peer review, or long-term custody certification.

## H / T / D / C / U record

Each finding uses the requested falsifiable format: **H**ypothesis, **T**est, **D**ata, **C**onclusion, **U**ncertainty.

### H1 — Release and package identity

- **H:** A release package identifies one exact source commit and detects changed or incomplete assets.
- **T:** Main CI and PR #80 CI; self-application; offline preservation restore; anonymous asset readback; asset manifest and separate paper fingerprint checks.
- **D:** Main SHA `39346736ce91371b957ddbfa9b045cbe9409494f` has all 7/7 required workflows successful (Validate, Quality, CodeQL, Lean). PR #80 head `89095e03583722e529aa2ad9a69b780b775e2978` has 18/18 checks successful. Its hosted read-only workflow downloaded 55/55 assets from five immutable Releases and SHA-256 checked them; a fresh GitHub-hosted Linux runner restored 5/5 preservation archives with proxies blocked and byte-compared the assets. Source run [46208897072](https://github.com/Unjuno/openpreprint-kit/actions/runs/46208897072); raw-log SHA-256 `A36D602F58C7C48CBA84DC9A5CFACB7F18B2DDED8107FDC277B13D2D23AF3C90`.
- **C:** The tested release and preservation paths detect corruption and bind evidence to source/release identities for the exercised inputs.
- **U:** A Kit software Release has not yet been built or published, so post-publication verification of its own assets remains outstanding.

### H2 — Cryptographic timestamp and revocation checks

- **H:** The verifier accepts only an RFC 3161 proof that matches the manifest digest, request nonce and policy, under an explicitly pinned CA and currently valid signed CRLs.
- **T:** First-paper live timestamp and separate-runner workflows; PR #80 readback of all five immutable paper Releases; existing positive and negative regression tests.
- **D:** PR #80 run `46208897072` reports five successful RFC 3161 verifications with the pinned FreeTSA CA, certificate chain and current CRL, and five offline restores on a fresh runner. The first-paper self-application run `46208897055` reports `verdict=PASS`, a 187,504-byte, 3-page PDF, four negative cases rejected, and an unapproved draft rejected. This workflow did not publish a Release.
- **C:** The cryptographic verification workflow passed on the recorded candidate for the real published paper bundles and the approved manuscript self-application.
- **U:** Current CRL checking is not historical archival validation; TSA time is not proof of authorship, independent review, or public-availability time.

### H3 — Secret key access control

- **H:** Private record keys are created with least-privilege ACLs and are rejected if their access controls later become broad or unknown.
- **T:** Windows SID-based ACL positive and negative tests (including broad-read and inherited ACE rejection); POSIX permission test; safe-key creation and verification tests.
- **D:** Main and PR #80 CI previously exercised creation-time tests on Windows. During this audit, review found the verification path did not re-check permissions after key creation. The candidate change now checks Windows DACLs by SID and POSIX owner/mode before reading the key and adds regression tests. The two focused Windows cases (safe create-and-verify; unsafe broad-read SID rejected during verify) passed locally: `2 tests, 0 failures, 0 errors`, log SHA-256 `4A27BA406E1F8EF812FB4860100AAAB128954772A5107E449E84A4A5E0081900`. The POSIX negative test correctly skips on Windows and still needs Linux CI.
- **C:** The focused Windows regression passes. Full candidate CI and Linux execution of the POSIX case are still required before this hypothesis is accepted.
- **U:** Same-user or administrator compromise remains outside the protection supplied by filesystem ACLs.

### H4 — Security findings and exposure

- **H:** No known unresolved CRITICAL/HIGH issue remains in the tested candidate.
- **T:** CodeQL and GitHub alert readback, dependency lock checks, publication-path review, direct source review of timestamp verification, release preflight, preservation restore, release manifest verification, and private-key handling.
- **D:** At readback, open CodeQL, Dependabot and secret-scanning alert counts were each `0` on main. Main CodeQL run `45997741879` succeeded. The Kit’s repository-scoped immutable Release endpoint returned `{"enabled":true,"enforced_by_owner":false}`. Review discovered the key-verification permission defect above; a fix is pending validation.
- **C:** The previous main does **not** satisfy this hypothesis until the ACL fix passes. No alert count is a substitute for source review. No unresolved CRITICAL/HIGH finding is currently recorded after the candidate fix, but this conclusion is provisional until CI and the remaining manual review finish.
- **U:** The managed Deep Scan worker did not start because it requires a managed filesystem permission profile unavailable in this session. That scan was not represented as completed. The audit does not claim external security certification.

### H5 — Cross-platform behavior

- **H:** Applicable required tests pass on Python 3.10/3.12 and Windows, Linux and macOS; each skip is exercised on a platform where it applies.
- **T:** Exact-head PR #80 platform CI and local Windows locked-dependency suite.
- **D:** PR #80 head: Windows 3.12 `444 tests, 438 passed, 6 skipped, 0 failed, 0 errors`; macOS 3.12 `444/438/6/0/0`; Linux audit/Python 3.12 `444/438/6/0/0`; Python 3.10 `444/431/13/0/0`. Windows skips the six POSIX launcher cases; Linux/macOS skip the six Windows ACL/junction/Win32 cases; Python 3.10 additionally skips seven optional Hypothesis cases, which run under Python 3.12. Local locked Windows run on main source: `441 tests, 425 passed, 16 skipped, 0 failed, 0 errors`; 10 skips were local Windows symlink-privilege cases and 6 were POSIX-only. On the GitHub Windows runner, the six POSIX cases skip and the Windows-only ACL/symlink cases execute. Raw PR platform-log SHA-256: Quality `6447A70E3924D04573BF7F6E5658511755F98E9037080A064ECF54C5446679A1`; Validate `C5D742B5EA2E282C3AF45406246DA725702A495A827F35B2780544834A4C0090`; local locked suite `3C4327F6DB6D5AD100184ACE8904407A50E60862023D641A6A482916E73211F2`.
- **C:** Cross-platform CI results are internally consistent and each skip category has a supporting environment. The new ACL verification fix still needs a fresh PR run.
- **U:** Local Windows privilege-dependent symlink cases cannot be executed in the current interactive session; the Windows-hosted CI exercises them.

### H6 — Formal vector consistency

- **H:** Lean proofs and Python/Lean differential vectors agree for the checked corpus.
- **T:** Main Lean workflow and PR #80 exact-head Lean workflow.
- **D:** Main Lean run `45997741914` and PR #80 Lean run `46208897268` succeeded. The workflow checks `33/33` vectors and rejects `sorry`, `admit`, and `axiom` in the checked Lean source.
- **C:** The formal-vector criterion passes for the checked corpus.
- **U:** The Lean proof does not formally verify the production Python implementation.

## Observed setup failure retained

The first local Windows test attempt used globally installed packages rather than the repository's hash-locked dependencies. It produced `8 failures, 8 errors, 16 skips` because installed `bibtexparser==1.4.3` lacked the `bibtexparser.parse_string` API required by the locked `bibtexparser2.1.0`. This is a real failed run and is retained at `outputs/technical-audit-2026-11-29/windows-main-3934673-unittest.log` (SHA-256 `2BE0878F530B073EBECDAE70D72046F2928C0E877485DFFF79E5A8E13ABD2673`). It is classified as an environment/dependency mismatch, not a product pass. Re-running with all project lock files installed using `--require-hashes` gave the clean 441-test result recorded under H5. Do not delete or relabel the failed log.

## Limitations and open work

- PR #80, #79, #81 and dependency updates #75/#76 are not part of main yet. Their green checks do not equal a final-main result.
- A current exact-SHA technical audit and acceptance result must be regenerated after the key-permission fix and PR integration.
- The software source Release needs its own deterministic archive, `SHA256SUMS`, RFC 3161 evidence, immutable Release attestation, anonymous asset readback and restore evidence. Kit Releases are currently empty.
- No external human audit, academic peer review, independent custody, authorship proof, scientific correctness, or long-term availability is claimed. G0–G7 findings stay separate and visible.
