# Ticket 002: Own standard paths in integration workstream

- **ID**: ticket-002
- **Owner**: agent:antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-26

## Goal and scope

Assign `dsl-manifest.json`, `pcb-standard.json`, `schemas/**`, `examples/**`, and `scripts/validate.{py,sh}` to `coordination.workstreams.integration.ownedPaths` in `.governance/manifest.json` so standard artifacts can be updated through governed tickets (clearing `GOV-WORKSTREAM-005`).

## Acceptance criteria

- [x] AC-01: `.governance/manifest.json` assigns standard paths to `integration` with zero workstream overlap.
- [x] AC-02: `./project/governance-check.sh` passes with 0 errors and 0 warnings.
