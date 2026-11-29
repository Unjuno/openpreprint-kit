# PR #83 hosted CI evidence

Captured from GitHub Actions on 2026-11-29 for PR #83 exact head `83defb393d74870a968fbf6374bf4042ac80518b` (base main `2380fcc46d8b4108f1a0862b9bf394437cb626ca`). This is PR candidate evidence; it is not evidence for a final main SHA or a Kit software Release.

## Run and job identifiers

Primary quality run: [46255853401](https://github.com/Unjuno/openpreprint-kit/actions/runs/46255853401), artifact `tested-source-83defb393d74870a968fbf6374bf4042ac80518b` (artifact ID `15307858662`). Duplicate push/PR-event run: [46255855234](https://github.com/Unjuno/openpreprint-kit/actions/runs/46255855234). Other successful checks include validate runs `46255853400` and `46255855225`; Lean runs `46255853397` and `46255855320`; CodeQL Python `46255855204`; GitHub CodeQL `141324416660`; self-application `46255855212`; timestamp/fresh verify `46255855219`; paper release readback/offline restore `46255855202`.

| Runner / Python | Job ID | Tests | PASS | SKIP | FAIL | ERROR | Raw log |
|---|---:|---:|---:|---:|---:|---:|---|
| Windows / 3.10 | 141324175947 | 464 | 448 | 16 | 0 | 0 | `windows-3.10.log` |
| Windows / 3.12 | 141324175753 | 464 | 455 | 9 | 0 | 0 | `windows-3.12.log` |
| macOS / 3.10 | 141324175936 | 464 | 449 | 15 | 0 | 0 | `macos-3.10.log` |
| macOS / 3.12 | 141324175969 | 464 | 456 | 8 | 0 | 0 | `macos-3.12.log` |
| Ubuntu audit / 3.12 | 141324175945 | 464 | 456 | 8 | 0 | 0 | `test-results.txt` |

All five captured full-suite jobs exit successfully. Each total is `PASS + SKIP`; SKIP is never counted as PASS.

## Skip reasons and applicable runners

- Windows runs skip six POSIX shell-launcher tests and three POSIX filesystem-mode tests. They run on Linux/macOS. Windows 3.10 also skips seven Hypothesis property tests because the pinned optional test dependency is unavailable on Python 3.10 under the lock policy; those tests run on Python 3.12 (Windows/macOS/Linux audit).
- macOS and Linux skip five Windows DACL/ACL tests and three Win32/junction tests. These are Windows-only and run on both Windows matrix versions. The localized trustee display-name scenario, broad-read SID denial, inherited broad ACE denial, unknown trustee rejection, safe ACL case and verify-time recheck are included in the Windows suite.
- The first four runner totals and skip names are in the raw Actions job logs; Linux exact total is in `test-results.txt`.

## Historical failure retained

`windows-3.10-prior-failure-5ad40e7.log` is intentionally preserved as a failed diagnostic from an earlier commit/run, not as a current failure. It records Windows 3.10 `464 tests`, `failures=4`, `errors=17`, `skipped=13`. The traced cause was PowerShell `Microsoft.PowerShell.Security` module resolution (`InvalidOperation/Import-Module/FormatXmlUpdateException,Microsoft.PowerShell.Commands.ImportModuleCommand`). The later fix pins import to the built-in module manifest under `$PSHOME` and restricts module search to the Windows built-in modules directory. The exact current PR head runs Windows 3.10 and 3.12 successfully (job IDs above).

## SHA-256

The artifact source ZIP SHA-256 is `a7e66010fc69c4dc558c24915008a10cba06a3dd1b056995df45221d277110bc`, recorded in `SHA256SUMS`. Raw logs: Windows 3.10 `8e028b2e5e440538057653285845dde6f9e8663bf12d835926d302803c4e1614`; Windows 3.12 `65a0be334a6511f4f351f53ddd4b993ff52a0ee5856563458465288dc75722f2`; macOS 3.10 `09402afa3f5daf016de2eeff9489af9c3887bb111556ec666dae484bb2cf7702`; macOS 3.12 `72f6e88adfd96d6926ca7d51c1a9fae0f1f3cfe01f0d0f4fba851758d8f35279`; Linux `f7c9132dfe5326256f2d581f5cd31a8487d920c6fcbd6cdf08b97a92575a797c`.

## Limits

The self-application, timestamp/fresh verification, and public readback workflows here validate the existing first-paper release flows; they do not constitute the Kit software `v1.0.0` candidate build, publish, attestation or public asset verification. PR #83 remains unmerged at capture. No independent human security audit, academic peer review or long-term custody is claimed.
