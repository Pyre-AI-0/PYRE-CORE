# A2A Worker Lifecycle Skill (Draft)

## Purpose

Coordinate model-agnostic AI workers using explicit lifecycle state, privacy eligibility, quota awareness, and compact handoffs. This skill does not call providers or provision accounts.

## Operations

- **Hire:** Register a worker as `hired`. Registration is local; account creation and credential setup are out of scope.
- **Start:** Move `hired` or `paused` to `running`. Repeating start for a running worker is idempotent.
- **Pause:** Move `running` to `paused`. Repeating pause for a paused worker is idempotent. Paused workers cannot receive new work or be transfer destinations.
- **Transfer:** Require explicit human approval. Both workers must be running; the destination must pass the same capability, privacy-tier, and quota gates as normal routing. Transfer only the compact, scrubbed `e/c/r` handoff plus its repository pointer. Do not attach raw chat history or PII. This draft validates and records transfer intent locally; it does not transmit data.
- **Fire:** Require explicit human approval and mark the worker `fired`. This draft does not revoke credentials or delete provider resources. External cleanup requires a separate approved action.

## Selection policy

1. Filter out workers that are not running, lack the requested capability, lack quota, or are not explicitly eligible for the task's data tier.
2. Rank eligible workers by task-relevant quality descending, remaining quota descending, estimated cost ascending, latency ascending, then worker ID ascending for deterministic ties.
3. If no eligible worker remains, stop and report that none is eligible; do not silently relax privacy or quota gates.
4. A human override may select only from the eligible set.

Treat provider/model availability, privacy controls, and quota as unverified until checked against current authoritative sources and account settings. T0 is public-only; T1 requires verified non-training handling; T2 requires an explicitly approved local/stateless route. Never infer eligibility from a provider name or model ranking.

## Handoff and approval gates

- Use only typed `e`, `c`, `r` state and the agreed repository pointer. Keep `e.delta` at or below 200 characters and `c.sum` at or below 120 characters.
- New handoffs use `e.step` 1–5. The persisted state with `step: 11` is legacy and must remain unchanged.
- Before any repository edit, external data transfer, integration, connection, provider call, quota-consuming test, credential change, or deployment, describe the exact action and impact and wait for separate explicit human approval.
- On uncertainty, fail closed and ask for the smallest decision needed. Never claim a transfer, provider check, or deployment succeeded unless verified.
