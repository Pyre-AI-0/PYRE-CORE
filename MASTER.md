# PYRE Core — Stage 1 Locked
Pointer Spec: d={id,v,enc}, c={cid,ttl,h,sum≤120c}, e={tid,step:1-5,refs,delta≤200c}, r={pid,lvl,op,cd,cap:{s:5,tin:800,rty:0}}
Privacy: T0 public $0 | T1 non-train $0 | T2 local/stateless only
Active: workers_ai(T1), groq(ZDR/T1), mistral(opt-out/T1), openrouter(ZDR/T1), gemini(T0)
Fired: github-models, cerebras, hf
Telemetry: 8-key D1 batch
Deferred Tools: COMPOSIO_SEARCH → GET_SCHEMA only
Rule: Handoffs pass ONLY e/c/r + this file pointer. Never raw context.
Every response: include PYRE SEED vN; e/c/r compact state; privacy; active; fired; rules; GATE; Next.

## Stage 2 — $0 Resource Registry

Reported source review: December 2026. Free-tier availability, quotas, settings, and provider terms can change; confirm current terms and account controls before sending data. Source links are official provider documentation or consoles. The source pages could not be fetched in this session, so entries below preserve the supplied review and are not independently revalidated here.

| Provider | $0 access reported | Privacy / operational caveat | Official source |
|---|---|---|---|
| Cloudflare Workers AI | 10,000 Neurons/day included; overage billed | Inference described as stateless/no-training; enabled logging, caching, or batch features may retain data | [Pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/), [Data usage](https://developers.cloudflare.com/workers-ai/platform/data-usage/) |
| Groq | Free plan, model-specific rate limits | Default limited retention may apply for reliability/abuse; use Data Controls/ZDR where available; no training claim was not confirmed in the supplied review | [Rate limits](https://console.groq.com/docs/rate-limits), [Your data](https://console.groq.com/docs/your-data) |
| Mistral | Free mode/plan reported; limited usage | Free-mode content may be used for training by default; opt out in Admin → Privacy. ZDR reported only for eligible pay-as-you-go stateless API use | [Mistral Help Center](https://help.mistral.ai/), [Admin console](https://admin.mistral.ai/) |
| OpenRouter | Free `:free` models; quotas/availability vary | Use ZDR-only routing and `data_collection: "deny"` controls; free-model host policies vary | [Privacy docs](https://openrouter.ai/docs/features/privacy), [Provider routing](https://openrouter.ai/docs/features/provider-routing) |
| Google Gemini API | Free quota on eligible models; model/rate limits vary | Free-tier content may be used to improve Google products and may be reviewed; treat as T0/public. Paid/API terms differ | [Pricing](https://ai.google.dev/gemini-api/docs/pricing), [Terms](https://ai.google.dev/gemini-api/terms) |

Retired from active list per supplied review: GitHub Models, Cerebras, Hugging Face free credits (dead, expired, or trial-only; recheck before reuse).

## Stage 3 — Compact Foundation

1. Seed plus a tiny delta is the only memory moved between AIs.
2. Durable state is referenced by repository pointers, never by repeated raw context.
3. External actions use Composio; returned results are compacted to a delta.
4. Provider counters and gates determine immediate handoff or quota rotation.
5. Prefer T1/T2 providers; use Gemini T0 only for explicitly public content.

Architecture: mobile browser → chat/provider endpoint → repository pointer. No always-on server or paid memory is required.

Mobile handoff: copy seed; open a new chat; paste seed plus one-sentence delta; continue only from e/c/r; commit updated pointer; rotate immediately on hard or soft quota limits.

Verification order: confirm free-tier availability; apply opt-out/ZDR setting; send a minimal probe; verify response/privacy behavior; record only the result delta.

One-week MVP: D1 lock format/pointer; D2 test 3-provider handoff; D3 connect one Google service; D4 run Gmail-to-brief; D5-7 measure token burn and reduce deltas.

## Stage 4 — Compact Provider Registry

- workers_ai: no-train + no-retain; https://developers.cloudflare.com/workers-ai/platform/data-usage/
- groq: ZDR self-serve; https://console.groq.com/docs/your-data
- mistral: explicit opt-out required; default training; https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training
- openrouter: enforce ZDR; https://openrouter.ai/docs/guides/features/zdr
- gemini free: T0; may train

Mandatory handoff: copy the entire seed block only; paste it first in the next AI; add one-line delta if needed; never send history or PII; rotate on 429/quota; increment seed vN and seq after success.

## Stage 5 — Handoff + Composio Verify

Handoff: seed block only in the first message; one-line delta maximum; rotate on 429/quota.

Composio: confirm one Google service connection, starting with Gmail. Send only a minimal read probe, such as three recent subject lines. Return compact success/failure plus provider only; do not store full bodies or PII.

Verification order: apply privacy settings; run provider probe; verify Composio connection; run Gmail subject probe; record success/failure and provider in the next seed delta.

## Break Protocol — Consent-Locked Handoff

On “BREAK” or “handoff break,” stop external work and emit exactly: current seed vN, compact status delta, GATE, next action, and the GitHub pointer links below. Do not invent completed work.

For both source and destination AIs: before any external tool action, repository edit, integration, connection, or quota-consuming test, describe the exact action and impact, then wait for separate explicit approval—even if earlier approval was broad.

## Stage 11 — Handoff Links

- Repository: https://github.com/ipyree/PYRE-CORE
- MASTER pointer: https://raw.githubusercontent.com/ipyree/PYRE-CORE/main/MASTER.md
- STATE pointer: https://raw.githubusercontent.com/ipyree/PYRE-CORE/main/STATE.json
- Next-AI instruction: Paste this seed plus the two pointer links as the first message; append only a one-line delta. Never paste chat history or PII.

## Stage 12 — Canonical Pointers and Proposal Authority

1. Canonical pointers: Use `MASTER.md` on `main` as the contract and `STATE.json` on `main` as persisted state. Recheck the ref before relying on it for a new task.
2. Separate proposal anchor: Treat `9e7fbbfcf857006fd56da7c0b67515aea593532e` as a referenced proposal commit, not evidence of canonical acceptance. On 2026-12-15, the public comparison reported `main` at `1ede509b56ee791b9b85f59ac758d0ab1f883bb7` as the merge base, with the proposal anchor 13 commits ahead and `main` 0 commits ahead.
3. Preserve state: Retain `tid=s18-001`, `step=11`, and `op=handoff` for this handoff. Step 11 does not establish an official seed version. Do not modify or normalize persisted state to resolve a conflict.
4. Conflict gate: If current pointers, ancestry, or contract fields conflict, report the observations and stop the affected work. Michael decides any canonical correction; no correction is implied by a proposal.
5. Authority: Michael alone accepts proposals. Acceptance of a proposal does not itself amend the repository or authorize deployment. External actions, repository edits, and deployment require fresh, separate explicit approval.

