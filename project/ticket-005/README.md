# Ticket 005: Pin the DSL manifest to a published revision

- **ID**: ticket-005
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-26

## Goal and scope

Scope task `wellmanifest/pcb/manifest-migration-01`. The manifest points at `wellmanifest.dev`, which no longer answers, and names no revision of the DSL standard.
Use the live address on `wellmanifest.com` and lock `wellmanifest/dsl@c9b44856`. The `$id`s of the repository's own
schemas stay as they are.

## Acceptance criteria

- [x] AC-01: The manifest has no errors against the schema revision it names, and `dsl_check.py validate` from that revision passes.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

<!-- ticket-radar:start -->
## Ticket Radar

Initial planned-scope estimate; advisory only, not execution or merge approval.

| Measure | Initial assessment |
| --- | --- |
| Impact score | 40/100 |
| Complexity | M |
| Estimated effort | 40 min |
| Planning budget | 30 min |
| Split recommended | yes |

Diagnostics: RADAR-ACCEPTANCE-MISSING, RADAR-BUDGET-EXCEEDED.
<!-- ticket-radar:end -->
