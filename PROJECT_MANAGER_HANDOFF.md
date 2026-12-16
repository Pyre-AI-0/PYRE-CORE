# Project Manager Handoff: PYRE / AI Brain

**Purpose:** Transfer project understanding to an AI project manager (PM) who will independently determine the research scope, organize deep-research work, and return a coherent project blueprint to the owner. This is an evidence packet and delegation contract, **not** a prescribed research agenda, architecture decision, or implementation plan. The receiving PM owns deciding what must be researched, which specialists/models to use, what questions to resolve, and how to organize the work.

**Snapshot date:** 2026-12-16 UTC

**Evidence basis:** GitHub repository metadata, current `main` files and commit history, available issues and pull requests, local syntax/unit checks. External provider terms, deployed systems, credentials, connected accounts, runtime behavior, and owner-side artifacts were not independently inspected or verified.

## 1. Assignment to receiving PM

Take ownership of understanding the complete project, its history, present state, intended outcomes, constraints, and unknowns. Decide the appropriate research and synthesis process yourself. You have a deep-research team and access to capable AI models; use them where useful, but ground conclusions in evidence and distinguish facts from hypotheses and recommendations.

The project owner explicitly does **not** want the initial AI to define or constrain the research agenda. The owner is handing the work to a project manager, not asking for another narrow prompt or for the owner to author the research plan. Investigate broadly enough to build your own accurate model of the project, including relevant past decisions and future possibilities. Do not treat this packet as exhaustive or assume it is authoritative where repository sources conflict.

Your eventual management output should be a complete, usable foundation for both the owner and subsequent AI work: project understanding, current position, meaningful choices, sequence, and execution guidance. Decide the best structure and level of depth. Do not make the owner absorb research notes or repeated background just to keep the project aligned.

## 2. Owner's stated role and desired working model

The owner describes their intended role as **investor / approver**, not day-to-day product manager, prompt engineer, or implementation coordinator. They have put substantial effort into ideation, directing AI work, maintaining project state, and creating early prototypes. They acknowledge that poor prompting, inconsistent guidance, fragmented management, and repeated context handoffs have made some of that effort inefficient. This is a process diagnosis supplied by the owner, not a judgment about the value of their work.

The owner's intended operating loop is:

1. AI project leadership performs project synthesis, research, planning, and makes a strong, evidence-backed recommendation.
2. The AI presents the owner with a clear, bounded decision or approval request, including the action, consequence, risks, alternatives, and what remains uncertain.
3. The owner manually verifies and approves or declines. The owner expects to verify when a capable AI recommends that approval is appropriate.
4. Work proceeds only within the approved boundary; material scope or impact changes return for a new decision.

Treat AI confidence, model capability, model consensus, and recommendations as decision support—not as owner authorization. Do not infer approval from broad enthusiasm, prior approval, silence, or a recommendation from a “most powerful” model. The exact policy and cadence should be confirmed and operationalized by the PM.

The practical goal is to transfer project-management burden away from the owner while preserving the owner's decision authority. Make AI work legible and reviewable without asking the owner to become the research coordinator.

## 3. Portfolio overview: what exists today

There are two projects under `Pyre-AI-0`. They are related by concept but are **not currently integrated in the inspected code**:

| Project | Repository purpose evidenced by files | Current evidence |
|---|---|---|
| **PYRE-CORE** | Durable project contract, compact context/handoff conventions, provider/privacy notes, and a local A2A worker/task lifecycle prototype. | `MASTER.md`, `STATE.json`, and `a2a/`; 18 local Python unit tests pass. Public repository. |
| **ai-brain-hub** | Cloudflare Worker prototype for model-provider routing, KV-backed state, a web cockpit, and Composio MCP/tool interactions. | Single Worker source file, Wrangler config, nearly empty README. Private repository. JavaScript syntax check passes. |

The apparent product concept is a user-controlled, mobile-accessible “AI brain” or workspace that can route work among models, preserve compact durable project context, connect tools, and keep human approval for consequential actions. This interpretation is based on repository content and the owner's request; have the PM validate product intent rather than assume this is the final definition.

**Maturity statement:** These are early foundations/prototypes, not evidence of a complete product. The local A2A component has meaningful test coverage for its in-memory rules. The Worker has no checked-in automated tests or integration evidence. No deployed environment, successful live provider call, verified provider privacy posture, connected Composio account, or user-facing end-to-end workflow was confirmed in this review.

## 4. Repository evidence and revision anchors

### PYRE-CORE

- Repository: `Pyre-AI-0/PYRE-CORE`, public.
- Default branch: `main`, inspected at `a7fb324026cb184592407f3af353a58a3d1d029e` (2026-12-16).
- Key files: `MASTER.md` (project contract/history and provider notes), `STATE.json` (compact current state), `a2a/README.md`, `a2a/SKILL.md`, `a2a/TEST_PLAN.md`, `a2a/lifecycle.py`, `a2a/test_lifecycle.py`.
- Root `README.md` is empty.
- Current issue evidence: issue #1 “Creation of A more Effective A2A Skill” is open. It says: “Working on the creation of the skill. Pull, Hire, Fire models manually but integrate quickly into the loop to continue work.” Issue #2 “A2A Skill” is closed with accessibility/enhancement labels; no body was returned.
- PR #4 “Add governed A2A task lifecycle” is merged. Its description says the work added an in-memory task ledger with revision/recipient idempotency, UTC expiry, revalidation, renewal, revocation, and human-gated lifecycle transitions; tests passed; no provider/API calls; approval flags are not authentication.
- No other issue/PR results were returned by the inspected GitHub queries. This is query evidence, not proof that no other planning exists outside these repositories.

### ai-brain-hub

- Repository: `Pyre-AI-0/ai-brain-hub`, private.
- Default branch: `main`, inspected at `29ad8c3f0cc79220941c7aeaa960b44a978e1564` (2026-12-11).
- Tracked project files: `src/index.js`, `wrangler.jsonc`, `README.md` (contains only `# ai-brain-hub`).
- Inspected issue and PR queries returned no entries.
- No checked-in test suite, dependency manifest, product spec, architecture guide, or deployment evidence was found in the repository tree.

## 5. History: demonstrated effort and development direction

### PYRE-CORE evolution

The repository history begins on 2026-12-12 and shows unusually rapid iterative work:

- Initial repository and locked Stage 1 specification.
- Repeated Stage 2 state and resource-registry updates, including source/privacy caveats and explicit documentation that current source verification was unavailable.
- Stage 3 compact-foundation and handoff-contract restorations; state-key corrections.
- Stage 4 compact provider-registry updates.
- Stage 5 handoff and Composio verification protocol.
- Multiple durable-state/seed revisions, followed by break-protocol and next-AI handoff pointers.
- On 2026-12-15, canonical-pointer and proposal-authority rules were documented.
- On 2026-12-16, an A2A lifecycle MVP was introduced, followed by a governed local task ledger, tests, and test plan; PR #4 merged this work.

This sequence is evidence of sustained effort: the owner/project repeatedly tried to preserve state, define privacy rules, make provider use economical, create handoff discipline, and then encode lifecycle safeguards as executable local code. It also reveals coordination overhead: repeated seed/state edits, restored contracts, stage-specific copies of operating rules, multiple pointer references, and a gap between documented workflow and runnable integration.

### ai-brain-hub evolution

Its six visible commits span 2026-12-11:

- Initial Worker configuration (`brain-router`).
- Initial provider API implementation.
- Addition of SambaNova and feature changes.
- Key-handling and API-route refactor.
- SHA-256 hashing and session-management additions.

The implementation expanded quickly into provider routing, persistence, browser UI, encryption, and tool-using agent behavior in one `src/index.js` file. This is meaningful prototype effort, but the inspected repository has little supporting documentation or test scaffolding to make that expansion easy to understand, verify, or safely extend.

## 6. PYRE-CORE: implementation and documented operating model

### Durable project contract (`MASTER.md`, `STATE.json`)

- `MASTER.md` marks “PYRE Core — Stage 1 Locked” and defines compact pointer/event/context/runtime fields. It describes privacy tiers: T0 public; T1 non-training; T2 local/stateless only.
- It lists active and fired providers and gives a resource registry, compact foundation, handoff process, a one-week MVP sketch, and Gmail/Composio verification steps.
- Provider quota, free-tier, terms, and privacy assertions may be time-sensitive. The document explicitly says its source pages were not fetched in its reported review and terms need current confirmation. Treat the registry as project history/claims, not current fact.
- The break protocol directs AIs to stop on “BREAK” and emit a small state block. The stated consent gate asks for separate explicit approval before external action, repository edit, integration, connection, or quota-consuming test.
- `MASTER.md` says `main` is canonical for itself and `STATE.json`; it also records a proposal commit as noncanonical and says conflicts should be surfaced rather than silently reconciled.
- Current `STATE.json` records `tid=s18-001`, `step=11`, refs to `MASTER.md` and `STATE.json`, compact context, runtime limits, and a handoff operation. It does not itself establish a seed version. Preserve as observed until the owner decides otherwise.

### Local worker and task lifecycle (`a2a/lifecycle.py`)

- `Registry` stores workers in memory. Worker states: `hired`, `running`, `paused`, `fired`. Hiring is registration only; firing does not revoke external credentials.
- `WorkerSpec` records provider/model IDs, capabilities, privacy-tier eligibility, quality score, quota, estimated cost, and latency. Values are caller-provided snapshots and are not verified by this module.
- Routing filters first for running state, requested capability, explicitly eligible data tier, and positive quota. Eligible workers are ranked by quality descending, quota descending, estimated cost ascending, latency ascending, then stable ID. A caller override can only choose an already eligible worker. Empty eligibility fails closed.
- Compact handoffs contain a pointer plus typed event/context/runtime state. New `EventState.step` is limited to 1–5, delta to 200 characters, context summary to 120 characters, and runtime capacity is fixed at `s=5`, `tin=800`, `rty=0`.
- `STATE.json` legacy `step: 11` is explicitly tested as preserved and excluded from the new-handoff validator. The relationship between legacy state, current step numbering, and any seed/version counter remains a project decision.
- `TaskLedger` is in memory. Its key is `(task_id, revision, recipient)`; identical delivery is idempotent and changed content at the same key raises a conflict. Tasks require timezone-aware UTC expiry. Lifecycle includes draft, offer, acknowledgment, activation, submission, acceptance, expiry, revocation, and approved/revalidated renewal.
- Approval is passed as a Boolean by a caller and is not identity/authentication. The implementation does not classify the content, authenticate actors, persist tasks, transmit handoffs, or bind to a human approval system.
- `ProviderAdapter` is a protocol only. There is no live provider adapter.

### Tests and test-plan status

- Verified locally: `python3 -m unittest discover -s a2a -v` — **18 tests passed**.
- Covered behavior includes lifecycle transitions/idempotency, legacy step preservation, compactness validation, task replay/conflict, approval gates, expiry/renewal, UTC validation, transfer/routing eligibility, deterministic ranking, override limits, and no-eligible-worker failure.
- `a2a/TEST_PLAN.md` defines ten synthetic scenarios. It explicitly notes that F1–F6 and F9 remain manual; F7, F8, and F10 have related unit coverage; provider and end-to-end tests have not run. The test plan itself is not evidence that the ten operational fixtures passed.
- All local tests are implementation checks, not tests of external identity, authorization, privacy, provider claims, persistence, or network A2A.

## 7. ai-brain-hub: implementation inventory

### Runtime and configuration

- `wrangler.jsonc` names the Worker `brain-router`, points to `src/index.js`, configures an AI binding and a KV namespace (`BRAIN_MEM`), and enables observability. No D1 binding appears in this file.
- `node --check src/index.js` passed. No Worker deployment, integration, or functional test was performed.
- The project is a single-file Cloudflare Worker plus inline HTML UI. No external package manifest was present.

### Provider routing

- Built-in provider entries include Cerebras, Groq and Groq Lite, SambaNova, Gemini, GitHub Models, NVIDIA, Mistral, Cohere, Hugging Face, OpenRouter, and Workers AI. A provider is usable only if its environment credential or AI binding is configured.
- The Worker assigns `fast`, `reason`, `write`, `overflow`, and `edge` tiers with a preferred-order map. Requests can select a tier or `provider:model`; the router falls back through configured providers.
- Key pools are comma-separated environment variables; a process-local map cools down certain provider/key slots after 429, 402, or 403 responses. Workers AI uses the binding.
- Configured providers and provider availability are not the same as currently active, privacy-approved, quota-available, or validated. The Worker does not visibly apply PYRE’s T0/T1/T2 data classification/gating to chat content.

### API, state, and UI

Observed routes include `/`, `/health`, `/ui`, `/providers`, `/bridges`, `/mcp`, `/agent`, `/cipher`, `/v1/chat/completions`, `/mem/:key`, and `/op`.

- `/health` reports configured provider inventory and route names.
- `/providers` lists provider definitions/configuration and accepts extension definitions stored in KV.
- `/bridges` stores extension bridge definitions in KV.
- `/v1/chat/completions` routes messages and supports a prompt ID looked up from KV plus compact JSON instruction mode.
- `/mem/:key` reads, writes, and deletes KV values. Resolution can fetch an external `_ref`, and can decrypt a referenced value when marked encrypted.
- `/cipher` encrypts/decrypts JSON blobs using AES-GCM; its key is derived from the auth token (or a hardcoded fallback string when absent).
- `/op` supports prompt storage, app-cache logging, and an `ASK` operation.
- Usage logging writes success/error counts and a short alert list into KV under `SYS_USAGE`. This differs from the D1/8-key telemetry statement in `MASTER.md`.
- The inline “AI Brain Cockpit” uses browser local storage for the bearer token and has controls for provider-tier chat, status, app connection requests, and agent requests.
- The common JSON helper sets `Access-Control-Allow-Origin: *`. Authorization is checked on paths other than `/`/`/health` and `/ui`, but the check is permissive if `BRAIN_AUTH_TOKEN` is not configured.

### Composio MCP and agent loop

- Composio session setup uses `COMPOSIO_KEY`, caches session data in KV, calls MCP methods, handles initialization/session refresh cases, and attempts tool calls across configured keys.
- `/mcp` exposes tool listing and tool-call requests. `/agent` asks a model for JSON actions (`MCP`, `LOG`, or `DONE`) and runs up to five iterations; MCP actions are sent to Composio and selected app metadata is stored in KV.
- The UI requests connections for Gmail, Calendar, Sheets, Drive, and Tasks; the agent example mentions checking Gmail and creating a brief.
- Code is evidence of implemented request paths, not evidence of working credentials, user authorization, successful OAuth, least-privilege scopes, successful live calls, or completed Gmail workflow.
- The PM should independently assess the security, privacy, identity, and approval properties of this design. In particular, determine how the owner's explicit approval model is intended to constrain chat, model-selected tools, connection creation, data retrieval, writes, and external side effects.

## 8. Observed management friction and leverage opportunities

These are grounded observations and hypotheses for the PM to validate—not final requirements:

- **High effort is visible; operational leverage is not yet proportional.** The owner and AI have produced many state/spec revisions and early implementations rapidly. The likely waste is repeated reconstruction and coordination rather than lack of ideas or work.
- **Prompt/context fragmentation:** `MASTER.md`, `STATE.json`, the A2A docs, issue text, and Worker source hold overlapping but differently authoritative descriptions. A receiving AI can spend context budget reconciling contradictory copies rather than advancing work.
- **Governance prose outpaces enforcement:** approval and privacy rules are explicit in documents, while the Worker has optional bearer protection, broad CORS, direct MCP execution paths, and no visible shared task/approval enforcement. This is a gap to assess, not a conclusion that any live deployment is exposed.
- **Prototype scope grew faster than verification:** the Worker combines provider routing, key pools, KV, encryption, UI, Composio session handling, and an agent loop, yet has no checked-in tests or README-level operational guide.
- **State churn and pointers:** many state/seed updates and the wrong-owner repository pointer risk stale handoff or false continuity. Canonical-source resolution may be higher leverage than more prompt elaboration.
- **Research claims need provenance:** provider pricing/privacy/tier claims in `MASTER.md` are explicitly time-bound and partly unverified. A durable evidence trail could prevent repeated revalidation and accidental reliance on stale assumptions.
- **Owner attention is a scarce input:** the intended management solution should turn AI synthesis into small, decision-ready approval packets and keep routine internal analysis out of the owner's context window. Determine what should be stored for AI continuity versus presented to the owner.

The owner directly acknowledges poor prompting, guidance, and project management as sources of inefficiency. Preserve that self-assessment without converting it into blame or repeating it as a settled root-cause analysis. Identify which process changes would reduce repeated effort and which apparent “waste” was necessary exploration that produced reusable knowledge.

## 9. Conflicts and uncertainties: do not silently settle

1. **Canonical PYRE URL/owner:** `MASTER.md` Stage 11 points at `ipyree/PYRE-CORE`, while this project is `Pyre-AI-0/PYRE-CORE`. The document says canonical pointers are on main, but the pointer's owner differs. Resolve source-of-truth ownership before using a raw pointer as authoritative.
2. **State semantics:** persisted `step: 11` is legacy and must be preserved; new code permits steps 1–5. It is not clear whether step is a workflow iteration, protocol step, seed version, or something else across historical documents. Do not normalize or migrate state without owner approval.
3. **Provider roster:** PYRE marks some providers fired and others active; the Worker still defines many provider entries. These may represent different notions (idea, configured, eligible, available, active) and need a shared vocabulary.
4. **Privacy enforcement:** PYRE states T0/T1/T2 policy; the Worker router has no apparent tier parameter/gate in the inspected chat flow. The real intended data classes, provider eligibility evidence, and enforcement boundary are undecided/unverified.
5. **Telemetry:** `MASTER.md` says “8-key D1 batch”; `wrangler.jsonc` declares KV only and Worker code writes `SYS_USAGE` in KV. Establish whether D1 is planned, obsolete, or in another environment.
6. **A2A meaning and scope:** current code is a local task/worker lifecycle abstraction, not a demonstrated network Agent2Agent protocol or model fleet. Issue #1 describes manually pulling/hiring/firing models and integrating them into a loop; determine the desired product behavior and actual human intervention points.
7. **Approval authority:** docs require explicit human consent; code's Booleans do not prove identity and the Worker has direct tool call routes. Define what owner approval means technically and operationally, without treating model recommendation as approval.
8. **Current deployment and integrations:** unknown. No production URL, successful deployment evidence, live connection state, configuration inventory, provider account status, or user acceptance data was verified.
9. **Business/operating constraints:** “$0,” mobile-first, provider breadth, free-tier dependence, and the owner-investor model appear in project materials or user intent but their precedence, budget, desired user base, and tolerance for ongoing costs are not fully established.

Report conflicts and unknowns with source references and confidence. Do not fix, edit, deploy, connect accounts, test with real data, consume quota, or change credentials as a side effect of discovery unless the owner explicitly approves that particular action.

## 10. Decision and approval interface

The PM should determine the smallest reliable approval mechanism that preserves owner authority and avoids repeated clarification. Each owner-facing request should be self-contained and concise:

- **Decision requested:** one explicit decision.
- **Recommended choice:** selected by the responsible AI PM/research team, with reasons and alternatives.
- **Action and boundary:** exact change/action, systems/data affected, and what will not be done.
- **Evidence and uncertainty:** sources, confidence, unresolved assumptions, and material downside.
- **Cost/risk:** budget, quota, privacy, security, irreversibility, and rollback implications as relevant.
- **Owner response:** approve / decline / revise; never assume approval.

Internal research and reversible local analysis may be organized by the PM within the granted task boundary. External actions and material changes need the specific approval required by the owner and project rules. If the approval boundary itself is unclear, surface that as a decision; do not broaden authority by interpretation.

## 11. AI-to-AI context-window operating contract

The project needs continuity without forcing every model or the owner to reread the entire project history on each turn. The PM should design the context protocol; the following is a constraint to consider, not a mandated schema:

- Keep a **canonical durable project record** with provenance, last-verified date, and explicit status labels (`verified`, `documented`, `inferred`, `proposed`, `unknown`, `superseded`).
- Keep a **small current-work packet** for the active task: objective, accepted constraints, relevant evidence pointers, current position, next decision/action, owner approvals, and blockers.
- Treat previous AI outputs as claims until checked against repository artifacts or authoritative external evidence. Never let a generated summary silently supersede canonical records.
- Carry forward decisions and deltas, not full chat transcripts. Link to evidence rather than copying repeated descriptions. Exclude secrets, credentials, raw private user data, and unnecessary personal data.
- On a new model/context window, give the minimal stable project orientation plus the active work packet and canonical pointers. Ask the model to confirm ref/version and report contradictions before continuing consequential work.
- At handoff, record completed work only when evidenced, list incomplete work and the next required decision, and state what approvals do and do not authorize.
- Compress for token efficiency only after preserving provenance, security/privacy boundaries, decisions, and unresolved contradictions. “Minified” output must not obscure operational meaning.

The PM should decide how to partition long-lived project knowledge, tactical execution state, research evidence, and owner-facing updates so that the owner can remain an investor while AIs retain enough grounded context to execute efficiently.

## 12. Useful verified checks and their limits

- `cd PYRE-CORE && python3 -m unittest discover -s a2a -v` — 18 tests passed on the inspected snapshot.
- `cd ai-brain-hub && node --check src/index.js` — syntax check passed on the inspected snapshot.
- PYRE-CORE latest observed merge: PR #4, `a7fb324`; parent work includes `383754f` (local A2A MVP) and `90fd508` (governed task lifecycle).
- ai-brain-hub latest observed commit: `29ad8c3` (session management and SHA-256 hashing functions).

These checks do not prove production correctness, end-to-end compatibility between repositories, current provider status, security posture, privacy compliance, user acceptance, or roadmap completion.

## 13. Handoff success condition

This handoff is successful when the receiving AI PM can independently establish a trustworthy project model, choose and direct its own deep-research process, identify the real decision structure, and return a cohesive management foundation that reduces rather than adds to the owner's coordination burden. The PM—not this packet—decides the research plan and how best to turn findings into an actionable blueprint. The owner remains the investor/approver and manually verifies proposed approvals.
