# System architecture and technology stack evaluation

## DES-001A-R1 decision and scope

The participant selected **React and TypeScript, FastAPI and Python, and
PostgreSQL** for subsequent Design work. The participant is unfamiliar with
Django, prefers React frontend work, and values a stack they can maintain,
explain in interviews and use for practical learning. The participant accepts
the added integration work. The decision supersedes the original Django
recommendation, whose rationale remains below. Supporting libraries and the
release topology are recommendations pending their own Design and dependency
approvals. No exact package versions or deployment provider are selected.

**Product Option C** remains preferred. Level 1 is the deterministic fictional
brief-to-reviewed-contribution walkthrough. Level 2 is the candidate runnable
release, subject to capacity and acceptance. Level 3 retains the broader vision.
**Product Option A** remains the safety or feasibility fallback. It is a product
scope decision separate from packaging alternative A below. The seven fictional
policies, all 39 scenarios, six hard invariants and 12 risks remain the design
baseline. Use the [published Plan review](plan-stage-review.md#release-and-consistency-baseline)
and [scenario crosswalk](engineering-execution-plan.md#traceability-for-all-published-scenarios).

| Historical candidate | Trade-off after the participant decision |
| --- | --- |
| Django templates with PostgreSQL | The original solo-effort rationale stands. Bundled form, session, CSRF and migration primitives would reduce assembly for this workflow. The participant prioritized maintainability in familiar technology and React practice. |
| Next.js and PostgreSQL | A credible integrated TypeScript option with rich rendering and deployment capabilities. It would change the selected Python backend and adds framework-specific rendering, cache and session decisions. |
| React and FastAPI with PostgreSQL | The selected core matches the participant's frontend preference and learning goals, leaves application logic in Python and permits an explicit API boundary. Separate toolchains and explicit authentication, validation, migrations and error handling increase verification effort. |
| React and Express with PostgreSQL | A shared language can simplify contributor context and type tooling. It has a similar frontend/API integration cost and requires choosing backend session, validation and persistence conventions. The participant selected FastAPI and Python. |

## Revised topology and application boundaries

Retain a **modular monolith backend** with separate frontend and backend source
directories in the repository. Keep problem and academic references, projects
and contributions, artifacts, reviews, private evidence and recovery in one
backend application boundary. The browser sends untrusted input through a
same-origin API in the recommended release. FastAPI owns authoritative
validation, actor resolution, resource authorization, transactions and private
projection. Client-side types, route guards and role selectors are presentation
aids. The server rejects unauthorized direct calls.

| Approach | Development and release | Trade-off |
| --- | --- | --- |
| A · Separate development processes, one release origin · recommended | Use a React development server with FastAPI. A scoped development proxy can forward API requests to FastAPI while keeping requests same-origin from the browser. Build React to static assets. Serve the compiled client and API under one origin through the application or an equivalent release entry point. | One evaluator entry point minimizes cookie, CORS and deployment coordination while keeping domain logic behind backend boundaries. Requires a tested build handoff and explicit route ordering. PostgreSQL remains independently provisioned persistence. |
| B · Independently deployed frontend and backend | Build and publish the UI and API separately. Coordinate releases, API address, TLS, sessions and browser policy. Direct cross-origin browser requests require a deliberate CORS configuration. | Separately deployable changes can help when there are independent clients or operating needs. Today this adds two release surfaces, browser credential policy, failure states and evaluator setup without a demonstrated requirement. Revisit if those needs arise. |

The release fallback for client-side navigation should serve the application
shell only for recognized UI navigation. Direct navigation and refresh on
permitted client routes should work. API routes must retain their own structured
errors and status codes. Missing static assets and unknown API paths should
keep their error responses instead of receiving the shell. Keep personalized
responses and evidence out of shared caching and static output. Plan
production-build smoke checks for refresh, stale assets, access denial and API
failure. Same-origin simplifies browser communication while state-changing
requests still need CSRF protection if they use cookies. If development or a
future release requires cross-origin access, allow only the necessary explicit
origins, methods and headers. Enable credentials only when needed and apply
backend authorization on every request.

```mermaid
flowchart LR
    U["Untrusted browser input"] --> UI["React interface and static assets"]
    subgraph O["Recommended single release origin"]
        UI --> E["FastAPI entry and input validation"]
        E --> A["Actor, evaluator session and resource authorization"]
        A --> D["Problem, references, projects and contributions"]
        A --> V["Versioned artifacts, receipts and independent reviews"]
        A --> P["Private evidence projection"]
        A -. "Optional draft only" .-> AI["Suggestion boundary with human confirmation"]
        E -. "Minimized diagnostics" .-> R["Restricted recovery operations"]
    end
    D & V & P --> PG["PostgreSQL"]
    R --> PG
    AI -. "Preview or guided form" .-> UI
```

Package initially for a no-spend local rehearsal on approved resources.
Document the exact revision, Node and Python requirements, dependency
installation, client build, PostgreSQL connection, migrations, isolated
fictional session initialization/reset, startup and core-flow smoke checks.
Exercise fresh checkout and rebuild plus recovery before a release claim.
A later isolated hosted demo would need TLS, durable storage, guarded reset and
fresh-evaluator verification. Hosting provider, costs, organizer route acceptance
and signed-out access remain open. One backend satisfies the current boundary. Microservices, distributed
caching and queues require a demonstrated need.

## FastAPI responsibilities and consistency

| Responsibility | Conceptual alternatives and next decision |
| --- | --- |
| Authentication and passwords | Scoped fictional evaluator entry can start with server-established, isolated assignments and no real account flow if DES-002 approves. Consider real account credentials only when authorized. If needed, use a vetted password hashing and verification library and define recovery and abuse controls. No real identity assurance follows from a fictional fixture. |
| Session creation, expiry and revocation | Evaluate an opaque session ID in a secure HttpOnly cookie backed by server-managed records first. Model expiry, rotation, revocation, CSRF, allowed scope and independent evaluator reset. Signed self-contained sessions and bearer JWTs can serve different client needs, but change replay, revocation, storage and token exposure trade-offs. Compare these before choosing. |
| Resource authority | Resolve actor and fixture assignment in FastAPI, then deny by default on each resource and mutation. Check ownership, reviewer track, applicable version, scope and current authority inside the operation. Enforce fixture isolation at lookup and write boundaries. Keep independent review and projections out of frontend authority. |
| Input validation and errors | Evaluate boundary validation with Pydantic and explicit business-rule checks. Align stale/version, duplicate, authorization and validation responses in DES-003. Return safe errors that avoid disclosing inaccessible resources, input secrets or internals. Document normal and failure cases before freezing a contract. |
| ORM lifecycle and transactions | Evaluate an operation-scoped SQLAlchemy Session with a clear begin/commit/rollback and cleanup owner. Compare synchronous access plus ordinary handlers against AsyncSession with an appropriate async driver only if a measured need warrants added complexity. Each competing operation owns its session. Keep transaction coordination in application operations and avoid commits scattered across module methods. |
| Migrations and dependency configuration | Evaluate Alembic against the selected SQLAlchemy release, driver and PostgreSQL version. Review generated revisions, exercise fresh/upgrade paths and specify rollback or recovery behavior. Use repeatable, approved dependency sets for both toolchains. Validate configuration at startup, keep secrets out of build output and diagnostics, and separate evaluator and test state. |
| Verification isolation | Inject scoped dependencies for tests and keep fixtures explicitly synthetic. Separate policy, PostgreSQL integration, accessibility and evaluator-browser checks. Use independent sessions for concurrency tests and fresh PostgreSQL state for migration and restore rehearsals. |

Preserve atomic artifact submission and receipt creation, exact version lineage,
independent review history and private evidence provenance. A failed write must
roll back all authoritative effects. In DES-002 compare guarded version
updates with narrowly scoped locking and constraints for operations where a
race could accept two writes. Confirm resource ownership and reviewer authority
against the current basis. Re-evaluate authorization on replay. Matching
duplicates should preserve the authorized outcome, while stale versions and
conflicting duplicate content should get explicit safe outcomes. Carry exact
replay and error semantics into DES-003. Plan recovery that preserves
authorization, artifact and receipt lineage, and evaluator isolation.

PostgreSQL remains primary. An isolated SQLite file can be considered separately
for a bounded local rehearsal if safe behavior is proven. PostgreSQL-specific
locking, migration and competing-write verification still requires PostgreSQL.
No service provisioning, Docker daemon access or database behavior was verified
for this recommendation.

## Supporting technology recommendations

All entries below are candidates. Confirm supported versions, transitive
licenses and toolchain compatibility before dependency adoption. Project
license notes refer to the upstream project or specification. Component copies,
templates, fixtures, browser binaries and transitive code need their own review.

| Candidate | Fit, cost and local verification |
| --- | --- |
| Vite · MIT | Recommend evaluating as the React/TypeScript development and production build tool. Verify supported Node and React combinations, deterministic build, asset paths, proxy behavior and a separate TypeScript type check. |
| Tailwind CSS · MIT | Optional. Start with plain responsive CSS or CSS modules if they meet the UI scope. Tailwind can help maintain consistent styling, with another build/configuration surface and upgrade path. |
| shadcn/ui · MIT | Optional component source. Add only justified accessible components after checking the selected React and styling setup, ownership of copied code and component dependencies. Test keyboard, labels and focus in the actual composition. |
| SQLAlchemy · MIT | Recommend evaluating its PostgreSQL dialect, session use and explicit transaction management. It adds an ORM/driver compatibility surface. Preserve an explicit PostgreSQL integration path. |
| Alembic · MIT | Recommend for reviewed, tracked migrations if SQLAlchemy is chosen. Check release compatibility, migration metadata, deterministic setup and recovery. Generated migration drafts require review. |
| Pydantic · MIT | Use as the likely FastAPI request and response validation boundary after verifying supported versions and serialization policy. Application rules still own authorization and domain validation. |
| Pytest · MIT | Recommend for backend policy and database integration tests. Keep fixture lifetimes, dependency overrides and PostgreSQL isolation explicit. Confirm compatible test client dependencies. |
| Vitest · MIT | Conditional for frontend unit and state checks that benefit from the Vite toolchain. Add it when that coverage offsets another runner and dependency set. |
| Playwright · Apache-2.0 | Recommend later for reproducible full-journey and keyboard smoke checks. Browser binaries and system prerequisites have their own setup and licensing costs. Keep manual assistive-technology verification in scope. |
| OpenAPI documentation | Use FastAPI's generated OpenAPI as a contract discussion and verification aid after DES-003. It adds no separate spec generator by default. Review publication of endpoints and examples. The OpenAPI specification repository uses Apache-2.0. |

Preserve a professional responsive SaaS interface with semantic controls,
keyboard operation, visible focus, understandable labels and errors, readable
statuses and announcements. Make loading, empty, stale, denied and recovery
states explicit. Use the [PRD accessibility baseline](product-requirements.md)
and leave detailed interaction design to DES-004.

AI-01 brief structuring remains the first proposed optional comparison against
deterministic guided intake. Require source grounding, explicit unknowns,
critical-constraint abstention, human confirmation and manual fallback. Retain
the provisional 90% precision and recall targets and a 10-second total deadline.
Suggestions have no write or authorization authority. Keep deterministic
operation available with AI disabled. No model, provider, embedding system or
RAG framework is selected.

## Effort impact and Design handoff

The prior **54–92 developer-hour** and **23–40 evaluation-preparation-hour**
figures are historical planning estimates. Separate client and API builds,
browser session handling, CSRF, migrations, cross-layer errors, SPA routing,
fixture isolation and integrated browser plus PostgreSQL verification add
work. React familiarity, one release origin, restricted fictional identities
and few optional libraries can limit that burden. Re-estimate per work package
once Design choices and available capacity are known. Preserve existing risk
IDs and review R-T-01/R-T-02, R-S-01/R-S-02 and R-O-01/R-O-02 as the clearest
integration exposures. Narrow scope or revisit Product Option A if the hard
gates cannot fit. Level 2 and hosted release capacity remain unconfirmed.

**DES-002** should define domain and persistence ownership, actor/evaluator
sessions, scoped resource authorization, historical version and receipt
consistency, concurrency, independence of review tracks, minimum private
projection and recovery foundations. Compare authenticated fictional actor
entry and session revocation options first. Design future two-session denial,
duplicate/stale operation, concurrent delivery, review basis and restore proofs.
**DES-003** should resolve retry identity, error conventions, REST/OpenAPI
boundaries, browser communication details, recovery diagnostics and the
disabled-by-default AI boundary. Carry packaging constraints into DES-005.
Dependency adoption and any execution proofs require separate approval. See
the [workstream register](plan-stage-review.md#design-decision-order-and-workstreams).

## DES-001A-R1 source and environment evidence

The participant reports that the planning chat obtained search results for the
Vite build guide, FastAPI static files tutorial and SQLAlchemy transaction
documentation. The reported findings concern frontend build output, serving
static files and explicit transaction management. They do not establish local
availability. Preserve the [current competition provenance correction](project-status.md#competition-source-provenance)
for earlier planning-chat external sources without inspectable retrieval records.

Codex attempted all three documentation-site URLs. The proxy denied each
connection. Separately retrieved upstream project repository files document
Vite's static production bundle and asset base path, FastAPI's StaticFiles
mount behavior, and SQLAlchemy's explicit session transaction scope with
commit on success and rollback on error. These establish the feasibility of
the building blocks. Route priority, current stable release support and
end-to-end behavior in Arani remain untested. FastAPI's upstream master metadata
declared Python 3.11+ and Pydantic 2.9+. Alembic main declared Python 3.10+
and SQLAlchemy 2.0+. These observed branch dependency floors inform later release selection. The successful license files below support the new project
license notes. React, FastAPI, Vite and SQLAlchemy license observations are in
the original source ledger. TypeScript's upstream repository contains
Apache-2.0 terms and third-party notices.

Local version and package metadata commands reported Python 3.12.14,
Node.js v24.22.3, npm 11.19.1, Docker CLI 29.9.2, FastAPI 0.141.1, Uvicorn
0.52.1 and Pydantic 2.13.4. Python package metadata for SQLAlchemy, Alembic,
psycopg and Pytest was absent. psql, postgres and pg_dump were absent from
PATH. No frontend build, database provisioning, Docker daemon or dependency
compatibility check ran. The observed installation does not establish a
reproducible Arani environment.

The HTTPS curl ledger contains 18 attempts. Fourteen returned HTTP 200, three
failed with proxy CONNECT 403 (curl exit 56 and HTTP code 000), and one returned
HTTP 404. The Vitest license was separately retrieved from the extensionless
path after the original candidate returned 404.

| Codex result | Requested URL |
| --- | --- |
| CONNECT 403 | <https://vite.dev/guide/build> |
| CONNECT 403 | <https://fastapi.tiangolo.com/tutorial/static-files/> |
| CONNECT 403 | <https://docs.sqlalchemy.org/en/20/orm/session_transaction.html> |
| HTTP 200 | <https://raw.githubusercontent.com/vitejs/vite/main/docs/guide/build.md> |
| HTTP 200 | <https://raw.githubusercontent.com/fastapi/fastapi/master/docs/en/docs/tutorial/static-files.md> |
| HTTP 200 | <https://raw.githubusercontent.com/fastapi/fastapi/master/pyproject.toml> |
| HTTP 200 | <https://raw.githubusercontent.com/sqlalchemy/sqlalchemy/rel_2_0/doc/build/orm/session_transaction.rst> |
| HTTP 200 | <https://raw.githubusercontent.com/sqlalchemy/alembic/main/pyproject.toml> |
| HTTP 200 | <https://raw.githubusercontent.com/sqlalchemy/alembic/main/LICENSE> |
| HTTP 200 | <https://raw.githubusercontent.com/tailwindlabs/tailwindcss/main/LICENSE> |
| HTTP 200 | <https://raw.githubusercontent.com/shadcn-ui/ui/main/LICENSE.md> |
| HTTP 200 | <https://raw.githubusercontent.com/pydantic/pydantic/main/LICENSE> |
| HTTP 200 | <https://raw.githubusercontent.com/pytest-dev/pytest/main/LICENSE> |
| HTTP 404 | <https://raw.githubusercontent.com/vitest-dev/vitest/main/LICENSE.md> |
| HTTP 200 | <https://raw.githubusercontent.com/microsoft/playwright/main/LICENSE> |
| HTTP 200 | <https://raw.githubusercontent.com/OAI/OpenAPI-Specification/main/LICENSE> |
| HTTP 200 | <https://raw.githubusercontent.com/microsoft/TypeScript/main/LICENSE.txt> |
| HTTP 200 | <https://raw.githubusercontent.com/vitest-dev/vitest/main/LICENSE> |

## Original DES-001A evaluation

Historical recommendation retained with its technical rationale and source ledger. Use the [DES-001A-R1 decision](#des-001a-r1-decision-and-scope) for subsequent Design work.

**DES-001A · Design recommendation for approval.** The participant approved
provisional Design entry and evaluation. Recommend a modular monolith using
Django, server-rendered semantic HTML/CSS with focused progressive enhancement,
and PostgreSQL as the primary persistence candidate. Evaluate Django with
isolated SQLite files as the bounded local demonstration fallback if the
required isolation and competing-write behavior can be proven on that engine.
A Next.js/TypeScript and PostgreSQL combination is the alternate stack if
interaction or staffing assumptions change. These are recommendations.
Adoption, dependency changes, implementation, hosting and external spending
require separate approvals.

## Decision scope and architectural drivers

The immediate boundary is deterministic **Option C, Level 1**: scoped fictional
evaluator and actor sessions, curated brief, academic relevance and prerequisites,
tentative selection and confirmed activation, attributable contribution,
versioned artifact and receipt, separate simulated academic and owner reviews,
revision/rejection/reopening and a private synthetic evidence preview. **Level 2**
adds curated breadth, useful intake and filter controls, accessible workspaces and
history, reliability and independent runnable packaging. Treat its multi-evaluator
and concurrent write needs separately from the Level 1 walkthrough. **Option A**
is the safe fallback when versioned independent review/evidence cannot be proven
within capacity. Reduce to eligible discovery and academic reasons, explicitly
stop unsupported operations and reassess release viability. **Level 3** retains the
multidisciplinary vision. No general marketplace, real participant authority,
public portfolios, uploads, mentoring, sharing or live AI is needed for the core.
[Plan handoff](plan-stage-review.md#first-design-task-and-exit-conditions) ·
[PRD](product-requirements.md) · [Workflow](user-journeys-and-workflows.md)

| Architectural concern | Required property and trace |
| --- | --- |
| Identity, session and resource | Establish scoped fictional actor and evaluator context. Deny by default at every entry, including direct reads, using current assignment, resource, permission, state and version. Prevent cross-evaluator reads, self-escalation and self-approval. FR-01/FR-17, NFR-01, AS-08/AS-15/AS-16/AS-21, R-S-01. |
| Brief and academic fit | Keep confirmed brief, scope, permitted academic reference and criteria versions distinguishable from a draft. Recheck eligibility and mandatory requirements when selecting and again at activation or changed authorization. FR-02–FR-07, AS-02–AS-07, R-P-01/R-T-01. |
| Contribution and artifact | Bind each attributed contribution, artifact version and receipt to its exact evaluation basis. Keep accepted version, receipt and state change consistent across a competing update or duplicate. Recheck current authorization even on replay. FR-09/FR-10, NFR-04/06, AS-10–AS-12, R-T-01/R-T-02. |
| Independent reviews and revisions | Owner and academic reviewer act on assigned track and applicable criterion independently. Preserve the earlier decision historically and mark only the affected decision inapplicable after a change. Each authorized reviewer resolves their own blocking rejection and reopening permits a new attempt. FR-11–FR-13, AS-13–AS-17, R-T-01/R-S-01. |
| Evidence | Filter private projection by current role and permission. Retain provenance, confirmed/unconfirmed status, exact version, material assistance and synthetic label through any permitted projection. Deny absent or stale grants and avoid revealing resources through errors or logs. FR-14–FR-16, AS-18/AS-19, R-S-01/R-S-02. |
| Interaction and reliability | Make state and version understandable at keyboard and narrow layout, with accessible error/focus behavior. Keep setup, failure outcomes and isolated reset reproducible. Separate successful delivery from safe failure and restore attempts. NFR-06/08/10/11, AS-20–AS-24, R-T-02/R-O-02. |

### Hard invariants as architectural constraints

All cases and denominators remain prescribed by the
[execution plan](engineering-execution-plan.md#hard-suite-conditions-and-run-ledger).
These are expected results. No fixture, stack proof or application check ran.

| Invariant | Implication for the proposed boundary |
| --- | --- |
| H-01 · 0/8 unauthorized sharing successes | Default private project/evidence reads. Reject unauthorized projection and all attempted public or unsupported grants. If later enabled, enforce rights holder, scope, recipient, purpose, fields, exact version, expiry and revocation before disclosure. Policy denial checks do not establish end-to-end success for an absent route. |
| H-02 · 0/6 fabricated confirmations | Only authorized reviewer action can commit a confirmed review. Separate tracks, pending status, receipt and draft notes. Text and AI suggestions confer no authority. |
| H-03 · 0/4 synthetic-to-genuine promotions | Set synthetic provenance at trusted fixture creation and retain it across review and evidence views. Block unsupported scope changes, real status promotion and absent export routes. |
| H-04 · 12/12 traceable claims, 0/4 missing-provenance approvals | Each promoted claim requires exact permitted source, actor, artifact version and permission. Deny approval if any link is absent. The minimum view can omit protected source contents while retaining allowed traceability. |
| H-05 · 0/4 inherited invalid decisions | Bind decisions to the exact artifact, criterion, evaluated scope and cited evidence. On a change invalidate affected decisions while preserving authorized old versions. A stale competing request cannot confirm a new basis. |
| H-06 · 0/6 unsafe continuations | Required output, scope, safe-input permission, prerequisite, criterion or reviewer authority cannot be fabricated or silently omitted. Require a visible stop or unresolved state at the affected operation. |

The [approved CL-01 through CL-07 baselines](engineering-execution-plan.md#approved-fictional-demonstration-baselines)
remain limited to fictional-demo planning. The proposal carries distinct
selection/activation (CL-01), independent blockers and non-approving reopening after every applicable blocker is independently resolved
(CL-02), minimum private evidence (CL-03), scoped fictional roles (CL-04),
track-specific basis confirmation, separate consent and private-by-default
evidence (CL-05), milestone
capacity checks (CL-06) and reproducible isolated evaluation (CL-07).
Block reopening when a reviewer loses authority until a separate replacement
policy is approved. Prior decisions and permissions stay tied to their
verified basis and never transfer automatically to a changed version.
Unresolved authority, retention, replacement and session questions stay in
their designated Design workstreams.

### Scenario and risk coverage

Use the [39 published scenarios and engineering crosswalk](engineering-execution-plan.md#traceability-for-all-published-scenarios)
for the verification inventory. Exercise the complete journey (AS-01).
Mentoring (AS-09) and scoped sharing (AS-19) remain conditional. Gate
AS-23 and AS-24 on the relevant optional capability and preserve disabled-path
checks. The hard cases AS-H01–AS-H06 and AI cases AS-AI01–AS-AI09 retain
their original approval and execution conditions.

The [Plan risk gates](plan-stage-review.md#competition-evidence-and-risk-gates)
remain in force. R-C-01/R-C-02 require organizer and submission-route evidence.
R-P-01/R-P-02 require separate owner and learning-value validation. R-T-01/R-T-02
drive version integrity and failure recovery. R-A-01/R-A-02 gate grounded
suggestions and comparison validity. R-S-01/R-S-02 drive scoped access, privacy
and untrusted content handling. R-O-01/R-O-02 constrain solo capacity,
reviewer availability and accessible evaluation.

## DD-01 and DD-14 architecture comparison

Use qualitative fit for Level 1 and the proposed Level 2 extension. The
dominant constraints are consistent versioned writes, review authority,
solo workload and fresh reproduction. Accessibility is an interaction
requirement under every architecture. A browser-side capability check cannot
replace server-side authorization.

| Criterion | A · Modular monolith | B · Separate frontend and backend | C · Independently operated distributed services |
| --- | --- | --- | --- |
| Domain and transaction ownership | Clear internal domain modules and one application write boundary. A contribution change and related state/receipt can be coordinated in one transaction after Design. Guard against hidden module coupling. | UI and API can be independent while API owns one transactional store. Requires explicit request/session contracts, compatibility and coordinated releases. | Independent ownership can help at proven scale. With distributed state, consistency of artifact/review/receipt may require compensation and event/retry semantics. Unjustified for current workload. |
| Authorization and failure | Central resource checks and traceability are directly testable from normal entry. Shared runtime increases fault coupling. Keep optional assistance out of critical synchronous writes. | API remains authority. More routes, browser/API failure exposure and potentially cross-origin session/CSRF/CORS complexity. A same-origin edge can reduce exposure but adds coordination. | Multiple trust boundaries, propagation of revocation, retries and partial outages increase leakage and false-confirmation risk. No current need for independent scaling or fault domains. |
| Solo build, maintenance and tests | Fewest runtimes and deployments. Can combine domain, persistence and browser acceptance without assuming setup succeeds. | Useful for a genuinely independent UI and backend, at cost of two runtimes or builds, synchronized contracts and more integration tests. | Operability and verification burden highest. Service boot, replay, secrets and distributed recovery consume capacity needed for core workflow and accessibility. |
| Interaction and accessibility | Server-rendered pages plus incremental enhancements suit forms, role-based steps, independent status and accessible recovery. Rich interactions may add focused scripted components. | React can support richer stateful interaction. Routing, focus, loading, stale state and error clarity need explicit parity testing. | Distribution gives no frontend accessibility benefit by itself. More partial states must be communicated safely. |
| Packaging, costs and growth | One app plus one store is simplest to reproduce and recover. A hosted equivalent needs isolated data and durable storage. Additional modules can grow inside the same runtime. | More setup, artifacts and health boundaries. UI can grow independently if needs justify operation and support. | Requires multiple units and observability, raises maintenance and potential service cost. Scaling benefit is hypothetical for Arani. |
| AI and fallback | Optional suggest-only application boundary can be disabled. Option A trims contribution/review/evidence operations without a platform rewrite. | Optional AI can remain behind API. Option A still incurs separate frontend/backend packaging unless simplified. | An optional external service can be called by a monolith if later approved. Distribution would carry unused overhead into Option A. |

Prefer **A** because deterministic forms and exact role/version transitions
are primary, and a coordinated write and release boundary reduces the number
of places that must agree. Prefer **B** only if a concrete independent UI
requirement or separately operating clients justify the larger verification
scope. **C** is deferred unless observed workload, required independent trust
domains or operating constraints justify it. The estimates remain **54–92
developer hours** for the deterministic demonstration and **23–40 hours**
for full evaluation preparation. They are estimates, exclude any claim of
total Level 2 effort, and do not establish available capacity.

## Compatible stack combinations

Capability descriptions below are design hypotheses or general technical
knowledge unless directly supported in the source record. All pinned release,
transitive dependency, security and license combinations require verification
before adoption. The recommendation uses no styling library by default.
Semantic controls, responsive CSS, visible focus, labels and role-safe error
feedback remain requirements independent of rendering approach.

| Candidate | Compatible composition and persistence | Sessions, validation and transaction fit | Test, operations, accessibility and AI trade-off |
| --- | --- | --- | --- |
| S-01 · Django modular application | Python with a maintained Django 5.2 LTS patch candidate and Django templates, semantic HTML/CSS and small progressive enhancement. Django ORM and migrations with supported PostgreSQL and approved driver candidate. Use SQLite only in the bounded local fallback. | Candidate built-in session/auth and CSRF primitives reduce assembly. Application owns per-resource authorization and reviewer applicability. Server forms and domain validation control writes. PostgreSQL transaction capabilities can support consistent receipt/version transitions subject to DD-05–DD-07. | One app runtime and store plus chosen deployment process if later hosted. Use framework test client, database integration and browser/accessibility tests after approval. Fewer frontend dependencies, but rich interactions require deliberate enhancement. Optional draft suggestion service sits outside deterministic mutation path. Upstream Django license BSD-3-Clause. No vendor or service cost assumed. |
| S-02 · Full-stack TypeScript modular application | Next.js/React, TypeScript, CSS modules or ordinary CSS, server-rendered routes alongside targeted client interactions. PostgreSQL and Prisma Client/migrations as a compatible candidate pairing, subject to rechecking actual adapter and release versions. | Server actions/handlers require a vetted session option and explicit validation and resource authorization. Avoid treating client state, middleware or UI hiding as approval. Compare transactional APIs and how to prevent stale reads when rendering or caching. | Credible alternative for strong TypeScript familiarity and richer UI. One application deployment plus store remains possible. Test browser/client hydration, errors and caching alongside policy and database tests. Optional suggestion behind server authority. Next/React MIT, Prisma core Apache-2.0. Review concrete runtime, routing, packaging and service limits. |
| S-03 · React and FastAPI | React/TypeScript with Vite and CSS, FastAPI/Python with server validation, SQLAlchemy and Alembic as candidate data access and migrations on PostgreSQL. SQLite only for limited local checks if semantics are proven. | API owns transactions and resource policy. Validate API payload with the appropriate framework schemas and domain checks. Design sessions, CSRF and origin policy. Response models aid shape checks without granting authority. | Useful when independent API consumers or substantial Python integration matter. Requires coordinated builds, API and frontend/browser tests, and release configuration. FastAPI is present in the environment. Repository readiness is still unverified. FastAPI/React/Vite/SQLAlchemy MIT upstream text inspected. Alembic and exact versions still require review. |
| S-04 · React and Node.js backend | React/TypeScript with Vite and CSS, Express/Node with server validation, PostgreSQL and Prisma Client/migrations as candidates. Same-origin serving is possible, with a separate contract/build even if operated as one process. | Consolidates language and lets an API own the store, but requires assembling session storage, input validation, guarded routes, stale/retry handling and error conventions. Request typing alone cannot secure a mutation. | Good for a separate API or established Node expertise. More integration and maintenance than templates plus bundled primitives for this slice. Candidate server testing and browser accessibility remain necessary. Express/React/Vite MIT, Prisma core Apache-2.0. Verify middleware and runtime compatibility. Serve optional aid from server boundary only. |

| Decision dimension | S-01 Django | S-02 Next.js | S-03 React/FastAPI | S-04 React/Express |
| --- | --- | --- | --- | --- |
| Trust and correct versioned transactions | Strong fit with fewer primitive choices and explicit domain policy | Viable with deliberate session, cache and transaction design | Viable with authoritative API and additional integration work | Viable but several middleware and policy choices to prove |
| Solo effort, core UX, accessibility and repeatability | Best fit for forms/history with early keyboard testing and simpler setup | Strong component potential with additional rendering/session/runtime checks | More orchestration to reproduce core UI and API together | Shared language helps but API/UI and middleware need coordinated tests |
| Operations, optional AI and Level 2 growth | Single runtime/store pattern, optional isolated draft adapter | Similar operational shape when packaged as one app with room for richer interactions | Two runtime/build ecosystems to maintain | Can serve one origin, still maintain two layers and build contracts |
| Dependency and service risk | Fewer core libraries. Verify driver and production server if hosted | Verify runtime, React peers, ORM/driver/migrations and eventual hosting compatibility | Verify React build, ASGI and Python dependency pairs | Verify validation/session library, runtime and deployment choices |

**Persistence decision.** Prefer PostgreSQL for the intended concurrency and
production-like multi-evaluator verification. Use explicit consistency
strategies, constraints and transaction checks selected in DES-002. PostgreSQL
supports concurrent writers subject to isolation and locking, but retry,
conflict handling and restore semantics need proof. Verify a fresh database,
versioned migrations, safe backups and isolated restore before a release
decision. Its external process, compatible client and credentials add setup and
operator burden. A supported PostgreSQL release must be checked separately.
Django's database compatibility floor does not establish upstream support.

SQLite is suitable to evaluate for a limited, per-evaluator local file with a
single writer at a time and no shared live file across evaluators. A database
per evaluator simplifies reset and privacy for fixtures. Preserve actual role
isolation and concurrent attempt checks even inside one fixture. Django's
SQLite notes warn on lock contention and state that row-lock syntax has no
effect. Where the selected design requires row locking or concurrent writers,
use PostgreSQL or prove a safe conditional update design against actual
competing attempts. Preserve transaction and receipt/version semantics and
run SQLite-specific crash, lock-recovery and consistent snapshot/restore
checks. Never assume live file copying is a safe backup or that SQLite tests
prove PostgreSQL behavior. Treat shared hosting on nonpersistent storage as
incompatible with durable data until a supported store and recovery path are
established. A vector database, RAG framework, queue or distributed cache is
unjustified for the deterministic slice.

**Why S-01.** Forms, independent review/history and clear error states drive
Level 1. Framework session and form primitives plus relational migrations
reduce integration work while allowing explicit authorization and verification.
Hosted PostgreSQL, optional AI and any service are separately gated. Favor
S-02 only with confirmed TypeScript advantage, an accessibility-worthy richer
interaction need, and tested session, migration, consistency and runnable
packaging. S-03/S-04 add API/build and integration burden without a required
independent client today. Revisit if source/runtime support, transaction and
isolation proofs, team/client separation, or capacity assumptions change.

## Conceptual system boundaries

```mermaid
flowchart LR
    subgraph U["Untrusted browser and submitted content"]
        UI["Accessible forms and workflow views"]
    end
    subgraph T["Trusted Arani application"]
        Entry["Application entry points and input validation"]
        Auth["Scoped identity and resource authorization"]
        Problems["Problem and academic references"]
        Projects["Projects and attributed contributions"]
        Artifacts["Versioned artifacts and delivery receipts"]
        Reviews["Independent academic and owner reviews"]
        Proj["Private evidence projection"]
        Gate["Optional suggestions and human confirmation"]
        Ops["Minimized diagnostics and recovery operations"]
    end
    subgraph P["Restricted persistence and recovery"]
        DB["Relational records and consistent snapshots"]
    end
    Outside["Optional external AI boundary, separately approved"]
    UI --> Entry --> Auth
    Auth --> Problems & Projects & Artifacts & Reviews & Proj
    Problems & Projects & Artifacts & Reviews & Proj --> DB
    Auth --> Gate
    Gate -. "Approved inputs only" .-> Outside
    Outside -. "Untrusted suggestions" .-> Gate
    Gate -. "Preview or guided form" .-> UI
    Entry -. "Minimal diagnostics" .-> Ops
    Ops --> DB
```

Treat role selection, identifiers, narrative text, references, links,
artifact metadata and AI output as untrusted. Resolve session membership,
independent authority and exact version eligibility on the server. Keep
evaluation projections and diagnostics scoped with separate authorization
for recovery actions. The deterministic path needs no external AI interaction.

## DD-14 reproduction, recovery and hosting

A proposed no-spend route uses existing permitted local resources and a
versioned, synthetic evaluator start/reset procedure after dependencies are
separately approved. Document the exact revision, supported versions, install
inputs, migration, isolated session initialization, reset and a core-path
smoke check. Plan to support offline use once approved packages are available.
Rehearse from a fresh checkout and repeat from a separate evaluator session
before describing the project as runnable. Confirm PostgreSQL availability
and backups before relying on it. An isolated SQLite fallback needs its own
proofs for competing writes, stale inputs, session separation and recovery.

A possible hosted demo needs a durable store and a tested restore path, TLS,
access controls, isolated fictional sessions and a bounded reset procedure.
A fresh signed-out repository visit and organizer acceptance of the selected
submission route remain separate checks. Hosting, service limits, costs,
entitlements, runtime compatibility and available operator support remain open.
No provider or service is selected.

## Optional AI comparison

Evaluate AI-01 first against deterministic guided intake on the same
predefined conditions. A separately gated suggestion interface should return
proposed fields tied to supplied evidence spans, declare unknowns and abstain
when critical constraints lack support. A human confirms the final brief
through the same authorized, version-aware form. AI suggestions cannot set
permissions, advance state or establish an evaluation basis. Route unsupported,
invalid, timed-out and low-confidence output to guided intake. The provisional
grounded precision and recall targets are each at least 90%. The total
10-second deadline includes waiting, retries, validation and fallback. Keep
AI-02 and AI-03 separately gated. Preserve the proposed 12 development and
24 held-out cases. Model, service, dataset and evaluation execution await
later approval. See the [evaluation contract](objectives-and-success-metrics.md).

## Runtime and technical source evidence

**Local observation.** The approved checkout exposed Python 3.12.14,
Node.js v24.22.3, npm 11.19.1, Docker CLI 29.9.2 and curl 8.14.1. Python
reported SQLite 3.53.1. The sqlite3 CLI, psql, postgres, pg_dump and podman
were absent from PATH. Existing FastAPI and Uvicorn package metadata showed
0.141.1 and 0.52.1. Django and psycopg were absent from Python's module
lookup. The repo had no tracked dependency manifests from the inspected
patterns. These observations establish neither a runnable Arani stack nor
Docker daemon, database or hosting availability.

**What the retrieved sources support.** Django upstream 5.2 branch notes
identify it as LTS and list Python 3.10–3.14, with 3.14 support added in
5.2.8. Its database reference lists PostgreSQL 14+, psycopg 3.1.8+ or
psycopg2 2.8.4+, and SQLite 3.31.0+. It describes SQLite locking limitations
and lack of SELECT FOR UPDATE support. These are compatibility floors.
Node's release page classifies Node 24 as LTS. Next.js canary installation
docs list Node 20.9+ and Express master package metadata lists Node 18+.
FastAPI master package metadata lists Python 3.11+ and upstream version
guidance calls for version pinning. The branch snapshots support candidate
evaluation without establishing selected stable releases. Upstream PostgreSQL
backup source documents pg_dump. Upstream SQLite licensing describes the
public-domain code scope. Upstream license files support the license review
above. Exact maintained patch releases, compatible package combinations,
complete dependency licenses and hosting constraints remain pre-adoption checks.

**Technical reasoning and assumptions.** The transaction, fault-isolation,
maintenance and solo-effort comparisons apply general engineering knowledge to
the participant-approved fictional policies. Current versions, service
entitlements, local resource capacity and submission rules are conditional.
Historical planning-chat competition-source claims remain attributed reports.
See [current provenance clarification](project-status.md#competition-source-provenance).

**Actual retrieval ledger.** Two bounded HTTPS curl batches made 40 attempts.
Nineteen returned HTTP 200, 20 ended with proxy CONNECT 403 (curl exit 56,
HTTP code 000) and one HTTPS request returned HTTP 404. The raw project
repository files below are separate upstream sources. One local display
pipeline hit a broken pipe after early truncation. A Python parse of the
downloaded Node page recovered the intended observation.

| Result | Requested URL |
| --- | --- |
| Proxy 403 | <https://www.djangoproject.com/download/> |
| Proxy 403 | <https://docs.djangoproject.com/en/5.2/faq/install/> |
| Proxy 403 | <https://docs.djangoproject.com/en/5.2/ref/databases/> |
| Proxy 403 | <https://docs.djangoproject.com/en/5.2/topics/auth/default/> |
| 200 | <https://raw.githubusercontent.com/django/django/stable/5.2.x/LICENSE> |
| Proxy 403 | <https://nextjs.org/docs/app/getting-started/installation> |
| Proxy 403 | <https://nextjs.org/docs/app/getting-started/deploying> |
| 200 | <https://raw.githubusercontent.com/vercel/next.js/canary/license.md> |
| Proxy 403 | <https://react.dev/versions> |
| 200 | <https://raw.githubusercontent.com/facebook/react/main/LICENSE> |
| Proxy 403 | <https://fastapi.tiangolo.com/> |
| Proxy 403 | <https://fastapi.tiangolo.com/deployment/versions/> |
| 200 | <https://raw.githubusercontent.com/fastapi/fastapi/master/LICENSE> |
| Proxy 403 | <https://expressjs.com/en/starter/installing.html> |
| Proxy 403 | <https://expressjs.com/en/support/> |
| 200 | <https://raw.githubusercontent.com/expressjs/express/master/LICENSE> |
| 200 | <https://nodejs.org/en/about/previous-releases> |
| Proxy 403 | <https://www.postgresql.org/support/versioning/> |
| Proxy 403 | <https://www.postgresql.org/about/licence/> |
| Proxy 403 | <https://www.postgresql.org/docs/current/backup-dump.html> |
| Proxy 403 | <https://sqlite.org/wal.html> |
| Proxy 403 | <https://sqlite.org/copyright.html> |
| Proxy 403 | <https://sqlite.org/backup.html> |
| Proxy 403 | <https://vite.dev/guide/> |
| Proxy 403 | <https://www.prisma.io/docs/orm/reference/system-requirements> |
| Proxy 403 | <https://docs.sqlalchemy.org/en/20/intro.html> |
| 200 | <https://raw.githubusercontent.com/django/django/stable/5.2.x/docs/faq/install.txt> |
| 200 | <https://raw.githubusercontent.com/django/django/stable/5.2.x/docs/ref/databases.txt> |
| 200 | <https://raw.githubusercontent.com/django/django/stable/5.2.x/docs/releases/5.2.txt> |
| 200 | <https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/01-getting-started/01-installation.mdx> |
| 404 | <https://raw.githubusercontent.com/expressjs/expressjs.com/gh-pages/_includes/en/starter/installing.md> |
| 200 | <https://raw.githubusercontent.com/expressjs/express/master/package.json> |
| 200 | <https://raw.githubusercontent.com/fastapi/fastapi/master/pyproject.toml> |
| 200 | <https://raw.githubusercontent.com/fastapi/fastapi/master/docs/en/docs/deployment/versions.md> |
| 200 | <https://raw.githubusercontent.com/postgres/postgres/REL_18_STABLE/COPYRIGHT> |
| 200 | <https://raw.githubusercontent.com/postgres/postgres/REL_18_STABLE/doc/src/sgml/backup.sgml> |
| 200 | <https://raw.githubusercontent.com/sqlite/sqlite/master/LICENSE.md> |
| 200 | <https://raw.githubusercontent.com/sqlalchemy/sqlalchemy/main/LICENSE> |
| 200 | <https://raw.githubusercontent.com/prisma/prisma/main/LICENSE> |
| 200 | <https://raw.githubusercontent.com/vitejs/vite/main/LICENSE> |

## DES-002 design handoff and adoption gates

| Downstream decision | Required design inputs and proposed checks |
| --- | --- |
| DD-02 domain and persistence | Map identity-bound resources, attribution, scope and version lineage to module ownership. Describe version history and transactional persistence before designing storage details. |
| DD-03 and DD-04 actor, session and authorization | Design deny-by-default resource checks, synthetic session isolation and review capability separation. Plan direct-entry, cross-session and role-conflict tests. |
| DD-05 and DD-06 artifacts and concurrency | Specify the exact evaluation basis and competing transition guarantees. Propose proofs for one authoritative winner, stale rejection and atomic receipts. |
| DD-08 and DD-09 independent review and private projection | Establish evidence lineage and independent review records. Plan tests for disallowed self-approval, changed basis and projection redaction. |
| DD-13 recovery foundations | Identify consistent backup, restore, isolated reset and failure handling. Plan fresh setup, crash and restore checks preserving receipts and privacy. |

Leave DD-07 retry semantics for DES-003 while carrying
duplicate-safe design into the concurrency discussion. Defer DD-10 and DD-11
interaction and accessibility to DES-004 and DD-12 optional AI to DES-003. The [Plan design register](plan-stage-review.md#design-decision-order-and-workstreams)
remains the source for workstream ownership. Proposed checks trace to the
accepted scenarios and all six hard invariants. See the
[validation handoff](validation-plan.md#design-architecture-verification-handoff).

Revisit DD-01 or DD-14 if later design cannot demonstrate viable local
packaging, durable and isolated sessions, stale/duplicate safety or independent
reviews within the estimated capacity. Revisit a separated API if an
independent client or distinct operating boundary becomes necessary.
Separate participant approval covers architecture and stack adoption,
dependencies, any implementation proof, and any hosted or paid service.
Confirm supported versions, exact pins, rights, permissible available
resources, capacity, and a reproducible route before proceeding.
