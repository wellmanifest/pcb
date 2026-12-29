# Ticket 008: Register `operations/dockuri.json` for `wellmanifest/pcb`

- **ID**: ticket-008
- **Owner**: agent:antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: VALIDATION
- **Created**: 2026-12-29

## Goal and scope

- Added closed, read-only, catalog-only `operations/dockuri.json` (`wellmanifest.dockuri/manifest/v1`, `grants_execution_authority: false`) declaring `pcb_validate_standard` (`proc://wellmanifest-pcb/standard/validate/v1`, `effects: ["read"]`, `runtimeRef: "scripts/validate.py:main"`, `outputSchema: {"type": "integer"}`).
- Added `operations/test_dockuri_manifest.py` verifying strict JSON uniqueness, secret/path hygiene, closed schemas, callable resolution, signature compatibility, and live `main() == 0` invocation.

## Acceptance criteria

- [x] AC-01: `ruff check operations/test_dockuri_manifest.py` -> `All checks passed!`; `python3 -B scripts/validate.py` -> exit `0` (version `1.23.0`, 33 rules, 20 operations, 30 diagnostics, 25 digests); `python3 -B -m unittest discover -s operations -q` -> `Ran 2 tests in 0.139s` / `OK`.
