# PYRE-CORE / AI Brain — Current Project Status

**As of:** 2026-12-14  
**Status:** Proposal and research phase; not an approved architecture or implementation.  
**Canonical persisted state:** `tid=s18-001`, `step=11`, `op=handoff`. `step:11` is a stage, not a seed version. `STATE.json` has not been changed.

## Repository and visibility

- Canonical repo: [ipyree/PYRE-CORE](https://github.com/ipyree/PYRE-CORE), public; default branch `main`.
- `main` currently has an empty, zero-byte `README.md`; the public project landing page therefore appears blank.
- Current work is on [`proposal/pyre-blueprint-reconciliation`](https://github.com/ipyree/PYRE-CORE/tree/proposal/pyre-blueprint-reconciliation), not merged to `main`.
- Proposal branch contains `docs/BLUEPRINT.md`, `docs/AI-BRAIN-VISION.md`, `HANDOFF-SEED.md`, and public-safe exchange logs.
- A private `ipyree/ai-brain-hub` repository exists and GitHub permission metadata was readable in this session. Its source code/configuration has not been reviewed; no implementation claims are made.

## Completed in this session

- Reviewed the supplied PYRE source files and reconciled them with the current public `MASTER.md` and `STATE.json` pointers.
- Added a proposal-only architecture reconciliation and Android-first AI Brain vision; neither is an approved design.
- Reviewed `timschneeb/awesome-shizuku` as a changing Android app/library catalog. Recorded it as an optional research lead, not a dependency or endorsement. Its repository states CC BY-SA 3.0; GitHub license metadata is `NOASSERTION`.
- Added a public-safe, per-exchange log format and compact handoff seed. Seven exchange entries are currently present through this status update; the files record seed-used references and mark unavailable model/token/credit data explicitly.
- Confirmed no encryption key exists. Public seed/log records are plaintext and contain only selected T0-safe content; sensitive personal/job-search details were excluded.

## Current work and unresolved issues

- Proposal branch is the working location; no PR or merge to `main` has been made.
- `MASTER.md` describes `step:1-5`, while persisted `STATE.json` says step 11. Preserve the discrepancy until an approved decision resolves it; do not migrate state implicitly.
- Official seed `vN` is unresolved. `handoff-proposal-003` is a file-local revision only, not a persisted project seed version.
- Per-turn logging is not automatic. Git records were created only for explicitly approved, selected public-safe exchanges; model and usage telemetry unavailable to the session is not estimated.
- Public Git is unsuitable for raw personal prompts, private employment data, credentials, Gmail content, or interview recordings.
- No Android application, account integration, scraping, provider probe, or runtime work has been implemented or tested.
- Free quotas/privacy status are not currently revalidated for individual accounts or surfaces. Treat any proposed provider or service as unverified until specifically checked.

## Working product direction (not a decision)

Explore an Android-first, free-first, user-controlled AI Brain. The initial proposed use case is job-search assistance: profile-backed job fit, truthful resume/cover-letter drafts, application tracking, and later carefully gated read-only email/calendar support. Keep the first slice manual and synthetic. Require user review before applications, messages, destructive email actions, or other consequential operations. Standard Android APIs are preferred; Shizuku stays optional unless a concrete system-API need is established.

## Next actions, in order

1. Decide whether to surface the proposal work on the default branch by adding a concise README/project entry point or by reviewing and merging the proposal branch. This is not yet approved or done.
2. Reconcile stage/version terminology and define how the canonical seed version relates to proposal revisions without changing `STATE.json` until approved.
3. Choose and acceptance-test one minimal Android job-search task with synthetic data before considering integrations or implementation.
4. Review the privacy/storage model before any real career profile, Gmail, calendar, location, or interview data is used.
5. Keep Shizuku and other external tools as research candidates; evaluate each only against a demonstrated requirement, current source, license, privacy, compatibility, and maintenance.

## Handoff pointers

- Current compact seed: [`HANDOFF-SEED.md`](../HANDOFF-SEED.md)
- Reconciliation proposal: [`BLUEPRINT.md`](BLUEPRINT.md)
- Product vision: [`AI-BRAIN-VISION.md`](AI-BRAIN-VISION.md)
- Exchange logs: [`../logs/2026-12/`](../logs/2026-12/)
- Canonical policy: [`MASTER.md`](https://github.com/ipyree/PYRE-CORE/blob/main/MASTER.md)
- Persisted state: [`STATE.json`](https://github.com/ipyree/PYRE-CORE/blob/main/STATE.json)
