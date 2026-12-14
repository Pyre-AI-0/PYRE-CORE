# PYRE Efficiency Research and Blueprint Next Step

**Checked:** 2026-12-14  
**Status:** Research note and next-step proposal only; not accepted architecture, implementation, or persisted project state.  
**Research cost:** No paid research service or API call used. This session's model/token usage is unavailable.

## Objective

Develop an Android-first, free-first AI Brain for job-search assistance while reducing repeated user effort and handoff/context cost. Optimize useful, safe outcomes subject to minimum privacy, truthfulness, and human-control gates—not tokens alone. Reuse existing apps and components before building a runtime. Do not treat free quotas, APIs, or privacy terms as stable without current first-party evidence.

## Current evidence and access boundary

- Read this session's public GitHub research leads, selected README/security/permission files, and repository license metadata on 2026-12-14. These are source-published claims, not tested products or endorsements.
- The visible candidate set is linked in the research handoff/repository review: a phone-based Android development workspace; a permission-modular Android MCP SDK; virtual-screen and accessibility/Shizuku agents; a multi-provider Android AI client; and an on-device GUI model. Candidate projects are for comparative investigation only.
- The Android MCP SDK's own security documentation describes confirmation gates and read-only/tool disabling, but also warns about broad permission effects, HTTP network exposure, bearer-token access, prompt injection, and optional unencrypted audit arguments. Do not enable wide phone capabilities for an early job-search test.
- GitHub metadata/readmes report differing licenses (MIT, Apache-2.0, AGPL-3.0). Verify exact files, dependencies, bundled assets/models, current license text, maintenance, and privacy before adoption or redistribution. A repository license does not certify its dependencies or service terms.
- Direct retrieval of official Google Gmail/Calendar, Android background/accessibility policy, LinkedIn terms/API access, Workday terms, and Shizuku documentation failed because the domains did not resolve from this environment. Therefore Gmail scope/review requirements, Workday scraping terms, LinkedIn access restrictions, free quotas, and related claims remain **unverified here**. Do not convert an external AI's claims into project policy without source/date evidence.
- No private `ai-brain-hub` source, account controls, device, actual job data, provider endpoint, or current platform quota was inspected or tested.

## Three materially different paths

| Path | Advantages | Costs/risks | Disposition |
|---|---|---|---|
| Compose existing apps; no new runtime | Fastest learning; avoids premature infrastructure; can use present Android AI/project features and manual files | More repeated user steps; provider privacy/free status unknown | Use as baseline for first synthetic test |
| Local-first Android job workspace with replaceable AI adapters | Owns profile/job/application data and handoff; minimizes vendor lock-in; supports deliberate later integrations | Requires app work, storage/threat model, and measured provider integration | Likely destination only if baseline exposes a recurring, high-cost manual gap |
| UI agents, Shizuku/accessibility, email and job-site automation | Potentially removes repetitive taps and monitoring | Broad permissions, fragile UI, secrets/OTP exposure, policies/terms, quotas, audit/retention, user consent | Defer; no scraping/access-control bypass or unattended consequential actions |

Do not infer that a catalogue or existing agent is safe, free, suitable, or permitted just because it is open source or supports MCP. Existing apps may be valuable as a test harness without adopting their code.

## Recommended falsifiable first test

Use one synthetic profile and three synthetic job descriptions, including a listing with missing or contradictory data. With the existing manual AI workflow:

1. Produce a sourced, explainable fit ranking and identify missing evidence.
2. Draft truthful resume/cover-letter bullets using only the supplied fictional profile facts.
3. Transfer the result to a second AI using the compact seed plus relevant pointers, not chat history.
4. Record human minutes, correction count, unsupported claims, handoff success, text size, and model usage only where the platform actually reports it.

Hard pass gates: zero fabricated personal qualifications; every job-specific claim traces to the supplied job source; unknowns remain labeled; no external submission, account connection, real personal data, or paid call. Establish the baseline before comparing an existing Android workspace/client. Do not set token weights until actual telemetry exists. If manual completion is adequate, do not build. If one repeatable step dominates time/corrections, prototype only that step.

## Vigorous blueprint research phase (proposed)

Proceed in bounded evidence batches; parallelize independent source checks, not the synthesis or user decision.

**Batch A — official access/policy gates:** Retrieve current primary documentation for Gmail API scopes and data-use/verification; Calendar scopes; Android background execution and accessibility-service policy; LinkedIn API/program access and user terms; Workday public job-source interfaces and terms; Shizuku developer/permission model. For each claim capture exact URL, product surface, plan/region if relevant, update/publication date, access date, observed text, and unresolved questions. If source unavailable, mark UNVERIFIED and stop dependent design claims. Do not log in, probe APIs, scrape protected pages, bypass controls, or send personal data.

**Batch B — reuse candidates:** Shortlist no more than three projects/components against Android compatibility, offline/local operation, permissions, security model, license/dependency obligations, maintenance/release evidence, accessibility, portability, and verified cost/privacy. Separate a ready-made user app from a reusable SDK and from a research catalog. Read relevant source/config/security files only; do not install or run agents in this research phase.

**Batch C — path decision:** Compare compose/manual, local-first app, and controlled device-agent approaches by setup effort, recurring human minutes, quality/corrections, data exposure, portability, availability, token/credit use (measured or unavailable), and failure recovery. Identify which pieces can proceed independently and which depend on legal/privacy/account findings.

**Deliverable:** one decision-oriented blueprint amendment with evidence ledger, alternatives rejected and why, a reversible first phase, stop/rollback, and one acceptance test. Avoid a year-long platform build: defer advanced agent bus, scraping, live interview control, and friends-scale distribution until the first slice demonstrates value.

**Research limitation:** this environment's DNS failure blocked direct official pages. Re-run Batch A with a browser/search AI that can access first-party documentation; require URLs, dates, and quoted claim summaries. Use public/T0 queries only, and no paid tools. Do not assume Endless, Copilot, or another platform can access this chat or private implementation.

## Proposed efficiency-scout skill behavior

Enhance `docs/skills/pyre-continuity-efficiency/SKILL.md` with a quiet, triggered “non-linear alternative scout”:

- Trigger only when a PYRE conversation considers a roadmap, repeated manual work, integration, handoff friction, delay, or cost—not on unrelated/simple tasks.
- Offer at most one high-leverage alternative per turn, framed as **reuse / avoid / build differently**, with evidence status, privacy/cost unknowns, estimated setup burden clearly labeled as an estimate, and a small falsifiable test.
- First search existing project capabilities, prior decisions, and reviewed tools; do not rediscover the same option without new evidence.
- Rank options behind hard privacy, truthfulness, consent, and no-paid-without-approval gates. Do not optimize tokens at the expense of accuracy or user effort.
- Capture corrections as candidate workflow lessons with provenance. Only promote a lesson into the skill after human confirmation; no model-weight training or autonomous policy/code modification.
- Keep research bounded and return one next decision/action. Do not require the user to answer questions already resolved by the seed or accessible project docs.

This is a proposal; the existing skill file was not modified in this research update.

## New GitHub/Copilot handoff preparation

`ipyree/PYRE-CORE` is public, so a new GitHub account can read it without being invited. To enable writes from a new account/session, the repository owner must grant that account write access to this repository, and the new Copilot session must separately authorize its GitHub integration/App for this exact repository. These are distinct permissions. Use the narrow repository grant; do not share PATs, passwords, or recovery codes. Do not transfer ownership merely to hand off a project unless that separate migration is intentionally chosen.

Copy this first message into the newly authorized Copilot session:

```text
Continue PYRE-CORE from the proposal branch. First read HANDOFF-SEED.md, then docs/PROJECT-STATUS.md, MASTER.md, STATE.json, and the relevant research/decision file. State exactly what you accessed. Persisted state is tid=s18-001, step=11, op=handoff; step 11 is not a seed version. Read the file-local seed revision from HANDOFF-SEED.md; do not infer official vN. Work remains proposal-only unless an approved merge says otherwise. Review docs/research/2026-12-14-efficiency-and-blueprint-next-step.md and docs/skills/pyre-continuity-efficiency/SKILL.md. The immediate work is Batch A official-source verification, public/T0 only, no API probes, no account connection, no paid research, and no Git edit without exact approval. Return a compact source/access report, then one next action.
```

Before relying on the new session, verify it can read the proposal branch and that its GitHub integration has repository-scoped write permission. Do not use a secret token in the handoff. This note does not authorize a write or merge.

## Sources inspected (access date 2026-12-14)

- GitHub public catalog/repository: https://github.com/timschneeb/awesome-shizuku (discovery lead; catalog license CC BY-SA 3.0; individual projects have separate terms).
- GitHub community Copilot context/memory patterns: https://github.com/github/awesome-copilot/blob/main/instructions/memory-bank.instructions.md and https://github.com/github/awesome-copilot/blob/main/instructions/context-engineering.instructions.md (community contributions, not product guarantees).
- Evidence-based workflow diagnosis pattern: https://github.com/obra/superpowers/blob/main/skills/diagnosing-superpowers/SKILL.md (pattern reference; not adopted wholesale).
- Existing Android projects and selected security docs: links are provided as repository cards in the research transcript and can be retrieved from the proposal's source review; none was installed or run.
- Official primary URLs attempted but unavailable from this environment: `https://developers.google.com/gmail/api/auth/scopes`, `https://developers.google.com/gmail/api/policy`, `https://developers.google.com/workspace/calendar/api/auth`, `https://developer.android.com/develop/background-work/background-tasks/persistent/getting-started/define-work`, `https://support.google.com/googleplay/android-developer/answer/10964491`, `https://www.linkedin.com/legal/user-agreement`, `https://learn.microsoft.com/en-us/linkedin/shared/authentication/getting-access`, `https://www.workday.com/en-us/legal.html`, `https://shizuku.rikka.app/guide/setup/`, and `https://shizuku.rikka.app/guide/developer/`.
