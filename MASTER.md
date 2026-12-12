# PYRE Core — Stage 1 Locked
Pointer Spec: d={id,v,enc}, c={cid,ttl,h,sum≤120c}, e={tid,step:1-5,refs,delta≤200c}, r={pid,lvl,op,cd,cap:{s:5,tin:800,rty:0}}
Privacy: T0 public $0 | T1 non-train $0 | T2 local/stateless only
Active: workers_ai, groq(ZDR), mistral(no-train), openrouter(ZDR), gemini(T0)
Fired: github-models, cerebras, hf
Telemetry: 8-key D1 batch
Deferred Tools: COMPOSIO_SEARCH → GET_SCHEMA only
Rule: Handoffs pass ONLY e/c/r + this file pointer. Never raw context.