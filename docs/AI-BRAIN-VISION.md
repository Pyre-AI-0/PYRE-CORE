# AI Brain: Job-Search Use Case and Platform Vision

**Status:** Proposal only; not approved architecture, implementation, or persisted project state.  
**Scope:** Sanitized product vision for a mobile-first, Android-oriented, free-first AI Brain that may use PYRE-CORE as its policy and handoff layer.  
**Repository note:** This repository is public. Do not add personal profiles, exact location, health information, contact details, account identifiers, credentials, real job-search records, email contents, or interview recordings here.

## Product objective

Explore a user-controlled assistant that reduces the manual effort of a job search and, later, can support a role-specific work assistant. The product should help the user make informed choices, not make consequential choices or external commitments on the user's behalf. Keep the system open to replaceable AI services and tools, but do not assume any provider, API, free quota, model, or capability is available until verified for the exact account and product surface.

“Free-first” means deny paid usage by default, display when a proposed action may consume a quota or incur a charge, and stop at limits. It cannot guarantee that third-party services, hosting, storage, or APIs will remain free. No paid fallback or silent model downgrade.

## Initial use case

1. User maintains an accurate, editable career profile: experience, skills, accomplishments, preferences, constraints, and writing preferences. Do not claim to model every human trait or infer sensitive attributes. User-provided content stays user-controlled and is minimized for each task.
2. User selects target roles, industries, locations at an appropriately coarse granularity, work mode, commute constraints, and salary range.
3. System discovers candidate jobs through permitted official APIs, feeds, or user-supplied links. Do not assume scraping is allowed; do not bypass access controls, CAPTCHAs, rate limits, or site terms. Do not automate LinkedIn access absent an authorized API and approved use.
4. System ranks opportunities with explainable fit factors and source links. Company, role, compensation, hiring-team, and interview information must be dated and sourced; label estimates and unknowns rather than inventing specifics.
5. System drafts a tailored, truthful resume and cover letter from verified profile facts. The user reviews and approves every application and any external submission. No invented experience, credentials, or claims.
6. System can later assist with interview preparation, scheduling, follow-ups, offer comparison, and post-interview notes, subject to the controls below.

## Android research lead: Shizuku

- Source: [timschneeb/awesome-shizuku](https://github.com/timschneeb/awesome-shizuku), reviewed 2026-12-14. It is a changing catalog of Android apps and developer libraries that use Shizuku, not an AI Brain SDK or a vetted dependency. The repository's `LICENSE` identifies CC BY-SA 3.0; GitHub's metadata classifier returned `NOASSERTION`. Link to the catalog rather than copying its listings. Check each separately linked project's license and maintenance before considering it.
- The catalog describes Shizuku as allowing apps to use some system APIs with elevated privileges through ADB on non-rooted devices. Treat Shizuku as an optional future Android capability adapter only if a concrete, user-approved requirement cannot be met through standard Android APIs and permissions. It is not required for the initial job-search workflow.
- Do not use Shizuku to bypass app/site controls, extract credentials, silently operate third-party accounts, or broaden permissions without user visibility. Any future adapter requires an explicit capability allowlist, clear user consent, least privilege, Android-version/device compatibility review, and a safe manual fallback.
- The catalog and its listed apps are discovery leads, not endorsements or security reviews. Do not bundle its app store, APKs, apps, or code into AI Brain as part of this proposal.

## Proposed phases

### Phase 0 — Portable manual workflow

Define the compact seed, task packet, evidence labels, career-profile schema, and job/application record using synthetic examples. Reuse existing project features before building infrastructure. Acceptance: one synthetic job can be evaluated, a truthful application draft produced, and a compact handoff transferred between two AI surfaces without chat-history copying. No accounts, external APIs, or private data.

### Phase 1 — Android personal workspace

Prototype only the smallest useful Android experience: editable profile and preferences, job records, ranking explanations, application status, and exportable handoffs. Prefer local storage and user-controlled export. Before real data, define threat model, backup behavior, encryption/key management, deletion/export, and recovery. No always-on service is assumed.

### Phase 2 — Read-only integrations

Evaluate narrowly scoped, official integrations one at a time. Gmail begins read-only and user-initiated or with a clearly explained, consented notification flow. Minimize message data; extract only relevant metadata, never persist full message bodies or one-time codes in AI prompts, logs, or analytics. Calendar events should initially be drafts for user confirmation. Check current scopes, terms, quota, retention, and revocation behavior before each connection.

### Phase 3 — User-approved actions

Only after prior phases pass privacy and reliability gates, consider preparing application submissions, follow-up messages, calendar changes, or email organization for explicit per-action review. No automatic application submission, negotiation, credential entry, or destructive email action in the initial product. Provide preview, destination, evidence, undo/recovery where possible, and a clear audit record.

### Phase 4 — Interview and offer support

Provide role- and company-specific study plans, accessible and adjustable learning formats, interview notes, and sourced offer comparisons including compensation, duties, work mode, and commute assumptions. Recording or live assistance requires participant consent, applicable policy/legal review, visible disclosure, and user control. No covert recording or undisclosed real-time coaching intended to misrepresent unaided performance. Keep post-interview notes private and deletable.

### Phase 5 — Optional role-specific assistant

Consider a job-specific assistant only after the user accepts an offer and explicitly configures it. Keep employer data separated from personal job-search data; honor employer policies and access controls. This phase is outside the first usable slice.

## Safety, privacy, and user control

- Treat unclassified content as private and do not send it to external AI. Use synthetic/public data for early tests.
- Never place passwords, recovery codes, OAuth secrets, or one-time codes in model context, repository files, telemetry, or handoffs. Use the Android system credential manager or a separately selected reputable password manager; AI must not store or reveal credentials.
- Do not automatically delete application emails. Prefer user-reviewed labels or archive suggestions; destructive actions require explicit confirmation and a recoverable path.
- Do not send applications, messages, calendar invites, or negotiation responses without user review and approval. The system may prepare drafts and reminders.
- Minimize location precision. Store a coarse user-selected area or radius, not an exact home address, unless a separately approved feature demonstrably needs it.
- Avoid unauthorized scraping and access-control circumvention. Prefer official APIs, feeds, or user-provided job links; verify each source's current rules.
- Keep an explicit separation between policy (PYRE-CORE), runtime evidence (any AI Brain implementation), and non-binding discovery catalogs. Never infer private repository contents.
- No autonomous self-modification, account connection, provider onboarding, or new agent installation. New tools and skills require source review, permission review, a bounded test, and human acceptance.

## Efficiency and orchestration

Optimize for **useful, safe outcome per unit of human effort, time, tokens, and money**, subject to minimum quality, privacy, and accuracy thresholds. Token reduction is not success if it causes missed evidence, false claims, or extra human rework.

Use a compact, versioned seed that points to canonical files; pass only the active task, necessary evidence, privacy tier, expected output, and stop condition. Assign each AI/tool a bounded role and return a small structured result. Track actual usage only when the platform exposes it; mark unavailable values as unavailable, never estimate. Compare approaches on measured task quality, corrections, human minutes, tokens/credits, latency, and cost. No provider is presumed free or best; check product-surface-specific quotas and terms. Hard quota or cost limits stop the task rather than trigger an unapproved paid route or privacy downgrade.

“Learning” means human-reviewed, version-controlled improvements to prompts, workflow templates, and evaluation cases. Do not train on private data or let the system silently alter policy, permissions, code, or user profile.

## First acceptance criteria

- A synthetic profile and synthetic job produce a sourced, explainable fit summary and truthful draft.
- No application or external communication is submitted without explicit user approval.
- The user can see what data would leave the device and which provider receives it before any external transfer.
- No secrets, one-time codes, real email content, exact location, or personal profile details enter repository content or logs.
- The task can be handed to another AI using a compact pointer and delta, without copying conversation history.
- Usage and cost are zero for the manual exercise; any service with uncertain billing or quota is not called.
- Quality, privacy, and factuality gates take precedence over minimizing tokens; measured improvements are reproducible and reversible.

## Open decisions

- What single task should be the first Android slice: job-fit review, application tracking, or resume drafting?
- Which existing Android and AI-project features can support the manual workflow before custom code?
- What is the approved data classification and local-storage/backup model for a real career profile?
- Which job sources permit the intended discovery and use, and what official interfaces are available?
- Which provider surfaces have verified $0 quotas and acceptable data terms for the specific use?
- What accessible interaction and learning options should be user-configurable without requiring sensitive inference?
- What outcome and quality thresholds justify adding automation or a backend?

**Stop condition:** Until these decisions and the privacy model are reviewed, this document is a product proposal only. It authorizes no account connection, API use, scraping, repository-state change, deployment, or real-data test.