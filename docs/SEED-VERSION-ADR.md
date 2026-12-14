# ADR: Separate Persisted State, Project Stage, Seed Version, and Handoff Revision

**Status:** Proposed, not accepted.  
**Date:** 2026-12-14  
**Scope:** Naming and handoff metadata only. This ADR does not edit `MASTER.md` or `STATE.json`.

## Context

The repository currently uses several similar identifiers for different purposes:

- `STATE.json` has `tid=s18-001`, `step=11`, and `op=handoff`.
- `MASTER.md` uses a pointer format and describes project stages `1-5`.
- Git history contains seed-version labels, but they are inconsistent: commit `8607ade` writes `PYRE SEED v4` into a state delta; commit `be4593e` is titled “Advance PYRE durable state to seed v8” while the resulting state delta says `v7`; commit `1708a34` is titled “Add PYRE seed v18 break protocol state” while its resulting state delta does not explicitly identify `v18` as a seed version.
- Proposal and exchange logs also use file-local labels such as `handoff-proposal-003/004`.

These records establish that version labels were used historically, but they do not establish an unambiguous current canonical `vN`. Treating `step`, a commit-title label, and a file-local handoff revision as the same identifier risks misreading history or overwriting state.

## Decision

Propose separate namespaces:

| Namespace | Meaning | Example | Persisted location |
|---|---|---|---|
| Task/state ID | Stable project identifier and operation | `tid=s18-001`, `op=handoff` | `STATE.json` |
| Project stage | Ordered implementation phase | `step=11` | `STATE.json` |
| Seed generation | Incremented canonical seed format/state generation | `vN` | Canonical field/record to be defined and separately approved |
| Handoff revision | Human-readable proposal/document revision | `handoff-proposal-004` | Git-tracked `HANDOFF-SEED.md` history |
| Bounded substep | Optional non-persisted work packet | `D-01`, `S-01`, `G1-G4` | Working docs or ADRs only |
| Exchange ID | One immutable exchange record | UUIDv7 | `logs/YYYY-MM/<UUIDv7>.md` |

## Historical evidence and unresolved interpretation

- `8607ade` explicitly places `PYRE SEED v4` in the `STATE.json` delta. This is historical evidence of a seed label, not a resolution of the present canonical version.
- `be4593e` has a v8 commit subject, but its resulting state delta says `v7`; the record is internally inconsistent.
- `1708a34` has a v18 commit subject, but its resulting state delta says “Break protocol approved and persisted” and does not explicitly assert seed version `v18`.
- The current `STATE.json` has `tid=s18-001`, `step=11`, `op=handoff`, with no separate seed-version field. Neither `s18-001` nor `step=11` should be interpreted as `v18` or `v11`.

Therefore, mark the **current official seed version as unresolved** until an approved rule identifies which historical records govern and where the canonical version is stored. Do not select the numerically largest historical label by assumption.

## Rules proposed

1. **Never derive `vN` from `step` or `tid`.** `step=11` is not seed version `v11`; `tid=s18-001` is not by itself proof of `v18`.
2. Do not change `vN`, `tid`, or `step` in this proposal process. Any persisted change requires separate explicit approval.
3. `handoff-proposal-N` is a file-local revision recorded by `HANDOFF-SEED.md` and Git history. It is not the canonical seed generation.
4. Each exchange log identifies persisted `tid`, persisted `step`, official `vN` if resolved, file-local handoff revision, platform/AI, UTC timestamp, and actual usage if exposed.
5. Mark `vN` as `unresolved` until the historical discrepancy is adjudicated and a canonical persistence rule is approved.
6. The `MASTER.md` stage range `1-5` and `STATE.json` stage `11` remain a separate recorded conflict until reconciled through an approved decision/change.
7. Before each future handoff, read `HANDOFF-SEED.md` and the relevant latest log/branch head; do not rely on remembered revision numbers.

## Consequences

- Handoff tools can distinguish current state from historical labels and proposal revisions.
- Git history remains the evidence trail for file-local revisions.
- The current persisted state is not silently rewritten to force numbering consistency.
- The unresolved canonical seed format and historical mismatch remain explicit.
- The stage conflict remains visible until a separate decision addresses it.

## Rollback

Remove this proposal file or revert this proposal-only wording change. No persisted state or canonical contract is changed.
