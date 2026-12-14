---
name: pyre-continuity-efficiency
description: "Resume PYRE work across AI platforms with minimal context, accurate seed/log provenance, and a human-reviewed efficiency loop."
---

# PYRE Cross-AI Continuity and Efficiency

Use when starting a new AI session, handing work between platforms, updating a seed/log, or reviewing repeated effort. This is a proposed operating skill, not permission to access accounts, send data, or write to Git.

## 1. Resume from the smallest authoritative context

1. Read the current `HANDOFF-SEED.md` first and state its file-local revision, persisted `tid/step`, and official seed `vN` only if explicitly recorded.
2. Read `docs/PROJECT-STATUS.md`, `MASTER.md`, and `STATE.json` when the task needs project status, policy, or persisted state. Report which files/links were actually accessible.
3. Read only the active task's relevant decision/proposal and the latest relevant log entry. Retrieve by log ID, month, platform, or task; do not ingest the entire transcript or log archive by default.
4. If sources disagree, preserve the conflict and cite the source. Never infer `vN` from `step`, `tid`, a commit title, or an informal revision label.
5. If required material is inaccessible, request only the specific missing excerpt; do not guess or trigger a broad repository fetch.

## 2. Run a platform capability handshake

At the start of a cross-platform handoff, ask the receiving AI to report only capabilities it can verify:

- Can it open the exact GitHub links, read branch files, or accept attachments?
- Does it have project instructions or persistent project files? What is the scope and update behavior?
- Can it export/share the conversation or provide a stable session ID/link?
- Does it expose model identity, timestamp/timezone, input/cached/output token counts, credits, or duration?
- Can it propose a Git change, open a PR, or write directly, and what exact authorization is active?

Use the best supported, least-cost path for that platform. A URL is a pointer, not evidence that it was read. Keep platform-specific capabilities separate; do not assume one model alias, quota, tokenizer, or project feature works the same elsewhere. Return a compact capability report to the orchestrating AI and record unknowns as `unavailable`.

## 3. Use a compact, copyable handoff

The handoff should point to durable state rather than repeat history. Include:

- `tid`, `step`, operation, official `vN` status, and file-local handoff revision as separate fields;
- current goal, latest completed evidence-backed result, open conflict/blocker, and exactly one next action;
- canonical seed/status/policy/state links and one relevant log ID;
- privacy tier, gate, actions explicitly not authorized, and the recommended next AI/platform role.

Ask the receiving AI to confirm what it read, summarize the current state in its own words, and return a compact delta—not a duplicate full history. Do not send secrets, PII, private job data, credentials, raw email, or interview recordings in public/T0 handoffs.

## 4. Record exchanges with provenance

Use one `logs/YYYY-MM/<UUIDv7>.md` per approved, public-safe exchange. Keep separate `USER`, `ASSISTANT`, and `USAGE` sections. Record:

- unique entry ID and user-message timestamp in UTC;
- receiving platform/AI and model if verifiably known;
- `SEED_USED`: persisted anchor, official `vN` or `unresolved`, and file-local seed revision;
- user raw prompt only if approved and safe for public release, plus a polished/minimized form;
- assistant response as a concise seed-language summary and the evidence-backed outcome;
- input, cached input, output, credits, duration, and session reference only when actually exposed and attributable; otherwise `unavailable`, never estimated.

Public repositories contain T0/public-safe records only. Exclude sensitive raw prompts rather than assuming a prompt is safe. Keep private records in a separately approved, user-controlled destination. Never put encryption/API keys in the seed, a public log, or an AI prompt.

Before logging, re-read the current seed and check the target branch/log path for duplicates. Update the seed pointer and log together when a repository write is separately approved. The current `MASTER.md` requires explicit approval before repository edits; approval for one edit is not standing approval. Do not imply per-turn logging is automatic unless an authorized mechanism actually performs it.

## 5. Improve efficiency through evidence, not model self-training

After a bounded task or when the user reports friction:

1. Identify repeated reads/actions, corrections, handoff failures, unnecessary context, and avoidable human effort using the actual session/repo evidence.
2. Compare candidate workflow changes on task correctness, source traceability, privacy, user corrections/rework, human minutes, measured tokens/credits, latency, and cost. Mark unavailable measurements; do not estimate or treat characters as exact tokens.
3. Prefer a small reversible prompt/skill/process adjustment over new infrastructure or adding agents. Delegate only independent work that benefits from separate context; do not duplicate reviews.
4. Validate with a small synthetic task set and retain a baseline. A token reduction is not an improvement if quality, safety, or human rework worsens.
5. Present the proposed change, evidence, impact, and rollback. A human approves policy, skill, state, and repository changes. Learning here means reviewed updates to prompts/workflows/evaluation cases—not training model weights or autonomous self-modification.

## 6. Handoff response format

```text
PYRE HANDOFF
SEED: <file-local revision>; official vN: <value or unresolved>
STATE: tid=<...>, step=<...>, op=<...>
READ: <exact pointers actually accessed>
DONE: <one evidence-backed delta>
OPEN: <material blocker/conflict, or none>
PRIVACY/GATE: <tier and allowed/blocked actions>
LOG: <entry ID or not persisted; usage unavailable unless measured>
NEXT: <one action and best-fit AI/platform>
```

## Adapted public sources checked 2026-12-14

These are pattern references, not endorsements, dependencies, or permission to copy their full contents:

- GitHub Copilot community memory-bank pattern: https://github.com/github/awesome-copilot/blob/main/instructions/memory-bank.instructions.md — persistent, layered project context; its instruction to read every memory file is intentionally narrowed here to relevant files for efficiency.
- GitHub Copilot context engineering: https://github.com/github/awesome-copilot/blob/main/instructions/context-engineering.instructions.md — explicit scope, contextual file selection, incremental work.
- Superpowers diagnosing workflow: https://github.com/obra/superpowers/blob/main/skills/diagnosing-superpowers/SKILL.md — evidence-based review of repeated work, delays, and cost; this skill uses a lighter review without its specialized transcript-analysis workflow.
- Anthropic agent memory and token-counting references: https://github.com/anthropics/skills — versioned memory and model-specific token measurement are platform-specific options, not portable assumptions. Never send secrets to memory stores.
