# A2A lifecycle MVP

This is a local-only, provider-neutral draft for managing AI worker lifecycles and selecting eligible workers. It makes no network requests and contains no provider credentials or live adapters.

## Scope

- `hire` registers a worker in the `hired` state; it does not create an account or provision credentials.
- `start` moves a hired or paused worker to `running`.
- `pause` stops eligibility for new work.
- `transfer` validates an approved compact handoff between running workers; it records intent locally and does not send the handoff.
- `fire` marks a worker as fired; it does not revoke external credentials or delete provider resources.
- Routing filters by running state, requested capability, explicitly allowed privacy tier, and available quota before ranking by quality, quota, cost, latency, and stable worker ID.
- A human override may choose among eligible workers only; it cannot bypass privacy, capability, status, or quota gates.

The registry is in-memory and is not durable. Quota, quality, cost, latency, provider eligibility, and privacy settings are caller-supplied snapshots, not independently verified facts. Do not treat this draft as authorization to send data externally.

## Handoff contract

`CompactHandoff` contains only a repository pointer and typed `e`, `c`, and `r` fields. It validates `e.step` from 1 through 5, `e.delta` up to 200 characters, `c.sum` up to 120 characters, and the configured runtime capacity. Persisted `STATE.json` currently has `step: 11`; preserve that state as legacy and do not pass it through this new-handoff validator or rewrite it. New handoffs use steps 1–5. The pointer discrepancy in `MASTER.md` remains unresolved and is not changed here.

`TaskLedger` models a local task lifecycle using `(task_id, revision, recipient)` as its idempotency key. Identical redelivery returns the current receipt; reusing the key with changed packet content fails and requires a new revision. Offers require a timezone-aware UTC expiry. Expiry blocks further work until revalidation and explicit approval; renewal returns the task to `offered` and requires a fresh acknowledgment. Activation, revocation, renewal, and acceptance take an explicit approval flag; that caller-supplied flag is not authentication or proof of human identity. Only submitted tasks can be accepted. The ledger does not classify packet content: use synthetic/public inputs only. It is in-memory and does not transmit, persist, authenticate, or authorize external actions.

The `ProviderAdapter` protocol is an interface only. Before implementing or invoking one, obtain separate approval, verify the provider's current data controls and terms, and ensure the actual handoff is scrubbed and approved.

## Verify

From the repository root, run:

```sh
python3 -m unittest discover -s a2a -v
```

Tests use only the Python standard library and local in-memory fixtures.
