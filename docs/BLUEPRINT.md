# PYRE Reconciliation Proposal

Checked: 2026-12-13
Status: Proposed, unpersisted. This file does not change policy or project state.

## Goal

Start the first usable slice with a manual, pointer-based, synthetic/T0 workflow. Defer implementation, providers, and infrastructure until source, privacy, and acceptance gates are satisfied.

## Resources reviewed

- `MASTER.md`: authoritative policy pointer; active providers are candidates, not live-verification results.
- `STATE.json`: persisted `tid=s18-001`, `step=11`, `op=handoff`.
- `SKILL.md`: five proposed verification, privacy, ADR, runtime-boundary, and handoff skills.
- `01.md`: compressed duplicate verification rules.
- `PYRE-USE-AI-HANDOFF.md`: use.ai public catalogue and proposed repository/AI Studio prompts.
- `PYRE_SKILLS_GPT.txt`: lossless role and gate instructions.
- `ai-brain-hub_AI_STUDIO_START_HERE.md`: AI Studio operating packet and access boundaries.
- `FINDING_5021047336091353313.md`: dated provider and architecture evidence review.
- `research-6e64c695-112a-45f7-9127-95add47df8df.txt`: use.ai context and one-week operating proposal.

## Findings

1. `STATE.json` step 11 is a project stage, not a seed version. It must remain separate from working `v58/s58-001` terminology.
2. `MASTER.md` provider-stage shorthand is not proof of live no-training or zero-retention controls. Cloudflare remains T1-pending, Groq T1-pending, Mistral T0, OpenRouter T0 on unverified `:free`, Gemini T0, and Composio T0.
3. Pointer-only is the smallest reversible first slice. A Cloudflare Worker or KV layer may improve routing or telemetry but creates additional storage and operational exposure; it is not required for the first slice.
4. The private `ai-brain-hub` implementation was not inspected. It must not be inferred into policy or architecture claims.
5. Use.ai and other chat surfaces are T0 candidates unless account-specific terms and controls are verified. Chat limits, API limits, model aliases, context limits, and tokenizers must not be conflated.
6. The working package recommends a synthetic request -> evidence -> human decision -> portable handoff. This is the smallest testable one-week journey without a runtime.

## Conflicts and unknowns

- `MASTER.md` says stages run `1-5`; persisted state says stage `11`. Preserve both until an ADR defines stage, substep, task sequence, and seed version.
- Live provider terms, exact ZDR behavior, free-plan eligibility, quotas, retention, and account controls remain unverified or account-dependent.
- Exact G3 tokenization has no target-tokenizer test reference.
- Private implementation evidence is absent, so no Cloudflare runtime option is approved.

## Proposal

D-01 | 2026-12-13 | Use pointer-only/manual handoff as the default working slice | [R: evidence review and minimum exposure] | proposed | Revisit if measured latency or handoff failure justifies a thin runtime

## First reversible phase

- **Goal:** Run one synthetic user request through evidence capture, human decision, and a portable handoff.
- **Dependencies:** Approved T0 source packet and a synthetic fixture; no account connection.
- **Data touched:** Synthetic text only.
- **Acceptance:** Output names the source, evidence status, privacy tier, persisted anchor, decision, and next action; no secrets or private content appear.
- **Cost/privacy risk:** Public/T0 only; no spend, deployment, API probe, or integration.
- **Stop/rollback:** Stop on private data, quota ambiguity, missing authority, or state conflict. No state or policy change occurs.

## Required approval before execution

Approve only the synthetic fixture and exact T0 handoff exercise. Repository edits, provider probes, account settings, integrations, deployments, private runtime reads, and STATE.json changes require separate approval.
