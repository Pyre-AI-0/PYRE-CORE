# PYRE Core — Stage 1 Locked
Pointer Spec: d={id,v,enc}, c={cid,ttl,h,sum≤120c}, e={tid,step:1-5,refs,delta≤200c}, r={pid,lvl,op,cd,cap:{s:5,tin:800,rty:0}}
Privacy: T0 public $0 | T1 non-train $0 | T2 local/stateless only
Active: workers_ai, groq(ZDR), mistral(no-train after opt-out), openrouter(ZDR controls), gemini(T0)
Fired: github-models, cerebras, hf
Telemetry: 8-key D1 batch
Deferred Tools: COMPOSIO_SEARCH → GET_SCHEMA only
Rule: Handoffs pass ONLY e/c/r + this file pointer. Never raw context.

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
