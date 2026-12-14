# ADR: Separate Persisted State, Project Stage, Seed Version, and Handoff Revision

**Status:** Proposed, not accepted.  
**Date:** 2026-12-14  
**Scope:** Naming and handoff metadata only. This ADR does not edit `MASTER.md` or `STATE.json`.

## Context

The repository currently uses several similar identifiers for different purposes:

- `STATE.json` has `tid=s18-001`, `step=11`, and `op=handoff`.
- `MASTER.md` uses a pointer format and describes project stages `1-5`.
- Commit and handoff text has used seed labels such as `v4`, `v8`, `v18`, and file-local labels `handoff-proposal-003/004`.
- Proposal and exchange logs need a stable way to identify the compact seed they used.

Treating `step`, official seed `vN`, and file-local handoff revision as the same identifier risks overwriting state or misreading project history.

## Decision

Adopt separate namespaces:

| Namespace | Meaning | Example | Persisted location |
|---|---|---|---|
| Task/state ID | Stable project identifier and operation | `tid=s18-001`, `op=handoff` | `STATE.json` |
| Project stage | Ordered implementation phase | `step=11` | `STATE.json` |
| Seed generation | Incremented canonical seed format/state generation | `vN` | `STATE.json` only after separate approval |
| Handoff revision | Human-readable proposal/document revision | `handoff-proposal-004` | Git-tracked `HANDOFF-SEED.md` history |
| Bounded substep | Optional non-persisted work packet | `D-01`, `S-01`, `G1-G4` | Working docs or ADRs only |
| Exchange ID | One immutable exchange record | UUIDv7 | `logs/YYYY-MM/<UUIDv7>.md` |

## Rules

1. **Never derive `vN` from `step`.** `step=11` is not seed version `v11`.
2. Never change `vN`, `tid`, or `step` in this proposal process. Any change requires a separate repository-state approval.
3. `handoff-proposal-N` is a file-local revision recorded by `HANDOFF-SEED.md` and Git history. It is not the canonical seed generation.
4. Each exchange log identifies: persisted `tid`, persisted `step`, official `vN` if defined, file-local handoff revision, platform/AI, UTC timestamp, and actual usage if exposed.
5. Mark `vN` as `unresolved` until an accepted definition and persistence field exist.
6. Stage `1-5` in `MASTER.md` and stage `11` in `STATE.json` remain a recorded conflict until reconciled through an approved ADR/change.
7. Before each future handoff, read `HANDOFF-SEED.md` and the relevant latest log/branch head; do not rely on remembered revision numbers.

## Consequences

- Handoff tools become easier to compare and retrieve.
- Git history becomes the evidence trail for file-local seed revisions.
- `STATE.json` no longer gets mixed identifiers or informal bumps.
- The unresolved canonical seed format remains explicit rather than guessed.
- The existing stage conflict remains visible until a separate decision changes it.

## Rollback

Remove this proposal file and the associated proposal records. No persisted state or canonical contract is changed.
