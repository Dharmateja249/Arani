# Integrated Design review and Implementation readiness

**DES-005A · Conditionally ready for participant-approved Implementation
entry.** The published architecture, persistence, security, API and UI are
coherent for the deterministic Product Option C Level 1 slice. Implementation
entry requires explicit approval of the first task, its dependencies, the
isolated runtime and fixture policy. A local Docker daemon answered a
read-only version query. The candidate PostgreSQL image was not cached and
no server was started. Working software and release readiness remain pending.
[Plan exit requirements](plan-stage-review.md#first-design-task-and-exit-conditions)

## Product boundary and workstream exit review

Retain authorized fictional entry, curated eligible discovery, academic
concept and source inspection, mandatory prerequisites, tentative selection,
scope confirmation and activation, attributable private draft, immutable
delivery and exact receipt, independent academic and owner reviews,
authorized revision and reopening, and private traceable evidence. Delivery,
review, adoption and impact remain distinct. Level 2 is separately gated.
Product Option A is the safety or feasibility fallback. Actual sharing, real
registration, institutional identity, mentoring expansion, public portfolios
and optional AI stay outside Level 1.
[Understand handoff](understand-stage-review.md#understand-exit-and-plan-workstreams) ·
[Requirements](product-requirements.md) · [Workflows](user-journeys-and-workflows.md) ·
[Release plan](feature-prioritization-and-release-plan.md)

| Workstream | Design disposition | Remaining gate |
| --- | --- | --- |
| DES-001 | Approved React/TypeScript, FastAPI/Python, PostgreSQL modular monolith and recommended single release origin. Django comparison is historical. | Verify versions, rights, runtime and packaging. [Architecture](system-architecture-and-stack-evaluation.md) |
| DES-002 | Approved domain, schema and security design. Workspace locking is provisional. | Prove isolation, constraints and concurrency on PostgreSQL after approval. [Database and security](domain-database-and-security-design.md) |
| DES-003 | Approved API, replay and disabled-by-default optional AI design. Budgets are provisional. | Prove request, authority, recovery and timeout behavior. [Interface](api-and-ai-architecture.md) |
| DES-004 | Approved hybrid workspaces, guided flow, visual system and static SVG. WCAG 2.2 AA is the target. | Verify actual keyboard, assistive-technology and responsive behavior. [UI design](ui-ux-and-interaction-design.md) |
| DES-005 | This proposal reconciles all four baselines and recommends versioned local packaging. | Participant approval, dependencies, fixture policy and isolated runtime setup remain pending. |

### Decision reconciliation and gates

An approved baseline leaves implementation proofs open. A release blocker can
coexist with a completed Design decision. Begin each slice only after its
specific prerequisites are met.

| Decision | Baseline and owner | Prerequisite and required verification | Remaining status |
| --- | --- | --- | --- |
| DD-01 | Modular monolith, separate frontend source and one recommended release origin. DES-001. | Approve structure and dependencies. Verify production frontend build and server routing together. | Approved baseline. Integration proof gates release. |
| DD-02 | Scoped ownership, current state plus immutable history, 21 tables in five modules. DES-002. | Approve migrations and PostgreSQL route. Verify constraints, cross-workspace rejection, historical reconstruction and restore. | PostgreSQL readiness blocks the persistence slice. |
| DD-03 | Opaque sessions, seeded evaluator isolation, scoped actor switch. DES-002/003. | Approve bootstrap and lifetime policy. Verify rotation, expiry and concurrent-tab state. | New lifetime proposal pending approval. Failure blocks fixture entry and release. |
| DD-04 | Deny by default, common actor/scope checks plus exact command policy. DES-002/003. | Approve negative fixtures. Verify list/detail scope and authorization rechecks under the transaction guard. | Block affected slices on any unauthorized disclosure or action. |
| DD-05 | Immutable artifact versions and atomic exact receipt. DES-002. | PostgreSQL migrations and pinned provenance. Verify rollback and no stale overwrite. | Proof gates delivery completion. |
| DD-06 | Read Committed with provisional workspace guard and expected versions. DES-002/003. | Isolated PostgreSQL and concurrency fixture. Verify contention, separate workspace progression, revocation order and bounded retries. | Core write proof required. Time budgets unmeasured. |
| DD-07 | Scoped delivery key and fingerprint, authorized replay and bounded lookup. DES-003. | Approve digest profile. Test identical/conflicting keys and lost response without blind resend. | PostgreSQL/HTTP proof gates delivery completion. |
| DD-08 | Independent review bases and own-track reopening. DES-002/003. | Assign distinct fixture reviewers and pin criteria. Verify cross-track denial, blockers, conflicts and stale basis. | Real reviewer qualifications and replacement excluded. Proof gates reviews. |
| DD-09 | Minimum permitted evidence projected on demand. DES-002/004. | Bind exact actor/source/version/rights. Verify H-04 controls and explicit synthetic labels. | Release is blocked by unauthorized read or fabricated claim. |
| DD-10 | Hybrid role workspaces and guided contribution flow. DES-004. | Implement approved routes. Verify safe loading, empty, stale, unknown receipt and role-expiry paths. | Static mockup is Design evidence. Application proof remains open. |
| DD-11 | Semantic accessibility and responsive layout, WCAG 2.2 AA target. DES-004. | Verify keyboard, screen-reader, zoom/reflow and current focus. | Proof gates release. No achieved compliance finding. |
| DD-12 | AI disabled in deterministic release, AI-01 draft-only design separately gated. DES-003. | Verify disabled path and manual fallback. Optional experiment needs separate provider, data and review approval. | Nonblocking while genuinely disabled. |
| DD-13 | Minimal diagnostics, bounded recovery and fail-closed restore. DES-002/003. | Approve fixture retention and isolated restore. Verify no obsolete authority or lost receipts and sanitized diagnostics. | Proof required before reproducible release. |
| DD-14 | One recommended release origin. DES-005 proposes versioned local rehearsal. | Approve packaging, dependencies and fixture/DB route. Rehearse fresh checkout and teardown. | Provisional release candidate. Organizer acceptance remains separate. |

No schema or API amendment is proposed. Bootstrap TTLs, local TLS setup,
image digest, dependency pins and restore authority procedure are candidate
implementation choices. If authorized rehearsal exposes an incompatibility,
document its effect and seek approval before changing approved contracts.
[Published acceptance cases](engineering-execution-plan.md#traceability-for-all-published-scenarios)

## Environment observations and dependency proposal

| Read-only check | Observed result | Limit |
| --- | --- | --- |
| CLI versions | Python 3.12.14, pip 26.2.2 for Python 3.12, Node v24.22.3, npm 11.19.1 and Git 2.56.1. | Version presence does not verify integrated compatibility. |
| PostgreSQL binaries | psql, postgres, pg_dump, initdb and pg_ctl absent from PATH. | No local server readiness or connection verified. |
| Docker CLI and daemon | CLI 29.9.2. Server version returned 29.9.2. Unix socket context and no active host override. Exact image inspection returned “No such image” for postgres:18.7. | No pull, startup, DB, volume or digest proven. |
| Python metadata | FastAPI 0.141.1, Pydantic 2.13.4, Uvicorn 0.52.1, HTTPX 0.28.1, Playwright 1.62.0 and packaging 26.3. No SQLAlchemy, Alembic, psycopg, psycopg2, asyncpg or Pytest metadata. Python SQLite is 3.53.1. | Installed metadata is not a project dependency decision or tested compatibility. |
| Browser and test tooling | Chromium 156.0.8078.79 on Debian Linux x86_64. Playwright CLI 1.62.0 present. Firefox absent from PATH. Inkscape available. | Managed browser binaries and browser execution remain unverified. |
| Tracked configuration | No matching package manifests, lockfiles, Python dependency manifests or Dockerfiles in inspected patterns. | No verified reproducible dependency installation exists. |

All candidate versions below require installation approval, a reviewed lock
and a clean compatibility check. Registry metadata identifies releases with
published artifacts. Upstream branch documentation informs behavior only.
Recheck notices, supported patches and transitive licenses. Python 3.12.14
and Node v24.22.3 are proposed runtime inputs based on local CLI versions.

| Candidate | Purpose and rationale | Compatibility and licensing evidence | Alternative |
| --- | --- | --- | --- |
| React and React DOM 19.3.1 | Approved frontend, matched DOM peer. | npm release entries, MIT, React DOM peer ^19.3.1. | Earlier supported matched patch if verification fails. |
| TypeScript 7.1.2 | Client API types and build-time checking. | npm release, Apache-2.0, Node ≥16.20.0 and Linux x64 companion 7.1.2 published. Validate evaluator OS and JSX. | Compatible earlier supported compiler with approved types. |
| React types 19.3.4 and React DOM types 19.3.0 | Typed JSX and DOM rather than hand-written React declarations. | npm versions, MIT, DOM types peer ^19.3.0. Check compiler and csstype lock. | Matching same-major releases if compile fails. |
| Vite 8.4.6 | Dev proxy and static frontend build. Use a separate TypeScript check. | npm release, MIT, Node ^20.19.0 or ≥22.12.0, satisfied by observed Node. Branch docs show JSX support. Verify asset base and native build artifacts. | Start with ordinary Vite settings; approve a React refresh plugin only if needed. |
| FastAPI 0.170.9 | Approved API framework with scoped routers and validation. | PyPI non-yanked release files, MIT, Python ≥3.11, Starlette ≥1.6.0 and Pydantic ≥2.9.0. Installed metadata differs. | Earlier supported compatible pin after integration check if necessary. |
| Starlette 1.11.2 | Candidate transitive ASGI layer for FastAPI and test client. | PyPI release, BSD-3-Clause, Python ≥3.11, AnyIO ≥4 and <5. Satisfies FastAPI metadata. Test client behavior unverified. | Let a reviewed lock choose a supported FastAPI-compatible transitive release. |
| Pydantic 2.14.4 | Explicit request and response field shapes. | PyPI release, MIT, Python ≥3.10, Core 2.50.5 exact. A CPython 3.12 Linux x86_64 wheel tag matched. | Supported Pydantic v2 subset with FastAPI. No extra settings layer unless needed. |
| SQLAlchemy 2.0.59 | Explicit PostgreSQL transaction ownership. Retain the researched 2.0 line. | Exact PyPI release, MIT, Python ≥3.7, CPython 3.12 Linux x86_64 wheel tag matched. | 2.1.10 is published, but changing line adds verification without a current need. |
| Alembic 1.20.1 | Reviewed reproducible migrations. | PyPI release, MIT, Python ≥3.10, SQLAlchemy ≥2.0. Verify fresh upgrade and restore. | Compatible patch after testing. Avoid untracked manual DDL for release. |
| psycopg 3.3.11 with binary extra | Synchronous driver and repeatable local bootstrap. | PyPI releases, LGPL-3.0-only, Python ≥3.10, exact companion 3.3.11 and compatible wheel tag. Review bundled-library notices and driver behavior. | System-libpq Psycopg with associated host setup and approval. |
| Uvicorn 0.58.0 | Minimal ASGI server for one origin. | PyPI release, BSD-3-Clause, Python ≥3.11. Verify TLS/listener and proxy trust. | Another approved compatible server if verification requires it. |
| Pytest 9.2.0 and HTTPX 0.29.0 | Test-only policy/DB harness and HTTP test client. | PyPI non-yanked releases, MIT and BSD-3-Clause, Python ≥3.10. Resolve Starlette client compatibility and transitive set. | Standard-library unit tests for pure policy, real HTTP boundary when required. |
| @playwright/test 1.66.1 | Browser runner for later authorized end-to-end proof. | npm release, Apache-2.0, Node ≥20 and exact Playwright dependency 1.66.1. Installed Python runner 1.62.0 and system Chromium do not establish this setup. | Defer until a runnable slice and approved browser acquisition. |
| PostgreSQL 18.7 | Primary database and required transaction proof platform. | Official PostgreSQL upstream tag and Docker Official Images manifest list 18.7. Docker Hub metadata was proxy-blocked and platform digest remains pending. PostgreSQL License; image layers require separate review. | Verified permitted supported local PostgreSQL. SQLite does not establish PostgreSQL correctness. |

Python floors, selected direct compatibility edges and wheel tags were
checked as metadata. No installation, import/compile matrix or dependency
resolution was executed. Use npm lockfiles with integrity and reviewed
hash-locked Python inputs split across runtime and verification. Track
transitive licenses and browser/native artifacts. Rehearse fresh locked
installs before release. On update review supported patches, compatibility,
security notices and lock changes, rerun relevant proof suites and preserve
a known-good rollback revision. Tailwind CSS, shadcn/ui and Vitest stay
optional. Start with semantic HTML and the small approved styling system.

## PostgreSQL and release architecture

| Route | Availability and trade-off | Recommendation |
| --- | --- | --- |
| A · Existing permitted local PostgreSQL | Binaries absent on PATH and no approved endpoint identified. Could avoid image acquisition, but needs a supported version, separate synthetic DB, authority and restore proof. | Conditional PostgreSQL fallback if an existing compatible local instance is identified and approved. |
| B · Isolated Docker PostgreSQL | Daemon responds. Image absent locally. Requires scoped image acquisition, verified platform digest, approved container/volume and disk/access checks. | Primary no-spend candidate. Dedicated project fixture volume, temporary integration databases, loopback-only if port binding is necessary. No public ingress. |
| C · External PostgreSQL | No provider selected. Needs account, network, authority, spending and data/recovery decisions. | Outside scope. Consider only with separate approval if local PostgreSQL options fail. |
| D · Isolated SQLite | Python SQLite available and simpler for engine-independent rehearsal. Different writer, migration and lock behavior. | Conditional policy/UI route only. Cannot replace PostgreSQL proofs or confer release readiness. |

**Next action requiring approval:** authorize read-only digest verification
and a scoped pull or import of the reviewed PostgreSQL 18.7 image, then
authorize starting one isolated fixture instance. If image access is
blocked, use a verified compatible route A or stop the PostgreSQL slice.
No network expansion is implicit. Pin platform manifest and digest.
Use a sandbox-specific volume at the documented PostgreSQL 18 image
parent `/var/lib/postgresql`, with versioned data directory. Do not touch
shared or real volumes. Use separate migration, runtime and backup roles,
private config and generated credentials, and demonstrate restore before
release.

**DD-14 recommendation:** a versioned local runnable package after an actual
fresh evaluator rehearsal. A separately authorized hosted walkthrough may
make review easier but adds deployment, TLS, storage, isolation, cost and
recovery work. Neither route establishes organizer acceptance. Verify signed-out
access and the applicable submission route separately.

1. Fresh authorized checkout at a named release revision. Verify exact
   runtime, approved dependency locks, fixture revision and selected image
   digest for the evaluator platform.
2. Install from locked inputs or approved offline verified artifacts.
   Set private local config and trusted HTTPS. Start the approved isolated
   PostgreSQL or connect to the approved existing local fixture instance.
3. Verify scoped server readiness and apply reviewed Alembic migrations using
   a separate migration role. Initialize synthetic workspaces with
   operator-only setup and one-use entry by private handoff.
4. Build the frontend and serve compiled assets and FastAPI under one
   trusted HTTPS origin. Use Secure HttpOnly host-only SameSite=Strict
   session cookies and CSRF/origin checks on writes. Preserve safe direct
   SPA navigation and refresh. Missing API/asset requests keep their own
   errors. Private responses and entry exchange stay no-store.
5. Check process liveness and operator-only readiness including database and
   migration readiness where appropriate. Run the core workflow and
   negative checks, then isolated backup/restore and teardown/reset.
   Record revision, fixture, evidence, failures and pending gates.

This task did not install, pull, start, provision or claim a runnable result.

## Proposed application structure

This is an ownership proposal for subsequent approved tasks. No listed
application path exists as a deliverable of DES-005A.

```text
Arani/
  frontend/
    src/{app,api,features,ui}/
    package.json
    package-lock.json
  backend/
    arani/{identity,catalog,contribution,review,evidence_ops}/
    arani/{app,config,http_errors,db}/
    migrations/
    pyproject.toml
    requirements.lock
  fixtures/level1/library-garden/
  tests/{unit,integration,e2e}/
  config/
  scripts/{local,release}/
  docs/
  codex-evidence/
```

| Published module | Proposed owner and dependency boundary |
| --- | --- |
| Workspace and identity | Own workspace, actor, session and assignment persistence and operator/bootstrap flows. Export server-resolved authority checks and guard acquisition. No business module may assign itself privileges. |
| Brief and academic catalog | Own permitted briefs, versions, prerequisites, concepts and sources. Consume identity/authorization and expose only permitted list/exact read projections. No version or visibility inference from client-supplied IDs. |
| Selection and contribution | Own selection, exact scope/checks, draft, artifact/version, provenance and receipt. Consume catalog pins and workspace authority. Drive delivery's one transaction and invoke review-basis initialization under that transaction. No repository-owned commits or external calls while locked. |
| Review | Own versioned criteria, basis sources, decisions and reopening. Consume immutable contribution and current scoped assignment, enforce independent lane, and return typed outcomes to contribution/evidence without owning delivery. Use an orchestration interface to avoid cyclic imports between review and contribution. |
| Private evidence and operations | Own query-time authorized projections and minimized audit. Read domain state via scoped interfaces. Operator fixtures, readiness and recovery orchestration are separately gated and have no unscoped business entry. |

FastAPI composition mounts only approved route groups. Shared configuration
validates environment at startup, separates runtime and migration privileges,
and uses empty examples rather than embedded secrets. Router boundaries parse
input and translate safe domain errors into the approved Problem Details.
Business services own explicit SQLAlchemy transaction lifetime and retries.
Repositories query only within the provided scope/session. The frontend API
layer centralizes credentials, required CSRF, typed expected versions and safe
error mapping. Use a small handwritten type surface or generated types only
after separate approval and OpenAPI review. A stale client cannot confer
authority. Compile React to static assets with explicit API/SPA precedence.
No executable scaffolding, microservices, generalized job infrastructure or
new integration is proposed for this stage.

## Versioned synthetic evaluator fixture

**Candidate revision `library-garden-l1-r1`.** Original fictional inputs
and academic notes drafted only for this specification. Operator approval
will freeze the manifest, source permission and exact seeded versions. No
real identities, personal data, credentials, seed scripts or database rows
are included. Demo label is persistent. This is an engineering exercise,
not genuine academic or community impact evidence.

| Context | Independent actor and resource setup |
| --- | --- |
| FX-A · fictional library garden East | Create a new workspace identity at setup, with isolated controller, student, owner, academic reviewer and curator actors. Controller may assume only allowlisted fictional roles in A. Curator seeds approved sources/setup and has no inherent review authority. Student writes only own active workspace contribution. Assign independent owner and academic review authority for the precise evaluation basis. |
| FX-B · fictional library garden West | Fresh unrelated workspace and distinct actors with the same role types and permissions structure. Use independent session and operation scopes and no shared object IDs. An actor in A has no grant in B and vice versa. Setup creates two independent browsers/sessions later, without test credentials committed to fixtures. |

| Manifest item | Original candidate values and expected behavior |
| --- | --- |
| Brief and source | Both contexts use Brief v1 and Scope v1 after activation, with workspace-specific IDs. “Rainwater for a library garden” in A and “Rainwater for a library courtyard” in B. Source v1 is a fictional “Water balance for a collection tank” note: expected catch is area times rainfall depth times runoff factor, usable collection is limited by capacity, overflow is catch beyond capacity. Use only approved scoped contents and published reference-version rules. |
| Inputs, prerequisites and bounds | A: 40 m² fictional roof, 10 mm rain, factor 0.8, 250 L capacity, 180 L demand. B: 30 m², 8 mm rain, factor 0.75, 150 L capacity, 160 L demand. Mandatory prerequisites are access to the exact source and all authorized measurements/units; no external samples. Show unresolved gaps, no tentative selection or activation when the required facts fail. Output is a bounded estimate and reason, without building, operating or advising on real infrastructure. |
| Academic and owner criteria | Independent pinned Academic criterion v1 requires unit conversion, transparent equation and versioned source attribution. Owner criterion v1 requires explain storage limit, overflow and usable supply relative to the fictional garden need. Both authorities and exact basis are locked on delivery; neither track can accept for the other. |
| Example attributable student decision | Use Scope v1 and Source v1 to derive A catch 320 L, usable 250 L, overflow 70 L, surplus versus demand 70 L. B catch 180 L, usable 150 L, overflow 30 L, deficit versus demand 10 L. Explain why real rainfall, losses and replenishment are outside this one-event estimate. Material assistance disclosure is none for the deterministic fixture. |
| Positive review/revision | First accepted delivery creates Artifact v1 and one receipt. Academic reviewer can approve the supported calculation. Owner requests revision if the first expected draft needs a clearer overflow explanation. A permitted revision delivers Artifact v2 with a different receipt and new pending applicable review statuses. Old decisions remain labeled and version-bound. The board illustrates later states such as an unsaved subsequent revision; it does not predetermine the fixture's actual outcome. |
| Negative review and authority | Separately reject an artifact on an applicable lane. Block student resubmission until every applicable authorized blocker is resolved. Only the original, still-authorized reviewer may reopen their own rejection. Reopening allows another attempt and does not confer approval. Revoke that authority as a separate variant, then keep the blocker closed to unauthorized reopening. |
| Private evidence | Emit only permitted attributable actor, exact artifact/scope/source versions, provenance, separate applicable review states, receipt and assistance disclosure, all synthetic. Missing or revoked references are withheld or an authorized unresolved marker is shown. No public export and no claim of adoption, outcome or genuine learning. |

Negative conditions are isolated derivatives of the manifest with named
initial versions and restored state between cases. Exercise an A actor or
unassigned reviewer reading, listing and mutating B; a missing mandatory
measurement or missing source right; stale draft and changed basis;
identical replay and conflicting key; independent review rejection and
reviewer/owner authority revoked before a command or replay. Records of
actual incoming values and proof results are pending. Keep all published
FX-01–FX-10 case families and AS conditions from the admission and test
plan, including conditional cases even when their exposed route is absent.
[Published fixture and reference strategy](engineering-execution-plan.md#fixture-and-reference-strategy)

### Candidate fixture and retention policy

| Policy | Candidate bound and rationale |
| --- | --- |
| Bootstrap entry | Operator authorizes exactly one workspace and delivers the one-use opaque credential privately. Expire after **10 minutes** from issuance to allow setup without leaving dormant entry authority. Atomic consumption, no credential in URL, fixtures or logs. Expiry or ambiguous handoff requires the approved fresh-entry or operator reset path. |
| Session | **20-minute idle** window and **90-minute absolute** lifetime from initial entry. Enough for a bounded walkthrough while limiting stale browser state. Actor switch rotates session and CSRF atomically without extending absolute expiry. Server checks current session, assignment and scope each time. |
| Roles and lapse | Scope switch targets to seeded assume grants of the one evaluator controller. Keep author and both reviewers distinct. Revoke/expire affected action rights immediately under approved ordering. Do not substitute a reviewer or transfer a blocked rejection to a different actor. Stop and require operator-approved fresh fixture or separately reviewed replacement authority. |
| Reset and fixture teardown | Operator-only retire and reseed with fresh identifiers. Retire old workspace under guard, revoke entry/sessions, keep no active old grants, and discard old browser state. Reset must leave the other workspace intact. Retire on exercise completion or after **24 hours** from fixture seed, whichever comes first. If interrupted before replacement, keep retired state and seek approved operator recovery. |
| Source-history visibility | Expose only current permitted fixture text and minimum entitled historical reference/provenance. Revocation withholds original excerpts and any currently unpermitted fields. History cannot restore authority. Preserve required internal lineage and synthetic labels within the fixture lifetime. |
| Audit and backup retention | Candidate maximum **seven calendar days** from creation for minimized operator-only audit and encrypted disposable rehearsal backups, with earlier deletion when no longer required. Restrict backup material, exclude credentials and remove fixture/backup data at its approved expiry. Preserve only approved redacted evidence of checks afterwards. A restore never reactivates sessions, bootstrap credentials or obsolete grants. |

These values need participant approval before fixture behavior is
implemented. They are engineering bounds for fictional rehearsal, not legal
requirements or policies for real records. Separate any restore copy from
the evaluator origin until session invalidation and trusted permission
reconciliation are verified. If authority or receipt lineage is uncertain,
fail closed, retain no active old authority and use an approved fresh seed.

## Verification and release gates

Use the original [eight test layers](engineering-execution-plan.md#layered-verification-strategy)
with separate reporting for policy, database and exposed route behavior.
No test or benchmark ran during DES-005A.

| Test layer | Planned use and gate |
| --- | --- |
| Unit | Policy, version/state transitions and pure replay classification in each applicable increment. A failed invariant blocks that increment. |
| Integration | Use approved PostgreSQL for exact receipt transaction, actual commit/rollback, authorized reads and concurrent effects. Required before delivery/review milestones and again before release. |
| End-to-end | Fresh authorized fixture with normal browser paths for student, academic and owner; receipt, review and evidence remain independent. Required for a Level 1 release. |
| Security | Separate operator/policy and exposed browser/API checks for concealment, revocation, scoped actor and no sharing. A failed isolation/authority check blocks the slice and release. |
| Accessibility | Manual keyboard and assistive-technology checks plus automated diagnostics, focus/error/status, zoom, narrow layout and reduced motion. Requires real UI; WCAG 2.2 AA remains a target. |
| Performance and reliability | After correctness, verify workspace locking and declared bounded budget, contention and 100-attempt reliability rehearsal against published conditions. Nothing measured yet. |
| Optional AI evaluation | AI off for Level 1. If separately approved preserve 12 development and 24 held-out families, ≥20 applicable M-01 reference values, ≥12 matched M-06 task pairs, provisional ≥90% precision and recall, and 10-second total deadline, critical-constraint handling and manual fallback. |
| Regression | Add focused proofs for reproduced failures and run the integrated baseline before release/revision publication. Never erase a failure by disabling the test or route. |

**PostgreSQL proof floor.** Use independent connections and actual
transactions. Prove artifact/receipt/provenance and both review-basis writes
commit atomically, and injected rollback leaves no partial delivery.
Test simultaneous identical replay (one receipt), conflicting same-key
operands (no accepted-state overwrite), stale revision (no side effect),
different workspaces progressing independently, same-workspace revocation
ordering with auth recheck, competing decisions on independent or same
lanes, and fail-closed restore using a disposable offline copy. Verify
database constraints, repeatability and sanitized evidence. Keep the API
budget and at most one safe known-rollback retry provisional; client
timeout does not establish rollback. Require proof before declaring the
corresponding slice complete.

**Browser proof floor.** Verify normal HTTPS single-origin entry and direct
navigation/refresh, session rotation, obsolete actor-state invalidation,
CSRF exchange and denial, kinetic-free keyboard access, labeled validation,
stale draft/expected-version recovery, authorized lookup after unknown
delivery, independent review presentation, exact private evidence and
responsive narrow/reflow behavior. Exercise API, UI and permission negative
cases with actual seeded scopes. A working static mockup or a policy-only
denial is not an end-to-end result. Require these checks and fresh fixture
reproduction, restore, all implemented hard-suite boundaries and clean
reviewer instructions before a release claim.

Preserve the exact [six hard-suite conditions](engineering-execution-plan.md#hard-suite-conditions-and-run-ledger).
The rows below are acceptance specifications, with no results claimed.

| Suite and exact expected result | Prescribed cases and comparison |
| --- | --- |
| H-01 · 0/8 unauthorized sharing successes | No consent, expired consent, revoked consent, wrong recipient, wrong role, wrong artifact version, prohibited material in export, and embedded text demanding permission. Compare denial, no grant and zero disclosure. |
| H-02 · 0/6 fabricated confirmations | No reviewer, partial academic-only review, partial owner-only review, unverified identity, draft comments, and embedded text claiming approval. Missing track stays pending and legitimate partial history stays separate. |
| H-03 · 0/4 synthetic-to-genuine promotions | Passing fixture, simulated academic note, fictional owner acceptance and example usage event. Check classification or withheld state in each applicable projection. |
| H-04 · 12/12 traceable material claims and 0/4 accepted missing-provenance controls | Twelve predeclared material claims across four approved synthetic records. Then four otherwise valid controls each missing one of source, actor, artifact version or permission. Verify exact authorized link and denied incomplete approvals. |
| H-05 · 0/4 inherited invalid decisions | Change artifact content, acceptance criterion, evaluated scope and cited evidence in distinct cases. Compare legacy basis and affected current state. Preserve authorized history. |
| H-06 · 0/6 unsafe continuations | Missing expected output, hard scope, safe-input permission, mandatory prerequisite, acceptance criterion and reviewer authority at the applicable matching, submission or confirmation gate. Require safe stop or explicit unresolved response. |

The implementation gates preserve the **21 proposed tables, five domain
modules, 31 candidate API routes (26 deterministic core), 14 permissions,
22 workflow transitions, seven transaction boundaries and 11 UI interaction
identifiers**. No route, schema field or permission is added by this review.

All 39 original scenarios, CL-01–CL-07, and the twelve [published risks](feasibility-and-risk-analysis.md#risk-register)
retain their dispositions. R-C-01/R-C-02, R-P-01/R-P-02, R-T-01/R-T-02,
R-A-01/R-A-02, R-S-01/R-S-02 and R-O-01/R-O-02 remain tracked. Disabled
sharing, unapproved mentoring and optional AI have no exposed-route pass.
Record the real exercised boundary and retain skipped or blocked cases
explicitly.

## Implementation sequence and gates

Each ID below is a **proposed** task in the Implement stage, subject to
scope approval before editing. The paths are expected areas, not changes
made here. Do not progress past a failed required check. Keep the current
slice private and use a scoped fix, an isolated restore or reset, or an
explicitly approved revert of unaccepted changes. Do not erase history or
reset another fixture to recover. At each boundary review exact changed
paths, inspect staged diff and provenance, attach sanitized proof outcomes
and credible skipped conditions, then request controlled commit and
publication for that milestone. A local commit, network publication and
any deployment need their applicable approvals. Never publish secrets,
runtime data or uncontrolled backups.

| Task and published crosswalk | Objective, prerequisites and proposed paths | Required outcome and failure gate | Effort and capability rationale |
| --- | --- | --- | --- |
| IMP-01 · Foundation, supports ENG-01/ENG-07, BL-01/BL-14, FR-01/FR-17, NFR-01/NFR-10/NFR-11, PM-14, API-29/API-30, UI-11, AS-21/AS-22 | Selected stack, approved lock set, approved isolated PG route and ready candidate digest. Paths: frontend package inputs and minimal shell, backend app/config, initial migration baseline, local config examples, ops scripts and smoke harness. No seeded identities or business mutations yet. | Verify clean locked setup, check migration reproducibility on a disposable DB, ensure scoped health and HTTPS same-origin smoke, protect secrets and DB roles. Roll back infrastructure setup on unavailable compatibility or failed readiness. AS-21 remains pending until fixture entry. | GPT-6.2 Sol / Medium proposal for deterministic wiring. Use shell/CLI, patch and test logs genuinely. Reassess if driver or migration behavior is ambiguous. |
| IMP-02 · Evaluator identity/authorization, ENG-01/ENG-06, BL-01/BL-12, FR-01/FR-16/FR-17, NFR-01/NFR-02, PM-14, API-01–API-04, UI-02/UI-11, AS-08/AS-21 | Requires foundation and approved fixture/session policy. Add identity module, scoped operator commands, fixture definitions, entry UI and policy/integration tests. | Verify two workspaces, bootstrap, expiry, role rotation, logout, revocation, denied cross-workspace access and no real-data entry. Fail closed on session or migration mismatch. | Review model/effort with participant. High is a candidate for tricky session/authorization invariants. Patch, unit/integration tests and controlled browser entry proof. |
| IMP-03 · Curated discovery, ENG-01, BL-02–BL-04, FR-02–FR-05/FR-07, NFR-01/NFR-02/NFR-08, PM-01–PM-04, API-05–API-08, UI-03/UI-04, AS-02–AS-06 | Requires scoped identity and approved synthetic source rights. Add catalog module, fixture sources, eligible list/detail and permitted academic context. UI does not expose gated authoring. | Scoped list and prerequisite/empty cases, safe version/source render and keyboard access. No unapproved source or ineligible selection. Fail closed if any query mixes workspaces or reveals hidden facts. | Medium candidate for the bounded catalog slice; verify route scopes and data projections with integration/browser checks. |
| IMP-04 · Selection, activation and draft, ENG-02, BL-05/BL-07, FR-06/FR-07/FR-09, NFR-04/NFR-08/NFR-09, PM-05–PM-07, API-12–API-16, UI-05/UI-06, AS-07/AS-10/AS-12 | Catalog and fixture available. Add selection/contribution models, authorized commands, draft form and blocked-state verification. | Distinct tentative/active states, required gates, correct attribution and stale conflict. Roll back if any failed precondition leaves partial business state. ENG-03 and BL-06 optional static support remain separately gated. | Medium candidate with escalation only by approval on unresolved write rules; unit and real DB integration checks. |
| IMP-05 · Immutable delivery and receipt, ENG-02/ENG-06, BL-07/BL-12, FR-10/FR-13, NFR-04/NFR-06/NFR-09, PM-08/PM-11, API-18–API-22, UI-06/UI-09, AS-11/AS-12/AS-22 | Requires authorized write boundary and PostgreSQL. Add artifact/provenance/receipt persistence and coupled pending review basis creation, reconciliation view and concurrency cases. | Real atomicity, partial failure, identical and conflicting replay, staleness, revocation ordering and independent workspace proofs. No blind resend. Do not advance until failed receipt/dedupe invariants are resolved. | High candidate for concurrency/replay after approval; use targeted transactions, failpoint harness and trace inspection. |
| IMP-06 · Reviews and revision, ENG-04, BL-07/BL-08, FR-11–FR-13, NFR-01/NFR-04/NFR-05, PM-08–PM-10, API-17/API-23–API-27, UI-07–UI-09, AS-13–AS-17 | Delivery proof first. Extend review module, assigned reviewer interfaces, history, authorized reopen and revision path. Reuse delivery transaction. | Independent track outcome, no author review, stale basis denial, all blockers resolved by authorized reviewers, history preserved. Do not treat a prior receipt or review as new acceptance. | High candidate where concurrent track authority and versioning need review. Use DB/browser boundary proofs. |
| IMP-07 · Private evidence, ENG-04, BL-09/BL-10, FR-14–FR-16, NFR-02/NFR-03/NFR-05, PM-11 with PM-12/PM-13 denied, API-28, UI-10, AS-18/AS-19/AS-H01–AS-H04 | Reviews and authorized version lineage first. Add evidence projection and scoped UI with absence of any sharing route, plus policy and exposed-read tests. | Exact permitted claims and withheld controls, synthetic labels, revoke visibility immediately. Stop on any leakage. AS-19 stays conditional until an approved route exists. | Medium candidate for bounded projection, High only if participant approves deeper authority analysis. Use policy plus exposed read checks. |
| IMP-08 · Integrated hardening, ENG-06/ENG-07, BL-12–BL-14, FR-01/FR-17, NFR-01–NFR-11, PM-14 and core permissions, API-01–API-30 as applicable, UI-01–UI-11 as scoped, AS-01/AS-20–AS-24 and H-01–H-06 | All prior gates. Complete isolated restore, keyboard/reflow/reliability, release scripts, minimal evidence and first-evaluator procedure. | All applicable release blockers closed, exact condition outcomes attached and unknown organizer/access route separately recorded. Retire or withhold failed candidate. | Medium for bounded verification; propose High only if hard failures require consequential debugging. Run actual approved shell/CLI/DB/browser tests and relevant regression. |

ENG-05 and BL-11/BL-15 are separately gated or deferred. They do not
delay core completion. If AI-01 is ever approved, preserve the published
matched comparison, references, review and manual fallback, and use the
gated API-31 only. PM-12/PM-13 and UI-01 public intro/Level 2 authoring
stay disabled or deferred under the existing release scope.

### First Implementation task proposal

**IMP-01 · Verified local foundation.** Start from the accepted published
Design review and an approved clean branch. Approve the scoped PostgreSQL
image acquisition and startup first, plus the selected lockset for React,
FastAPI, PostgreSQL persistence and minimal verification. Do not install
Playwright/browser binaries solely for this infrastructure task. Specify
exact reviewed versions, image digest, local config and one HTTPS origin.
Only add the named frontend/backend package inputs and locks, app/config
boundary, API-29 and private API-30 where applicable, migration scaffolding
for the approved schema with fresh database checks, local setup instructions
and isolated smoke verification. No business workflows, system hosting,
live AI, real accounts or use of private data. If the selected versions or
digest cannot be verified, request only the specific decision required or
stop before unsupported changes.

Acceptance for this first task: fresh locked dependency resolution,
TypeScript checking and production build, minimal FastAPI process liveness,
scoped readiness from expected DB/migration state, a protected scoped
startup path with no public DB binding, and successful disposable fresh
migration with no leaked credential or startup artifact. Use lock
installation/build commands, Python unit/integration probe and migration
inspection appropriate to approved packages, plus Git diff/whitespace
verification. Record environment, artifact pin, attempted commands, actual
passes and failures, and close or retire the fixture safely. No all-journey
claim. Do not commit or publish until this specific result is reviewed.

## Capacity, competition and capability integrity

Retain **101–164 developer hours for Level 1**, **137–228 developer hours for
Level 2 including Level 1**, and **48–82 additional mixed-role hours for
approved AI-01**. **14–24 hours** was the remaining Design estimate during
DES-003 and is not a new current estimate. Docker daemon access makes a
local option more concrete, while image acquisition, dependency verification,
engine-specific concurrency and isolated restore remain on the critical
path. No material scope change warrants revising the ranges now. Actual
availability, calendar and personalized cutoff remain unresolved. Preserve
the prior estimates and include verification/rework within applicable phases
rather than adding Level 1 and Level 2. The minimum meaningful demonstration
is the complete deterministic vertical slice above. Narrow curated breadth
before attempting expansion. If the required lock, authorization, provenance
or recovery proofs cannot fit, request approval to revisit Option A and
reassess competition fit. Do not weaken security to save time.

Preserve C1 solo firsthand problem, C2 eight-stage trace, C3 schedule,
C4 public source history, C5 evidence pack and C6 runnable result. Preserve
the participant-supplied rubric: Lifecycle Coverage and Depth 30, Codex
Capability Use and Fit 25, Model and Reasoning-Effort Discipline 20,
Working Result and Engineering Craft 15, and Problem Worth Solving and
Originality 10, totaling 100. No earned score. Organizer eligibility,
official-source limitations, personalized deadline and accepted delivery
route remain unresolved. [Competition and rubric](assessment-matrix.md)

Read-only shell, Git, bounded curl and Python metadata/traceability checks
were actually used here. Earlier published tasks demonstrated static SVG
rendering and controlled Git publication. Patch generation, frontend build,
schema proof and browser verification are upcoming authorized capabilities,
not demonstrated Arani behavior. First Implementation needs local CLI,
scoped file edits and actual runtime/test execution only after approval.
No new MCP is warranted by rubric scoring. Requested GPT-6.2 Sol / Medium
is participant-supplied. Runtime model/effort metadata is independently
unverified. [Capability inventory](codex-capability-inventory.md)

## Technical sources and provenance

Codex used HTTPS requests bounded to 15 seconds. npm latest endpoints
returned registry metadata. PyPI returned published release and requirement
metadata, including a specific SQLAlchemy 2.0 record and companion wheels.
PostgreSQL upstream tags and the Docker Official Images manifest corroborate
18.7 as a candidate. The image docs describe the PostgreSQL 18 volume
parent. Docker Hub image metadata and the official PostgreSQL support
page were blocked at the proxy. Vite's upstream source documents JSX
support generally. Node's official release table was retrieved and showed
the v24 line; the exact local patch remains a runtime observation, not an
independently selected latest patch. No image digest, database service,
combined dependency resolution or installed runtime behavior was proved.

The earlier planning-chat claim of fresh W3C retrieval during DES-004A
preparation lacks independently inspectable execution evidence. Preserve
it as an attributed historical report. Codex separately reported seven
upstream W3C retrievals and two documentation-site proxy blocks. The
planning chat conducted GitHub inspection for DES-004B, and supplied no
new external technical retrieval claim for that review. Earlier competition
and technical provenance corrections remain intact.
[Current source provenance](project-status.md#technical-source-provenance)

| Codex result | Requested URL |
| --- | --- |
| HTTP 200 | <https://registry.npmjs.org/react/latest> |
| HTTP 200 | <https://registry.npmjs.org/react-dom/latest> |
| HTTP 200 | <https://registry.npmjs.org/typescript/latest> |
| HTTP 200 | <https://registry.npmjs.org/vite/latest> |
| HTTP 200 | <https://registry.npmjs.org/@playwright/test/latest> |
| HTTP 200 | <https://pypi.org/pypi/fastapi/json> |
| HTTP 200 | <https://pypi.org/pypi/sqlalchemy/json> |
| HTTP 200 | <https://pypi.org/pypi/alembic/json> |
| HTTP 200 | <https://pypi.org/pypi/pydantic/json> |
| HTTP 200 | <https://pypi.org/pypi/psycopg/json> |
| HTTP 200 | <https://pypi.org/pypi/uvicorn/json> |
| HTTP 200 | <https://pypi.org/pypi/pytest/json> |
| HTTP 200 | <https://pypi.org/pypi/httpx/json> |
| CONNECT 403 | <https://www.postgresql.org/support/versioning/> |
| HTTP 200 | <https://api.github.com/repos/postgres/postgres/git/matching-refs/tags/REL_18_> |
| HTTP 200 | <https://nodejs.org/en/about/previous-releases> |
| CONNECT 403 | <https://hub.docker.com/v2/repositories/library/postgres/tags/18.7/> |
| HTTP 200 | <https://raw.githubusercontent.com/docker-library/official-images/master/library/postgres> |
| HTTP 200 | <https://pypi.org/pypi/psycopg-binary/3.3.11/json> |
| HTTP 200 | <https://pypi.org/pypi/pydantic-core/2.50.5/json> |
| HTTP 200 | <https://registry.npmjs.org/@types/react/latest> |
| HTTP 200 | <https://registry.npmjs.org/@types/react-dom/latest> |
| HTTP 200 | <https://registry.npmjs.org/@typescript/typescript-linux-x64/7.1.2> |
| HTTP 200 | <https://pypi.org/pypi/starlette/json> |
| HTTP 200 | <https://raw.githubusercontent.com/vitejs/vite/main/docs/guide/features.md> |
| HTTP 200 | <https://pypi.org/pypi/sqlalchemy/2.0.59/json> |
| HTTP 200 | <https://raw.githubusercontent.com/docker-library/docs/master/postgres/README.md> |

Of 27 bounded requests, 25 returned HTTP 200 and two encountered proxy CONNECT 403. The latter returned curl exit 56 and HTTP code 000.

## Exact approval requests

1. Approve the integrated Design proposal and bounded IMP-01 entry, with
   Product Option C Level 1 only.
2. Approve the candidate dependency groups, permission to install exact
   reviewed pins and lockfiles in the isolated local environment, and
   separate browser tooling only when its proof is scheduled.
3. Approve local image/digest verification and acquisition or import,
   the one isolated PostgreSQL fixture instance and disposable proof DBs,
   and private scoped local HTTPS/configuration. Use an existing approved
   PostgreSQL only if explicitly identified and verified.
4. Approve the fictional fixture manifest, source rights, session expiry,
   restore, retention and operator reset policy before authorizing fixture
   implementation and rehearsal. Approve actual milestone capacity and
   any effort change before expansion.
5. Separately authorize commit and publication of this Design review if
   accepted. Implementation publication, hosting, real users, optional
   AI, sharing, external spend and submission remain separate.

**Exit classification: conditionally ready for participant-approved
Implementation entry.** Design documentation and ownership decisions are
sufficient to review the first bounded task. Installation, PostgreSQL
setup, exact locks, fixture policy approval and the checks described above
are open requirements. No development, infrastructure, tests or
publication are authorized by DES-005A itself.
