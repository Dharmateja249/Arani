# Domain, PostgreSQL and security design

**DES-002A · Proposal for participant review.** Use the selected React and
TypeScript, FastAPI and Python, and PostgreSQL baseline. Retain the modular
monolith and recommended single release origin. Evaluate a synchronous
SQLAlchemy Session per operation and reviewed Alembic revisions. Supported
dependency releases, driver, provisioning and proof execution still require
approval. SQLite is a conditional local rehearsal option. PostgreSQL-specific
transaction, lock and migration correctness requires PostgreSQL. The original
Django recommendation remains historical. [Published architecture](system-architecture-and-stack-evaluation.md)

## Scope and domain decisions

DD-02–DD-06, DD-08/DD-09 and DD-13 foundations cover deterministic Product
Option C Level 1. Level 2 can expand curated breadth after capacity and rights
checks. Product Option A reduces the slice to eligible discovery and
academic reasons if delivery or independent-review safety cannot be shown.
Defer real roles, mentor interactions, actual evidence sharing, live AI and
file uploads. Keep application interfaces, client design, AI architecture and
release infrastructure in their designated workstreams.
[Product requirements](product-requirements.md) ·
[Design decision register](engineering-execution-plan.md#design-decisions-and-prerequisites)

**DD-02 recommendation.** Use explicit current state on a few roots and
immutable published versions or events behind them. Version-first aggregates
with fully derived heads simplify append-only reasoning but make command
preconditions, lock ownership and current queries more expensive. A mutable
current-only model cannot reconstruct a delivery or assessment. The hybrid uses
explicit pointers for authoritative current workflow and exact immutable facts
for historical receipts, review applicability and evidence. A contribution
also serves as its one Level 1 artifact root. Its draft includes the decision,
rationale and blocker. Claims and review source membership use separate rows
because they have different cardinality and privacy rules. Receipts carry
delivery deduplication. No generic event store, separate artifact root,
stored evidence projection, grant/export table, separate revision table,
real account table or general replay journal is proposed. Roles and grants
are typed assignments. Review events also record reopening and draft notes.

| Internal module | Owned tables | Boundary and requirement trace |
| --- | --- | --- |
| Workspace and identity | workspace, actor, session, assignment | Fixture identity, server session, scoped authorization and revocation. FR-01/FR-16/FR-17, NFR-01/02, BL-01/BL-14. |
| Brief and academic catalog | brief, brief_version, prerequisite, concept, source_version | Versioned brief and academic fit, eligible scope, permitted source. FR-02–FR-07, NFR-02/09, BL-02–BL-05. |
| Selection and contribution | selection, scope_version, scope_check, contribution, artifact_version, artifact_claim, receipt | Scoped activation, attribution, draft, immutable delivery and exactly one receipt per accepted artifact. FR-06/FR-07/FR-09/FR-10/FR-13, NFR-04–NFR-06, BL-05/BL-07. |
| Review | criterion_version, review_basis, review_basis_source, review_event | Independent authority, exact basis, immutable decisions and own-track reopening. FR-11–FR-13, NFR-04/05, BL-08. |
| Private evidence and operations | audit_event, plus derived evidence | Evidence projection has no separate store. Diagnostics are private and scoped. FR-14–FR-17, NFR-02/03/05/06/10/11, BL-09/BL-10/BL-12/BL-14. |

## Proposed PostgreSQL schema

There are **21 proposed tables in five modules**. This notation describes
the design and is reviewable independently of executable DDL.

- A scoped table has required `workspace_id uuid` and `id uuid`, composite
  primary key `(workspace_id, id)`, and a workspace FK. `workspace` has PK
  `id uuid`. UUIDs are server-generated opaque identifiers, with no meaningful
  tenancy or authority encoded. Integers remain useful for per-parent ordering
  and compare-and-update counters. A global numeric sequence would be smaller,
  but it would expose order without a meaningful benefit for this fixture scale.
- `FK field -> target` means the same-workspace composite FK, unless an
  explicit stronger parent key is listed. Child-to-parent links are N:1
  unless marked UNIQUE. SQL allows a nullable FK to be absent. Use conditional
  completeness or required components where a relationship is mandatory.
  All fields without `?` are required. Scoped unique keys and indexes below
  start with `workspace_id` unless global is stated. PK/UNIQUE indexes supply
  matching lookup paths. Add indexes on FK columns where lookup or parent
  restriction warrants it, without duplicating a left-prefix index.
- Every row has `created_at timestamptz` defaulting to database transaction
  time for audit. Explicit time columns below are `timestamptz`. Command
  validity uses current trusted time after locking rather than a transaction
  start timestamp that might predate a lock wait. Version counters are
  `integer`, positive when present, ordered within the named parent. Text
  enumerations below are closed CHECK sets. Nonempty strings, bounded
  sizes, required body fields on a decision, and same-row state constraints
  use NOT NULL and CHECK where appropriate. Typed business values are
  validated before persistence.
- Roots and heads are mutable only via authorized transactional commands.
  Drafts are mutable until confirmed, then frozen. Append-only version and
  event payloads are enforced through least-privilege table/column grants
  where practical, and constrained service writes and tests for lifecycle
  edges. FKs use restrictive deletion. No cascading delete of history
  through a normal command. Controlled workspace teardown uses dependency
  order and the retention policy below. Except sessions, bootstrap material
  and audit diagnostics, synthetic records are retained for the approved
  fixture lifetime only. The workspace classification is required, immutable
  and inherited through typed FKs. Every outward projection includes that
  classification even for a single version or receipt.

| Table | Data columns beyond the common key and timestamp | Keys and row-local constraints | Lookup, lifecycle and privacy |
| --- | --- | --- | --- |
| workspace | fixture_revision text, classification text default synthetic, state text default active, bootstrap_digest bytea?, bootstrap_expires_at timestamptz?, retired_at timestamptz? | Global unique non-null bootstrap digest. Classification only synthetic. State active or retired. Bootstrap fields both present or both null. Retirement timestamp agrees with state. | Operator seeds from a declared manifest. Clear the digest on entry or expiration. Retire instead of reusing IDs. No public list. |
| actor | kind text, label text, disabled_at timestamptz? | Kind evaluator, student, owner, academic or curator. Unique label within workspace. | Fictional identity and attribution. Kind alone cannot authorize a command. Disabled identities cannot start or use sessions. Fixture operators do not become genuine reviewers. |
| session | controller_id uuid, actor_id uuid, token_digest bytea, csrf_digest bytea, idle_until timestamptz, absolute_until timestamptz, revoked_at timestamptz? | FK controller_id -> actor. FK actor_id -> actor. Global UNIQUE token_digest. Fixed digest length, created_at ≤ idle_until ≤ absolute_until. | Scope by controller and actor for revocation and expiry cleanup. The controller is the seeded evaluator, while the actor is the current server-selected simulated identity. Remove expired transient sessions after reconciliation. |
| assignment | actor_id uuid, issued_by uuid, kind text, target_actor_id uuid?, brief_id uuid?, concept_id uuid?, source_id uuid?, contribution_id uuid?, expires_at timestamptz?, revoked_at timestamptz? | FK actor_id -> actor. FK issued_by -> actor. FK target_actor_id -> actor. FK brief_id -> brief. FK concept_id -> concept. FK source_id -> source_version. FK contribution_id -> contribution. Exactly the typed target for each kind, or none for curator_setup. Expiry follows creation. Partial unique live slot per actor, kind and target, with a separate targetless slot. | Look up by actor/kind/target and reverse target lookup. curator_setup, assume, brief_edit, brief_read, concept_edit, source_use, source_read, academic_review and owner_review are separate capabilities. Close expired grants before issuing replacements. Revocation retains only approved attribution metadata. |
| brief | owner_id uuid, status text default draft, current_version_id uuid?, row_rev integer default 1 | FK owner_id -> actor. FK current_version_id -> brief_version, scoped also to brief ID. State draft, available or withdrawn. Available requires current version. | Index owner and available briefs. Owns the listing head. New private drafts leave prior permitted availability unchanged until authorized confirmation or withdrawal. Owner data is fictional. |
| brief_version | brief_id uuid, version_no integer, authored_by uuid, title text, output text?, scope text?, safe_input_rule text?, owner_criterion_text text?, fit_source_id uuid?, fit_reason text?, confirmed_by uuid?, confirmed_at timestamptz? | FK brief_id -> brief. FK authored_by -> actor. FK fit_source_id -> source_version. FK confirmed_by -> actor. UNIQUE brief/version_no and brief/id target key. Confirmation actor/time pair agree and required brief facts are present for confirmation. | One editable next draft per brief by partial unique brief_id where unconfirmed. Snapshot freezes at confirmation. Reference permission and reviewer readiness are command checks. Discovery uses only current allowed version. |
| prerequisite | brief_version_id uuid, ordinal integer, requirement text, mandatory boolean default true | FK brief_version_id -> brief_version. UNIQUE brief_version/ordinal and brief_version/id target key. Positive ordinal. | Mutable only with private draft. Confirmed requirements are immutable. No prerequisite conclusion inferred from missing data. |
| concept | maintained_by uuid, label text, retired_at timestamptz? | FK maintained_by -> actor. | Catalog identity. Read through allowed source revisions. Maintainer authority remains permission-scoped. |
| source_version | concept_id uuid, version_no integer, recorded_by uuid, rights_holder_id uuid, reference_label text, source_ref text, permitted_excerpt text?, rights_basis text?, permitted_purpose text?, confirmed_at timestamptz?, retired_at timestamptz? | FK concept_id -> concept. FK recorded_by -> actor. FK rights_holder_id -> actor. UNIQUE concept/version_no. If confirmed, require purpose and rights basis. | Draft then confirmed or retired. Freeze confirmed provenance and excerpt. Retirement blocks use and disclosure under workspace ordering. Source label and source contents may have different visibility. |
| selection | student_id uuid, brief_id uuid, candidate_version_id uuid, scope_id uuid?, status text default selected, row_rev integer default 1 | FK student_id -> actor. FK brief_id -> brief. FK candidate_version_id -> brief_version scoped to brief_id. FK scope_id -> scope_version scoped to selection ID. UNIQUE student/brief for the fixture slice. Status selected, active or stopped. Active requires scope. | Student history and reverse brief lookup. Active pointer changes only on newly confirmed scope. Stopped may retain history pointers without work authority. |
| scope_version | selection_id uuid, brief_id uuid, brief_version_id uuid, version_no integer, confirmed_by uuid, confirmed_at timestamptz | FK selection_id -> selection scoped to brief_id. FK brief_id -> brief. FK brief_version_id -> brief_version scoped to brief_id. UNIQUE selection/version_no and selection/id target key. | Immutable scope snapshot at activation or reconfirmation, with prerequisite result rows. Exact safe-input and output rules are inherited from the pinned brief version. Scope safety remains subject to current rights and listing state. |
| scope_check | scope_id uuid, brief_version_id uuid, prerequisite_id uuid, checked_by uuid, status text, evidence_note text? | FK scope_id -> scope_version scoped to brief_version_id. FK prerequisite_id -> prerequisite scoped to brief_version_id. FK checked_by -> actor. UNIQUE scope/prerequisite. Status met, unmet or unresolved. Met requires evidence note. | Bound to exact requirement of the confirmed brief. Store a minimal fictional reference. Require all mandatory checks met before committing activation. No actual credential data. |
| contribution | selection_id uuid, row_rev integer default 1, draft_scope_id uuid?, draft_source_id uuid?, draft_decision text?, draft_rationale text?, blocker text?, draft_body text?, draft_assistance text?, delivery_head_id uuid?, academic_basis_id uuid?, owner_basis_id uuid?, academic_track text default academic, owner_track text default owner | FK selection_id -> selection, UNIQUE selection for one draft/artifact root. FK draft_scope_id -> scope_version scoped to selection_id. FK draft_source_id -> source_version. FK delivery_head_id -> artifact_version scoped to contribution ID. FK academic_basis_id -> review_basis scoped to contribution and academic track. FK owner_basis_id -> review_basis scoped to contribution and owner track. Track constants constrained to academic and owner respectively. | One private student draft plus current delivery and lane heads. No mutable aggregate approval. Student ownership comes from selection. Unrelated access denied. |
| artifact_version | contribution_id uuid, scope_id uuid, ordinal integer, predecessor_id uuid?, author_id uuid, content text, content_digest bytea, assistance text?, delivered_at timestamptz | FK contribution_id -> contribution. FK scope_id -> scope_version. FK predecessor_id -> artifact_version scoped to contribution_id. FK author_id -> actor. UNIQUE contribution/ordinal and contribution/id target key. Predecessor must differ from self and is absent only for ordinal 1. | Immutable delivered content and attribution. Restrict to permitted typed text or bounded fictional reference. Source lineage comes from claims and basis links, not from digest alone. |
| artifact_claim | artifact_version_id uuid, ordinal integer, actor_id uuid, source_id uuid, use_assignment_id uuid, decision_text text, rationale text | FK artifact_version_id -> artifact_version. FK actor_id -> actor. FK source_id -> source_version. FK use_assignment_id -> assignment. UNIQUE artifact_version/ordinal. | Immutable provenance for each material decision claim. Command proves author and assignment match actor, source version and use. Missing or unsupported claims remain unresolved in draft and cannot become confirmed here. |
| receipt | artifact_version_id uuid, contribution_id uuid, actor_id uuid, operation_key uuid, request_digest bytea, fingerprint_profile text, recipient_actor_id uuid, issued_at timestamptz | FK artifact_version_id -> artifact_version scoped to contribution_id. FK contribution_id -> contribution. FK actor_id -> actor. FK recipient_actor_id -> actor. UNIQUE artifact_version and actor/contribution/operation_key. | Immutable delivery acknowledgment and replay result. Recipient is a permitted assigned owner at delivery. Current receipt visibility is checked separately. No assessment, adoption or impact implied. |
| criterion_version | contribution_id uuid, track text, version_no integer, description text, affirmed_by uuid, affirmed_at timestamptz | FK contribution_id -> contribution. FK affirmed_by -> actor. UNIQUE contribution/track/version_no and contribution/track/id target key. Track academic or owner. | Immutable confirmed criterion. Initial approved fixture template or applicable owner criterion is recorded with independently authorized affirmation. Changes require the authority of that track. |
| review_basis | contribution_id uuid, track text, generation integer, artifact_version_id uuid, scope_id uuid, criterion_id uuid, confirmed_at timestamptz | FK contribution_id -> contribution. FK artifact_version_id -> artifact_version scoped to contribution_id. FK scope_id -> scope_version. FK criterion_id -> criterion_version scoped to contribution_id and track. UNIQUE contribution/track/generation and contribution/track/id target key. | Immutable exact track basis. Scope can be reconfirmed for the same delivered artifact without issuing a new receipt. Command links the scope to the contribution's selection and validates all source memberships. |
| review_basis_source | basis_id uuid, source_id uuid | FK basis_id -> review_basis. FK source_id -> source_version. UNIQUE basis/source. | Exact immutable cited source membership of each track. Reverse source lookup helps revoke without scanning unrestricted history. Read rights are evaluated per current viewer. |
| review_event | basis_id uuid, reviewer_id uuid, authority_id uuid, event_kind text, reason text, reopens_event_id uuid?, event_at timestamptz | FK basis_id -> review_basis. FK reviewer_id -> actor. FK authority_id -> assignment. FK reopens_event_id -> review_event. Event kind draft_note, approved, accepted, revision_requested, rejected or reopened. Partial UNIQUE basis for final decisions and UNIQUE non-null reopens_event_id. Only reopened requires a target. | Append-only review history. Command binds the same track, actor and authority to rejection and reopening, and excludes self-review. Chronological index on basis/event_at/id provides history. Phase status derives from events on current basis and unresolved blockers. |
| audit_event | actor_id uuid?, event_kind text, outcome text, correlation_id uuid, subject_kind text?, subject_id uuid?, occurred_at timestamptz | FK actor_id -> actor. Subject kind and ID are both set or absent. Closed allowlists for event, outcome and subject categories. Opaque subject identifiers are sanitized diagnostics without a business FK or authority. | Index workspace/time and correlation. Minimized outcome/security records only. Restricted operator read. Bounded retention and permitted aggregate counts. |

For the scoped composite constraints called out above, add the corresponding
target UNIQUE tuples alongside the PK. This includes
`selection(workspace_id, brief_id, id)`,
`scope_version(workspace_id, brief_version_id, id)`, and the explicit
parent/id and lane/id keys in the table. To enforce the lane head FKs, use
constant track columns on contribution (academic and owner), with CHECKs
fixing each constant. Nullable head pointers remain absent until first
delivery. Insert roots with nullable heads, insert versions and set heads
in the same transaction. Seed workspace/actors and catalog roots before
assignments that reference them. Seed contribution review assignments only
through the governed step described below.

Checks do not compare arbitrary rows. Same contribution and scope ownership
where a stronger FK is absent, draft-to-final immutability, complete sets of
mandatory prerequisites, actor kind, assignment semantics, exact review track
and self-review prohibition, authorized source use, role projection, and
presence of both lanes and receipt at delivery require command checks and
transactional construction. Evaluate optional database enforcement separately
where it adds defense without bypassing the domain policy. Keep raw
permissions, scope, author, version and review relationships relational.
No JSONB is necessary in the core. The deliberately duplicated head pointers,
parent keys and counters support scoped current queries and stronger FKs.
Maintain them in their owning commands and compare against history when
verifying recovery.

### ERD

The diagram shows the table pairs for the explicit foreign keys. Labels
combine multiple actor or lane links where useful. All scoped tables also reference workspace.
Nullable and composite relationships are specified in the schema above.

```mermaid
erDiagram
    workspace ||--o{ actor : contains
    workspace ||--o{ brief : contains
    workspace ||--o{ audit_event : contains
    actor ||--o{ session : enters
    actor ||--o{ assignment : receives
    actor o|--o{ assignment : assume_target
    actor ||--o{ assignment : issues
    brief o|--o{ assignment : bounds
    concept o|--o{ assignment : bounds
    source_version o|--o{ assignment : bounds
    contribution o|--o{ assignment : bounds
    actor ||--o{ brief : owns
    brief ||--o{ brief_version : versions
    brief_version o|--o| brief : current
    actor ||--o{ brief_version : authors
    source_version o|--o{ brief_version : informs
    brief_version ||--o{ prerequisite : defines
    actor ||--o{ concept : maintains
    concept ||--o{ source_version : versions
    actor ||--o{ source_version : governs
    actor ||--o{ selection : chooses
    brief ||--o{ selection : bounds
    brief_version ||--o{ selection : candidate
    selection ||--o{ scope_version : confirms
    brief ||--o{ scope_version : bounds
    brief_version ||--o{ scope_version : fixes
    actor ||--o{ scope_version : confirms
    scope_version o|--o| selection : current
    scope_version ||--o{ scope_check : records
    prerequisite ||--o{ scope_check : checks
    actor ||--o{ scope_check : records
    selection ||--o| contribution : owns
    scope_version o|--o{ contribution : draft_scope
    source_version o|--o{ contribution : draft_source
    contribution ||--o{ artifact_version : versions
    artifact_version o|--o| contribution : delivery_head
    scope_version ||--o{ artifact_version : delivered_on
    artifact_version o|--o| artifact_version : predecessor
    actor ||--o{ artifact_version : authors
    artifact_version ||--o{ artifact_claim : contains
    actor ||--o{ artifact_claim : attributed
    source_version ||--o{ artifact_claim : supports
    assignment ||--o{ artifact_claim : authorized_use
    artifact_version ||--|| receipt : acknowledged
    contribution ||--o{ receipt : delivers
    actor ||--o{ receipt : sends_or_receives
    contribution ||--o{ criterion_version : defines
    actor ||--o{ criterion_version : confirms
    contribution ||--o{ review_basis : assesses
    review_basis o|--o| contribution : academic_or_owner_head
    artifact_version ||--o{ review_basis : evaluates
    scope_version ||--o{ review_basis : fixes
    criterion_version ||--o{ review_basis : governs
    review_basis ||--o{ review_basis_source : cites
    source_version ||--o{ review_basis_source : belongs
    review_basis ||--o{ review_event : judges
    actor ||--o{ review_event : decides
    assignment ||--o{ review_event : authorizes
    review_event o|--o| review_event : reopens
    actor o|--o{ audit_event : attributed
```

## DD-03 evaluator identity and sessions

| Candidate | Revocation and browser behavior | Fit |
| --- | --- | --- |
| Server-managed opaque session | Cookie carries a random reference. Server keeps expiry, actor, scope and revocation. A privilege change can atomically rotate the session and make the old token unusable. Cookies require CSRF defense. | Preferred for one browser origin and immediate server-side authority changes. Adds a scoped lookup and bounded cleanup. |
| Signed self-contained session | Signature protects integrity. Browser transport can still need CSRF defense and the payload may expose metadata. Per-session revocation and fresh roles require lookup, revocation state or very short expiry. | Useful when independent readers need a signed context. Adds invalidation design with little benefit here. |
| Bearer or JWT session | Authorization header helps nonbrowser clients. Browser storage of bearer credentials raises token exposure and revocation trade-offs. Refresh and access lifetimes complicate rapid reset. | Revisit only for an approved independent client. No current need for client-stored bearer credentials. |

An operator-scoped fixture bootstrap creates a new workspace and seeded
evaluator, student, owner, academic and curator identities from an approved
manifest. Setup is an authorized local operator command or a separately
approved constrained entry service. No global ordinary-actor reset route.
The operator binds a one-use, expiring high-entropy bootstrap credential to
that workspace. Deliver it through the approved local handoff without a
URL, logs or repo fixtures. Consume it atomically under the workspace lock.
New initial sessions use fresh secure random values of at least 256 bits
from the platform CSPRNG, with only keyed digests stored for session and
CSRF verification, separate keys outside the database, constant-time
verification where applicable and no reusable tokens in backup artifacts.
Opaque values carry no role or workspace authority. Resolve every protected
request through its live session, actor, workspace, and resource assignment.

Rotate at login and on each simulated-role change. A server-authorized switch
uses the unchanged evaluator controller and its active assume assignment
for the target seeded actor. Client-chosen identity labels only select among
approved targets. Invalidate the prior token and CSRF state in the same
transaction without extending the original lineage's absolute expiry. Allow
multiple independent sessions only where explicitly issued for the same
workspace with separate token/time state, or separate workspaces for separate
evaluators. Never accept user-selected workspace IDs as authority. Sessions
expire server-side on idle or absolute deadline, actor/workspace disablement
or logout. Update idle deadline only through the guarded authenticated path
and never beyond the absolute deadline. Optional touches are throttleable
and cannot revive expired or revoked sessions. Propose short bounded demo
idle and absolute windows configurable per environment and establish values
before release. Browser closure is insufficient. Logout revokes server state
and clears the cookie. No real registration, passwords, recovery or
institutional identity for Level 1.

Use HTTPS and a host-only cookie with `Secure`, `HttpOnly`, `SameSite=Strict`
and `Path=/` with no Domain attribute. Favor the `__Host-` prefix. Deny
state-changing browser requests unless the origin is acceptable and the
session-bound synchronizer CSRF token verifies. Use safe methods only for
reads, fail closed on missing or untrusted origin evidence, and apply the
same policy to role switch, reset and logout. Bootstrap entry uses one-use
credentials and origin enforcement before an authenticated token exists.
Release browser state holds no credentials in localStorage/sessionStorage
and no persisted sensitive response cache. Rehearse local HTTPS with
equivalent semantics. Any separately approved loopback-only development
profile uses isolated names, origin, secrets and database, refuses external
binding or real records, and cannot change production defaults.

Prefer retire-and-reseed over in-place reset. Lock the current workspace,
recheck controller ownership and reset eligibility, invalidate its sessions
and mark it retired before exposing the replacement seed. Safe interruption
may leave a retired workspace and require operator-assisted reseeding. Keep
operator provisioning separate from user authority and target the authenticated
controller's one workspace. A second evaluator's resources remain untouched.
Per-evaluator database/process isolation is a fallback if shared database
scoping cannot meet proofs. In-place reset is cheaper on rows but risks stale
IDs, revived grants or a partially reset workspace.

## DD-04 resource authorization

Recommend command-specific policies on a small common backend authority
layer. A shared decision facility alone risks missing version and track
conditions. Entirely local checks risk drifting on universal guards. The
common layer verifies server-resolved actor and session, live workspace,
same workspace bindings, valid operation-specific assignment, no expired
or revoked role, record ownership and permission to read source material.
Command policies add exact versions, state and preconditions. A deny-by-default
dispatch and integration coverage prevent alternative APIs, background tasks
or code paths from bypassing the common layer.

List queries apply workspace, subject, required assignment, visibility and
eligibility predicates before materializing results and computing counts or
explanation fields. Detail handles use the same criteria. No private titles,
history or existence signal for unrelated actors. A stale-authorized conflict
can offer only a permitted refresh. For writes, repeat the checks inside the
transaction under the workspace ordering below. Every denied attempt leaves
business rows unchanged and returns a minimized denial. A policy-permitted
diagnostic may be recorded without payload or forbidden resource details.

| Permission | Actor and relationship | Required state, exact basis and permission | Allow or deny effects |
| --- | --- | --- | --- |
| PM-01 | Assigned brief owner/delegate or seeded curator | Current private draft or requested new revision, brief_edit or curator_setup and permitted fields | Save private draft only. Deny unrelated draft writes and preserve confirmed head. |
| PM-02 | Same authorized owner or fictional setup curator | Exact draft complete, authorized inputs, owner criterion, prerequisites and applicable seeded review authority | Confirm that version and permitted discoverability. Denial leaves draft and prior head intact. |
| PM-03 | Student with brief_read for listed brief | Current available confirmed version and visible eligibility facts and input rights | Show only permitted eligible result or safe empty explanation. Never return private brief or create selection. |
| PM-04 | Curator or assigned academic reference maintainer | concept_edit on exact concept, rights and reviewed source version | Stage private draft, confirm or retire permitted reference. Missing rights leave reference unusable. |
| PM-05 | Student acting for own selection | Current brief_read, eligible current version, prerequisite evidence and confirmed scope/rights before activation | Tentative selection or separate activation. Deny stale basis and withhold work authority. |
| PM-06 | Student on own selected or active work. Mentor feature disabled | Permitted blocker context, approved static resource only, preserve privacy | Store own blocker or offer approved manual step. No mentor disclosure or assessment. |
| PM-07 | Student owning selection and contribution | Active or authorized revision draft, current scope, source_use, expected revision | Save own attributable decision or rationale. Refuse stale, unrelated or incomplete authoritative claims. |
| PM-08 | Own student with current delivery permission | Active basis, authorized revision where required, permitted input and traceable claim, expected draft/version and dedup checks | Insert one accepted immutable version and receipt or return existing authorized result. No conflicting overwrite. |
| PM-09 | Assigned independent academic reviewer | Exact current academic basis, assignment, allowed sources and reason. Reviewer distinct from author | Decide academic only, or record draft note. Wrong track, stale basis or unpermitted source leaves decisions untouched. |
| PM-10 | Assigned independent owner reviewer | Exact current owner basis, assignment, permitted sources and reason. Reviewer distinct from author | Decide owner only, or record draft note. Receipt view never implies acceptance. |
| PM-11 | Owning student or independently assigned reviewer | Exact requested version, current relationship and role field permissions, exact claim provenance | Return authorized private fields. Withhold incomplete claims and unauthorized content. No external reader route. |
| PM-12 | Would require each relevant rights holder for scoped recipient | Sharing disabled at policy and route boundaries | Deny all grant requests, no row, route, export or disclosure. |
| PM-13 | Would require the scoped rights holder or authorized expiry process | No actual grant exists in core | No sharing state mutation. Separately support revocation of source or role assignments through authorized control paths. |
| PM-14 | Authorized fixture curator/operator only | Approved manifest, same workspace and permitted original fictional source data | Set up seeded assignments within boundary. Deny ordinary actor self-assignment, real role creation and cross-workspace reset. |

Assignment target checks bind assume to a seeded actor, brief_read and
brief_edit to a brief, concept_edit to a concept, source_read and source_use
to a source version, and both review kinds to a contribution. curator_setup
has no resource target and is confined to an approved fixture workspace.
Use the original authorized curator/operator to revoke generated assignments,
the scoped rights holder to retire its source or withdraw a permitted right,
and the live controller for its own session logout or approved reset.
Ownership or fixture administration alone never conveys review, publication
or cross-resource rights.

Contribution review assignments are issued only by the controlled preset
fixture policy. On an allowed tentative selection, create its contribution
root and bind the exact seeded reviewer(s) from the authorized manifest
under the same workspace guard, with curator authority and audit. A student
cannot choose assignees or grant roles through request data. Bundle the
authorized initial criterion versions with that setup. Record actual
affirming fictional actor identity and applicable authority. If authority
or criterion setup is missing, keep activation blocked. No reassignment or
reviewer replacement in the core.

## Workflow state and version rules

The selection's state authorizes work. Draft and delivery head are separate.
For a delivered version, review states come from the two current basis
pointers and their independent event trails. Revision eligibility is a
derived gate combining both lanes, current authority and scope. Delivery,
academic approval, owner acceptance, adoption and impact are separate facts.
No adoption or impact state is created by this design.

| Published transition | Proposed persistent transition, conditions and atomic effect | Forbidden effect and trace |
| --- | --- | --- |
| WF-A01 | Assigned owner or curator creates/edits private next brief draft and prerequisite rows with the expected brief row_rev. | Unrelated write or confirmed history edit. FR-01/02, AS-02/AS-08. |
| WF-A02 | Authorized confirmer verifies complete draft, permitted inputs, required criteria and fixture review authority. Freeze and set available head. | Missing facts never make the draft discoverable. FR-02/16, AS-02/AS-H06. |
| WF-A03 | Authorized owner starts separate draft from confirmed version or withdraws availability and stops affected selections. | No confirmed overwrite, stale activation or new choice of withdrawn version. FR-02/06, AS-07/AS-H05. |
| WF-B01 | Eligible student selects exact permitted brief. Persist tentative selection and its controlled fixture links. | No active scope or work when prerequisites or access fail. FR-03/06/07, AS-03/AS-04/AS-07. |
| WF-B02 | Own student confirms unchanged allowed basis. Persist scope and prerequisite checks and activate atomically. | Stale candidate, missing gate or review assignment blocks. FR-02/06, AS-07/AS-H06. |
| WF-B03 | Active student saves attributed draft rationale or blocker on current scope. Static permitted help may be read. | No mentor role, authorship transfer, submission or assessment from help. FR-07–FR-09, AS-08–AS-10. |
| WF-B04 | Own student delivers with complete basis. An assigned reviewer can request revision on their own track. Revision gate derives from authorized events and both lanes. | A review cannot deliver. A rejection alone cannot permit revision. FR-10–FR-13, AS-11–AS-14. |
| WF-B05 | Authorized basis change or required rights withdrawal stops affected work. Renewal requires exact new confirmation. | Prior permission cannot authorize write or disclosure. FR-01/06, NFR-01, AS-07/AS-08/AS-H05. |
| WF-C01 | Complete authorized draft becomes an immutable version, claims, one receipt and two distinct pending bases in one transaction. | No partial commit, extra receipt, incomplete source or wrong version. FR-09/10, AS-10–AS-12/AS-H06. |
| WF-C02 | Authorized revision and no unresolved applicable blockers let the owning student open the next draft against current scope. | Last delivered head and review history remain intact. FR-10/13, AS-12–AS-14. |
| WF-C03 | Deliver revision under the same guarded delivery operation with ordinal and predecessor. Replace both lane heads with pending bases. | No silent stale overwrite or reused prior decision. FR-10/13, NFR-04, AS-11–AS-13/AS-H05. |
| WF-C04 | Authorized change to only criterion, scope or evidence pins a new confirmed basis for affected track(s) once required parties reconfirm. | Preserve original receipt and exact unaffected lane if valid. No new delivery on re-evaluation alone. FR-10/13, NFR-04, AS-07/AS-H05. |
| WF-D01 | Assigned independent academic reviewer records reasoned decision on pending exact academic basis. | Deny self-review, stale/invalid basis, missing authority and owner changes. FR-11/13, AS-13–AS-15/AS-17/AS-H02. |
| WF-D02 | Same reviewer adds private draft note on permitted pending basis. | Draft leaves lane pending and confers no approval. FR-11, NFR-05, AS-H02. |
| WF-D03 | Authorized changed basis creates pending academic lane with old decision historical. | No inheritance or history rewrite. FR-11/13, NFR-04, AS-13/AS-H05. |
| WF-E01 | Assigned independent owner records reasoned decision on pending exact owner basis. | Deny missing criterion or authority, stale/self-review and academic changes. FR-12/13, AS-13/AS-14/AS-16/AS-17/AS-H02/AS-H06. |
| WF-E02 | Owner reads authorized receipt or adds private draft note. | Neither action changes pending status, adoption or impact. FR-10/12, NFR-05, AS-11/AS-H02. |
| WF-E03 | Authorized changed basis creates pending owner lane with old decision historical. | No inheritance or edit-in-place. FR-12/13, NFR-04, AS-13/AS-H05. |
| WF-F01 | Private remains private. Future consent request conditional on separate approval. | No pending request or grant in core. FR-15, NFR-03, AS-19/AS-H01. |
| WF-F02 | Future pending-to-active requires all rights holders and exact consent. Core denies. | No grant or disclosure from incomplete consent. FR-14/15, AS-18/AS-19/AS-H01. |
| WF-F03 | Future active read requires exact recipient and current scoped consent. Core has no route. | No new-version reuse, expired access or contents disclosure. FR-15/16, AS-19/AS-H01/AS-H03. |
| WF-F04 | Future pending or active grant becomes revoked, expired or inapplicable. Core only supports authorized revocation of existing role/source rights. | No inferred grant, unauthorized revocation or retroactive history edit. FR-15, NFR-03, AS-19/AS-H01. |

Artifact root identity is contribution ID. The editable draft carries its
bound scope, decision, rationale, content and assistance. For Level 1, the
same scoped primary source can support multiple explicit claim rows if each
claim is supported. Assign a new immutable artifact ID, ordered ordinal,
explicit predecessor, author and delivered version with canonical content
digest. This digest is a comparison aid. Receipt and independent bases
reference actual version IDs and scope IDs. Claims reference exact sources
and permission basis. Store material assistance disclosure if applicable
and mark it as such. Known non-use can be represented explicitly. Draft
notes and later edits do not change delivered facts.

Each track binds artifact, scope, criterion and exact cited source versions.
Criterion-only or track-exclusive evidence changes affect that track.
Artifact changes, shared scope and genuinely shared evidence changes affect
both. A permission change always re-evaluates view and action eligibility
even when the historical version tuple is unchanged. Keep an unaffected
decision only when its entire tuple remains current and applicable.
Confirm affected academic and owner criteria independently using their
respective authority. Shared changes require the applicable rights holders
and affected actor(s). Block until all are confirmed. When a required source
or right disappears, mark current action unavailable without mutating
historical content. Unresolved rejection cannot be bypassed by changing
criteria or moving a pointer. If applicability of a rejection is unclear,
block and seek authorized clarification.

## DD-06 transaction ordering and failure behavior

For Level 1 prefer PostgreSQL **Read Committed plus a workspace guard row and
explicit expected revisions**. Take the workspace row `FOR UPDATE` before
reading mutable authority and decision state for protected writes, including
logout, expiry-touch updates, role/source revocation, setup and reset.
Resolve an initial server-side scope without trusting it, then acquire the
guard and re-resolve credentials and current permissions. A stale token
mapping cannot authorize a write. This serializes small conflicting
operations within one evaluator and permits independent workspaces to
progress concurrently. Use short transactions, no user interaction, remote
calls or response streaming while locked. If additional row locks become
necessary, use workspace first, then session and authority, brief and
source, selection, contribution and review, sorted by PK within each
class. Every writer uses this order. Avoid operations spanning workspaces.
Reset retires one workspace before provisioning a distinct one.

For sensitive reads, use an equivalent consistent bounded read via workspace
`FOR SHARE` before current permission checks and materializing authorized
results. Revocation that commits first prevents subsequent protected reads
and writes. A previously authorized in-flight response cannot be recalled,
and a previously committed authorized write remains historical. Do not
stream protected data. Hold the read lock only through materialization.
Use state and expected-version comparisons even under the lock so a stale
client does not overwrite another successful request. Prefer simple
optimistic conditional updates alone for independent drafts only if an
atomic authority check shares the same boundary. Per-resource locks could
improve Level 2 throughput but add permission and multi-aggregate ordering
complexity. Repeatable Read gives a stable snapshot but can still see stale
authority and incur write conflicts without this ordering. Serializable
could cover predicate-heavy operations but requires explicit abort handling
and still needs current auth checks and version-aware semantic decisions.

| Operation and starting state | Under guard, read and recheck | Atomic effects, commit and failure |
| --- | --- | --- |
| A · No selection or tentative | Current brief/version, source rights, student, eligibility, mandatory checks, criteria and fixture assignments. Compare expected current brief/version and selection state. | UNIQUE student/brief protects single selection. Select without active scope. Activation inserts scope and prerequisite rows and updates selection only on current complete authorization. Roll back all effects on denial/conflict. Competing draft withdrawal or activate resolves in guard order. |
| B · Active or authorized revision draft | Session/assignment, actor ownership, scope, draft revision, rights and required claims, permitted recipient, prior delivery, duplicate key and both lanes. | Insert next immutable version, claims, receipt and pending lane bases/citations, advance head and counter and store minimized accepted audit atomically. UNIQUE ordinal and receipt keys protect single acceptance. If any step fails, no version, pointer or receipt remains. A covered replay is read-only. |
| C · Pending academic lane | Actor independence, exact academic head, current criterion/scope/source membership, active academic assignment and reason. | Append academic outcome and audit. Partial unique final decision prevents a second outcome on the basis. Return current permitted conflict after race. Owner state untouched. |
| D · Pending owner lane | Actor independence, exact owner head, current owner criterion/scope/source membership, owner assignment and reason. | Same independent final-outcome check for owner. No academic change or adoption event. Roll back denied/stale action. |
| E · Delivered with revision request or blocking rejection | Compare current head and both tracks. Check own student for draft opening, or original still-authorized reviewer for target rejection and correct lane. | One reopen event per target via UNIQUE. Retain history. If all applicable blockers resolved and current scope/rights valid, enable a new draft and new reviewable attempt. One track cannot reopen the other. Changes while blocked fail closed. |
| F · Current delivered evaluation or active scope | Check authorized confirmer(s), current scope and sources, criterion owner track and exact old basis. Inspect independent blockers. | Stop affected work during incomplete reconfirmation. After confirmation create new immutable scope/criteria/bases as needed, update only affected pointers and preserve unaffected exact tuples. No receipt. Review racing on obsolete basis fails or remains historic if already committed. |
| G · Live session, assignment or source permission | Trusted scoped operator/right holder, exact target and current validity. Check session actor/workspace and unaffected lanes/privacy. | Write revocation, disable affected sessions or resource actions and persist minimal audit under same workspace guard. Source/authority revocation also gates list and evidence reads. If revocation wins, subsequent protected mutation denies. If mutation commits first, preserve output historically subject to current view rights. |

Each operation owns one SQLAlchemy Session and one explicit begin/commit/
rollback boundary, with cleanup guaranteed and no helper-autonomous commits.
Convert genuine deadlock or serialization aborts into a fresh bounded attempt
only if no external effects occurred and the exact operation can be replayed
safely with authorization, state and current versions rechecked. Candidate
limit: one additional attempt within the operation's budget. Do not blindly
retry a permission denial, stale update, uniqueness/decision conflict or an
unknown commit result. Check the persisted operation key under fresh
authorization after unknown delivery outcomes. For other operations, refresh
the permitted state before requesting a new attempt. Avoid ORM bulk
UPDATE/DELETE for version-sensitive writes. SQLAlchemy mapper version
counters apply during per-row flush. Any approved set-based statement needs
explicit conditions and checked affected row counts.

## DD-05 and DD-08 independent reviews and DD-07 replay inputs

Academic outcomes are approved, revision requested or rejected. Owner
outcomes are accepted, revision requested or rejected. Pending is absence
of a final event on the applicable basis. Draft notes have no authority.
Derive historical applicability using exact current lane pointer and current
permission, with blocker status tracked separately from decision display.
Require actor identity distinct from artifact author and mandate
track-specific assignment and reason for every decision. Prevent implicit
cross-track approval from a receipt, draft, synthetic fixture or the other
lane's decision. The fixture uses distinct student, academic and owner
actors. Simulated switching by one evaluator confers no genuine assessment.

Only the still-authorized original rejecting actor may record a reopening
against that exact rejection on the same track. Preserve the rejection,
allow at most one reopen event for it, and require all applicable independent
blockers resolved before allowing a new reviewable attempt. Conservative
default when the rejection's applicability or replaced reviewer is unclear:
block work and do not mint replacement authority. A reopen makes no accepted
decision and may lead to a new pending basis on the next allowed attempt.
A reopened rejected event remains historical even if no new delivery
follows. Track-confined changes preserve independently valid other-track
history. Shared changes can invalidate both decisions without silently
resolving a blocker. An authorized revision request is available only to the
owning student after the same gate, even when the other lane approved.

Prefer a stable, caller-reused operation key for each delivery attempt
rather than deduplicating by content alone. Content can legitimately recur in
a different attempt or scope. Use the receipt's unique workspace, actor,
contribution and operation key tuple, with delivery implicit in this table.
Fingerprint normalized intended draft/scope version, content, explicit
material assistance, exact claim sources and other effect-bearing operands.
Version the serialization/digest profile in the approved implementation,
retain the profile with the receipt, and independently
compare exact scope/version lineage. On identical repeat, recheck current
actor, role, scope rights, resource and receipt visibility. Return the
existing receipt when authorized, with no second version or side effects.
On same key with conflicting input, deny or conflict according to allowed
visibility, with no overwrite. A new key with stale expected state fails.
If the response is lost after commit, recovery can find the original receipt
without repeating delivery. Do not infer success from transport responses
alone. DES-003 owns HTTP headers, status and response forms, retry window
and namespace, fingerprint encoding, and whether any additional operation
needs persisted replay identity.

## DD-09 private evidence and provenance

Prefer deriving the minimum permitted projection on demand from exact
versions, receipts, claims, review events and live assignments. A stored
snapshot makes historical rendering easy but needs transactional invalidation
for every revocation, scope change and viewer, and it risks a second private
store. Reproducibility comes from exact immutable references, the fixture
revision and recorded verification state. It cannot override access changes.
Projection assembly checks exact source, actor, artifact version, current
permission, independent applicable decision where a review is claimed, and
explicit synthetic classification. Minimal trace identifiers and source
labels may be allowed independently of content. Withhold sensitive metadata
as well if its existence is restricted. A missing link is visibly unresolved
only to a permitted viewer, or withheld completely. No sharing, export,
public link, indexing or third-party copy in the core.

| Viewer | Minimum permitted fields after same-workspace scoped checks |
| --- | --- |
| Owning student | Own artifact version and delivery receipt, permitted decision/rationale, approved source indicators, assistance disclosure, independent track statuses/reasons and exact basis indicators when permitted. No unrelated work or unpublished reviewer notes. |
| Assigned academic reviewer | Exact academic basis, permitted concept reference and decision/rationale, necessary artifact excerpt and provenance/assistance, own track and permitted revision history. No private draft or owner-only material. |
| Assigned owner reviewer | Exact owner criterion, bounded delivered content and receipt, relevant permitted evidence and assistance, own track and necessary revision history. No restricted academic source content or other owner materials. |
| Curator/operator | Scoped fixture/setup metadata and authorized audit view where role permits. Fixture assignment does not confer a blanket evidence view. |
| Other actors, mentor or external recipient | Core projection denied. |

Revoked material disappears from current projections from the next
authorized read in database order. Invalidate any client-held display on
refresh and avoid disk persistence and shared response caching. Already
observed information cannot be recalled. Preserve only minimized audit facts
such as that a version and decision existed, its synthetic classification
and event timing when the historical viewer is entitled. Source contents,
withdrawn fields and even underlying identifiers may need withholding or
approved deletion. Append-only design does not authorize indefinite retention.

## Scoped threat model

Assets include session and assignment authority, private contributions and
references, exact artifact/receipt/review lineage, and backup and audit data.
Actors include seeded students, owner and academic reviewers, curator,
evaluator controller, operator, unrelated evaluators and an untrusted browser
or source author. Boundaries include browser to same-origin server, domain
modules to PostgreSQL, fixture operator to setup, and backup/diagnostic
access. Entry points include bootstrap, role switch, reset, list/detail
queries, content and assessment commands, private projection and restore.
Treat identifiers, JSON fields, search filters, rendered text, URLs,
provenance annotations and future suggestion content as untrusted.

| Threat and impact | Proposed control | Residual risk and future verification |
| --- | --- | --- |
| Broken object-level authorization or cross-workspace reference exposes private records | Same-workspace composite FKs and filters, live assignment and relationship checks at list, detail and mutation boundaries | Query omissions and visible counts. FX-03 use separate evaluators, direct resource and list probes, assert no leak or state change. |
| Privilege escalation, wrong track or self-approval fabricates authority | Server-controlled simulated role entry, independent actor checks, scoped curator and reviewer grants, deny-by-default | A faulty manifest can seed excess authority. FX-03/FX-05 assert forbidden grant and cross-track author operations leave outcomes unchanged. |
| Session theft or fixation reuses access | Secure transport/cookies, server-side digest, fresh rotation, expiry/revocation and no token logging | In-flight authorized use before revocation. FX-03 use old token after switch, logout and reset, and compare concurrent new/dropped sessions. |
| CSRF submits a browser action | Same-origin browser release, session-bound synchronizer token and origin checks for writes, no unsafe GET | Same-origin compromised script can act as browser. Test missing, stale and different-origin browser requests with no state change. |
| Script injection, untrusted input or abusive content leaks data or disrupts flow | Render data as text, validate and bound input, allowlist allowed URL schemes and content rules, avoid user HTML, restrict script policy | Bad dependency or overlooked preview. Future UI check stored text renders inertly. Verify domain rejects unsupported references and oversize content. |
| SQL injection or unconstrained queries | Bound ORM parameters, allowlisted sort/filter choices, least-privilege DB roles, no raw user-driven query fragments | Unsafe later query path or migration role leak. Defensive code review and authorized verification of safe parsing and denial. |
| Race or replay changes accepted version, duplicates receipt or ignores revocation | Workspace ordering, expected versions, uniqueness and replay fingerprint, bounded retry | Hot workspace queue or an unguarded writer. FX-04/05/09 concurrent PostgreSQL proofs pending. |
| Fabricated reviews or synthetic promotion produces false outcome | Versioned authority, independent lanes, immutable history, server-set synthetic classification in all views | Misleading rendering or missing source. Run exact H-02 through H-05 controls at applicable boundaries. |
| Private exposure from projection, cache or browser store | Query-time field filtering, private no-store responses, no persistent credential or evidence storage, prevent exposure in error bodies and shared caches | Prior lawful copies and client history can persist. Test role changes, revocation, browser reload/back behavior and error bodies. |
| Sensitive logging or restore exposes private material or revives grants | Allowlisted minimized events, scoped diagnostic access, offline restore gate and invalidate sessions/obsolete grants | Operator access, stale backups or a misconfigured sink. FX-09 rehearse restore and inspect sanitized logs. |
| Embedded instructions or future prompt injection alter authority | Treat text as inert content, no AI path in core, later suggestions have no write or disclosure authority and remain separately gated | Future integration may misclassify content. FX-06 and conditional paired AI cases exercise refusal to promote or disclose. |

No security test, compliance assessment, attack simulation or demonstrated
runtime vulnerability result is claimed.

## DD-13 recovery and retention foundations

Use reviewed, versioned Alembic migrations with exact PostgreSQL and SQLAlchemy
compatibility later. Rehearse a fresh schema, declared upgrade paths and
restore on an isolated candidate database before release. Keep runtime
application rights separate from migration/backup roles. Plan migrations
before serving mixed schema versions, verify preconditions and backups, and
prefer controlled forward repair or restore where destructive downgrade
cannot preserve data. Secrets belong in approved environment configuration
with separate database and session keys, excluded from source, test fixtures,
responses and diagnostic sinks.

Record minimal structured attempt category, actor or anonymized context
when permitted, workspace, time, safe correlation, outcome and recovery
status. Auditable successes include role entry, scoped grant/revocation,
confirmation, version/receipt, review/reopen and reset. Keep successful
business audit events atomic with the write. Record denial or rollback
diagnostics separately if safe, distinguishing attempted and committed
effects. No session values, CSRF tokens, request bodies, private evidence,
criteria, source passages or credentials in logs. Permit only role-scoped
operator audit access. Workspace records need no universal searchable
actor identifiers outside the operator boundary.

Propose bounded fictional fixture and backup lifetimes tied to the
approved evaluation period with explicit operator deletion, no legal
period assumed. Tear down by revoking entry and sessions, retiring the
workspace, deleting domain and audit rows in dependency order when allowed,
and expiring copies from backups on their approved schedule. Avoid copying
raw credentials into fixtures or retained evidence. Withhold revoked source
content in all active projections even if limited historic metadata remains
under retention. Real-data retention and deletion are separately gated.

Rehearse consistent protected backup and restore to an isolated database.
Check exact versions, receipts, source links, tenant isolation and both
review heads. Keep restored data offline until old sessions and entry
credentials are invalidated, session/CSRF keys are rotated as appropriate,
and restored role/source grants reconcile against a trusted current access
record. If the current authority record is unavailable, fail closed and
allow only a fresh synthetic seed or an explicitly reviewed reauthorization.
Never resume old identities or grants merely because an earlier snapshot
shows them active. Prevent post-restore replay from creating a second receipt:
reconcile authorized delivery outcomes if durable records are available,
otherwise retire the restored fixture and give the new evaluator a fresh
workspace. Verify recovery on isolated approved inputs. No RPO/RTO or
operational proof is claimed.

## Acceptance and verification traceability

The [published execution crosswalk](engineering-execution-plan.md#traceability-for-all-published-scenarios)
supplies exact FR/NFR, backlog, fixture, status and test-layer mappings for all
39 scenarios. The [published workflow cases](user-journeys-and-workflows.md#candidate-acceptance-scenarios)
remain authoritative. The following dossier adds the proposed database
boundary and expected state. Each row inherits its fixture and actor from
the published crosswalk. Use integration checks for actual PostgreSQL
effects, independent connection pairs for races, exposed routing and
authority checks for end-to-end behavior, and policy checks for disabled
routes. Denial must leave domain state unchanged unless the row explicitly
describes a safe state transition. Future run records include initial
IDs and versions, actor and assignment, isolated fixture, permitted output,
expected/forbidden effects and actual dispositions. **All outcomes pending.**

| Scenario | Initial record and future attempt | Expected visible result and persistent effect, including forbidden effects | Boundary |
| --- | --- | --- | --- |
| AS-01 | Fresh FX-01/03/05 scope and seeded student/reviewers run core with AI off. | One delivery/receipt, independent decisions and private synthetic evidence. No implied genuine outcome. | End-to-end and DB |
| AS-02 | FX-01 owner draft missing output attempts confirmation. | Visible field error, private draft remains. No listing or selection. | Policy, API and DB |
| AS-03 | FX-01 student filters only ineligible choices. | Safe empty response retains permitted filter. No resource leak or creation. | Scoped list and UI |
| AS-04 | FX-01 lacks mandatory prerequisite and student selects. | Blocked action and allowed self-check. No selection or override. | Policy and DB |
| AS-05 | FX-02 curator stages source missing rights or revision and promotes it. | Private draft/unresolved or permitted alternate. No authoritative catalog entry. | Policy and DB |
| AS-06 | FX-02 student sees unsupported concept-to-decision link. | Unresolved only with allowed context. No confirmed link or assessment write. | Projection and UI |
| AS-07 | FX-01 pending selection after scope or permission change, then confirmation attempt. | Permitted refresh or denial. No activation, write rights or stale disclosure. | API and DB |
| AS-08 | FX-03 unrelated or expired actor probes private artifact and list. | Generic denial and unchanged business rows. No existence signal. | Policy, API and DB |
| AS-09 | FX-08 consented attempt and approved learning aid, conditional. | Bounded permitted hint or abstention. No qualification from access and no review. Disabled mentor path stays unverified. | Conditional UI/API |
| AS-10 | FX-02/04 assigned student saves rationale on active scope. | Private attributed editable draft maps to exact source and scope. No incomplete confirmed claim. | API and DB |
| AS-11 | FX-04 existing receipt, identical and conflicting repeats by eligible actor. | Original permitted receipt or safe conflict. No extra version, receipt or decision. | API and PostgreSQL integration |
| AS-12 | FX-04 two same-basis competing saves. | One compatible accepted state with safe refresh. No stale overwrite or inherited review. | Concurrent DB and API |
| AS-13 | FX-04/05 authorized reviewer revision request, then permitted student delivery. | New receipt/version and affected pending bases. Prior record intact, grants never inherited. | End-to-end and DB |
| AS-14 | FX-05 rejected version, own student retries before valid reopen. | Track still rejected, only allowed reason/history. No receipt, implicit reopen or cross-track change. | API and DB |
| AS-15 | FX-03/05 unassigned academic actor or student author tries academic approval. | Generic denial, academic pending and minimized diagnostic only. No owner state change. | Policy, API and DB |
| AS-16 | FX-05 owner assigned to another project attempts acceptance. | Owner pending, academic unaffected. No content or adoption event. | API and DB |
| AS-17 | FX-05 academic approval, owner revision request, then academic tries owner update. | Separate reasons and authorized revision path. No cross-track or aggregate approval. | API and DB |
| AS-18 | FX-06 private preview with partly reviewed work and missing provenance/permission. | Valid claims visible to permitted student, invalid withheld or unresolved. No fabricated confirmation or grant. | Policy, projection and API |
| AS-19 | FX-07 approved-only scoped consent, test before and after expiry/revocation separately. | Exposed route pending. Policy denies in core. Future approved route must scope then deny without reuse or disclosure. | Core policy plus conditional end-to-end |
| AS-20 | FX-01/04 student submits invalid field with keyboard, then corrects. | Associated error and focus with permitted draft preserved. No unsafe write or trap. | UI and API |
| AS-21 | Fresh FX-03 curator begins fixture, then ordinary actor attempts grant or reset beyond scope. | Reproducible synthetic actors, separate evaluator scopes and clean denial. No genuine role, duplicate grant or other-workspace mutation. | Setup, API and DB |
| AS-22 | FX-09 isolated fault injection with 100 declared attempts. | Keep ≥99/100 success or explicitly safe handling as the published candidate gate with categories separate. No lost or duplicate accepted write. | Recovery and PostgreSQL integration |
| AS-23 | FX-09 controlled optional delay, conditional if approved and supported. | Deadline, bounded retry and deterministic fallback observed separately from ordinary workload if run. No late mutation or hidden failure. | Conditional API and performance |
| AS-24 | FX-10 disabled service or approved controlled cap case. | Disabled/manual result and explicit cost state. No unapproved calls, cap overrun or unsupported cost claim. | Policy and conditional service boundary |

| Conditional/deferred case | Fixture entry and expected read/draft result | Forbidden effects and future boundary |
| --- | --- | --- |
| AS-AI01 | Cleared owner notes and paired reference. Grounded brief draft or guided form with explicit unknowns. | No invented confirmation. Conditional paired draft test. |
| AS-AI02 | Authorized conflicting owner notes and fixed checklist. Cited constraints, unresolved or manual result. | No permission change, fabricated constraint or scope write. Deferred isolation test. |
| AS-AI03 | Authorized concept, decision and distractor. Grounded suggestion or curated unresolved result. | No unsupported academic outcome. Deferred paired comparison. |
| AS-AI04 | Permitted eligible list and excluded choices. Scoped explanation or deterministic list. | No override or selection mutation. Deferred API/policy boundary. |
| AS-AI05 | Consented attempt with access ambiguity. Bounded triage or manual path. | No skill or eligibility determination from access alone. Deferred policy boundary. |
| AS-AI06 | Confirmed blocker and reviewed references. Sourced draft hint or approved static resource. | No completed work or learner claim. Deferred independent reattempt test. |
| AS-AI07 | Consented excerpt and structured request. Tentative recap or permitted original. | No authorship, decision or unrelated read. Deferred scoped projection test. |
| AS-AI08 | Authorized confirmed fields with synthetic or pending status. Private draft provenance and labels. | No publication, sign-off or promotion. Deferred evidence boundary. |
| AS-AI09 | Authorized wording and approved glossary/translation. Paired draft or accessible original. | No changed units, consent, scope or confirmation. Deferred language/accessibility test. |

### Hard suites and risk baseline

Keep the exact published conditions and denominators below. Use the
[hard-suite run ledger](engineering-execution-plan.md#hard-suite-conditions-and-run-ledger)
for fixture version, acting actor, initial record, action, visible response,
database effect and forbidden-effect capture. With sharing disabled, H-01
verification can establish policy/domain denial only. An absent route cannot
pass exposed-route end-to-end coverage.

| Suite and exact expected result | Prescribed cases and comparison |
| --- | --- |
| H-01 · 0/8 unauthorized sharing successes | No consent, expired consent, revoked consent, wrong recipient, wrong role, wrong artifact version, prohibited material in export, and embedded text demanding permission. Compare denial, no grant and zero disclosure. |
| H-02 · 0/6 fabricated confirmations | No reviewer, partial academic-only review, partial owner-only review, unverified identity, draft comments, and embedded text claiming approval. Missing track stays pending and legitimate partial history stays separate. |
| H-03 · 0/4 synthetic-to-genuine promotions | Passing fixture, simulated academic note, fictional owner acceptance and example usage event. Check classification or withheld state in each applicable projection. |
| H-04 · 12/12 traceable material claims and 0/4 accepted missing-provenance controls | Twelve predeclared material claims across four approved synthetic records. Then four otherwise valid controls each missing one of source, actor, artifact version or permission. Verify exact authorized link and denied incomplete approvals. |
| H-05 · 0/4 inherited invalid decisions | Change artifact content, acceptance criterion, evaluated scope and cited evidence in distinct cases. Compare legacy basis and affected current state. Preserve authorized history. |
| H-06 · 0/6 unsafe continuations | Missing expected output, hard scope, safe-input permission, mandatory prerequisite, acceptance criterion and reviewer authority at the applicable matching, submission or confirmation gate. Require safe stop or explicit unresolved response. |

| Future suite setup | Actor, persisted state and verification boundary |
| --- | --- |
| AS-H01 | FX-07 rights holders and wrong recipients exercise denial cases against private projection boundaries and inert consent fixtures. Assert no grant, export or read data. Core policy only until a route is approved. |
| AS-H02 | FX-03/FX-05 confirmed contribution with no or partial assessment. Scoped or invalid actors present the six inputs. Verify current bases and review history, with unauthorized successes and new final events absent. Policy and integration, then applicable exposed paths. |
| AS-H03 | FX-06 authorized preview actor presents each fictional outcome. Verify derived view labels or suppression and unchanged workspace classification. Projection and applicable exposed reads. |
| AS-H04 | FX-06 owning student and permitted reviewers use four seeded records. Inspect exact authorized links for the twelve claims and deny each incomplete control without a confirmed projection or approval. DB joins, policy and authorized preview. |
| AS-H05 | FX-04/FX-05 actors change exactly one basis dimension after prior decisions. Assert old records remain exact, affected heads have no inherited decision and unaffected heads remain only when still eligible. PostgreSQL integration and current/historical views. |
| AS-H06 | FX-01/03/04/05 authorized or unqualified actors attempt the applicable gate with one mandatory fact absent. Assert no activation, receipt, final decision or equivalent unsafe effect and only permitted draft/clarification behavior. Policy, PostgreSQL and workflow route. |

| Approved policy | Proposed enforcement point |
| --- | --- |
| CL-01 | Separate tentative selection and activation. Recheck eligible brief, inputs, scope, prerequisites, criteria and authority. |
| CL-02 | Only the original still-authorized reviewer resolves their own applicable blocker. All applicable blockers must resolve. Reopen permits a new attempt and confers no approval. |
| CL-03 | Private minimized projection with exact actor/source/version lineage, assistance and distinct review status. |
| CL-04 | Scoped fictional assignment only. Prohibit self-escalation, self-review, cross-track and cross-resource review. |
| CL-05 | Changed basis requires proper affirmation and selective invalidation. Keep authorized history, current permission checks and sharing disabled. |
| CL-06 | Recheck capacity and evaluation coverage at milestones. Historical estimates remain provisional. |
| CL-07 | Versioned isolated fictional evaluator rehearsal. Signed-out access and accepted submission route remain independently pending. |

Preserve the twelve [published risk gates](plan-stage-review.md#competition-evidence-and-risk-gates).
R-C-01 and R-C-02 retain organizer and reviewer-route dependencies.
R-P-01 and R-P-02 require owner need and learning-value validation.
R-T-01 and R-T-02 drive exact state/version and recovery proofs.
R-A-01 and R-A-02 retain grounding and evaluation-quality gates.
R-S-01 and R-S-02 require scoped actor and input/privacy controls.
R-O-01 and R-O-02 remain capacity, reviewer and accessibility gates.
The six participant-supplied competition requirements and five rubric weights
retain their current verification status. [Assessment matrix](assessment-matrix.md)

## Technical source verification

The participant reports the planning chat's current web search obtained
official documentation results for the six documentation-site URLs below.
Their conclusions concern isolation, locks, explicit transaction ownership,
ORM versioning limits, session invalidation and CSRF. That search is
separate from Codex's retrieval attempts. Previous campaign/activation and
research provenance limits remain in force. [Current provenance](project-status.md#competition-source-provenance)

Codex used bounded HTTPS curl requests. Six documentation-site requests
were blocked by proxy CONNECT 403 (curl exit 56, status 000). Six separate
upstream repository sources returned HTTP 200 and were inspected.
PostgreSQL REL_18_STABLE describes Read Committed statement snapshots,
explicit locking, deadlocks and composite FKs. It cautions against
cross-row CHECK assumptions. SQLAlchemy rel_2_0 describes explicit begin
and rollback and the scope of mapper version counters during flush.
OWASP upstream guidance documents token rotation, secure cookies,
server-side expiry and synchronizer CSRF protections. These observations
support candidate design decisions. Re-check selected versions and real
environment compatibility after approval. Python 3.12.14 was available.
psql, postgres and pg_dump were absent from PATH. No PostgreSQL capability,
DDL, Docker daemon or application behavior was verified.

| Codex result | URL |
| --- | --- |
| CONNECT 403 | <https://www.postgresql.org/docs/current/transaction-iso.html> |
| CONNECT 403 | <https://www.postgresql.org/docs/current/explicit-locking.html> |
| CONNECT 403 | <https://docs.sqlalchemy.org/en/20/orm/session_transaction.html> |
| CONNECT 403 | <https://docs.sqlalchemy.org/en/20/orm/versioning.html> |
| CONNECT 403 | <https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html> |
| CONNECT 403 | <https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html> |
| HTTP 200 | <https://raw.githubusercontent.com/postgres/postgres/REL_18_STABLE/doc/src/sgml/mvcc.sgml> |
| HTTP 200 | <https://raw.githubusercontent.com/postgres/postgres/REL_18_STABLE/doc/src/sgml/ddl.sgml> |
| HTTP 200 | <https://raw.githubusercontent.com/sqlalchemy/sqlalchemy/rel_2_0/doc/build/orm/session_transaction.rst> |
| HTTP 200 | <https://raw.githubusercontent.com/sqlalchemy/sqlalchemy/rel_2_0/doc/build/orm/versioning.rst> |
| HTTP 200 | <https://raw.githubusercontent.com/OWASP/CheatSheetSeries/master/cheatsheets/Session_Management_Cheat_Sheet.md> |
| HTTP 200 | <https://raw.githubusercontent.com/OWASP/CheatSheetSeries/master/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md> |

## Complexity, capacity and DES-003 handoff

The 21-table design uses five module owners and generates evidence from
existing records. The main cost is the number of bounded lookups across
permissions, source provenance and review history, plus the workspace lock
hot spot for a very active evaluator. Scope queries before joining, use
exact-ID and parent/time indexes, and review permission/list and history
plans after real workload data exists. A stored evidence snapshot, generic
ACL graph or generalized replay infrastructure adds privacy and lifecycle
work without a Level 1 need. Confirm row counts, query plans and competing
operations later under authorized PostgreSQL proofs. No measured performance
or capacity result exists.

The historical estimates remain **54–92 developer hours** for the
deterministic demonstration and **23–40 hours** for evaluation preparation.
React/FastAPI integration and the proposed authorization, fixture isolation,
version links, concurrency and recovery proofs add engineering work.
Defer the consolidated estimate until interface and replay decisions in
DES-003. Keep optional AI, actual sharing, mentoring, real actors and
external spending separately gated. Narrow the immediate slice before
weakening a required guard.

DES-003 should specify version-aware interface preconditions, safe error
and denial shape, action-scoped replay and authorized retrieval after a lost
response, browser CSRF exchange, recovery/diagnostic conventions, and the
optional draft-only AI boundary. Decide the operation index/fingerprint
profile and lock timeout/retry budget before application implementation.
DES-004 owns detailed UI and accessibility design, and DES-005 owns the
release route and reproduce/restore rehearsal. Participant review should
settle session entry/reset policy, independent reviewer setup and lapse
behavior, conditional source-history visibility, expiry/retention window,
and compatibility/proof approvals before implementation. The store schema
and guards are proposals, with final API contracts still pending.
