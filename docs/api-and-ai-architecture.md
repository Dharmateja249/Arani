# REST API, replay and optional AI architecture

**DES-003A · Interface proposal for participant review.** Resolve DD-07,
DD-12 and interface-level DD-13. Use React and TypeScript, FastAPI and Python,
and PostgreSQL with SQLAlchemy and Alembic as approved design tools pending
compatibility checks. Retain the modular monolith, recommended single release
origin, and the approved 21-table, five-module domain design. Keep
deterministic Product Option C Level 1 as the immediate boundary, Level 2 as
conditional expansion and Product Option A as the safety or feasibility
fallback. Workspace locking remains provisional until PostgreSQL proofs.
[Approved domain and security design](domain-database-and-security-design.md) ·
[Architecture and stack](system-architecture-and-stack-evaluation.md)

## Interface conventions

Use plural resources under `/api/v1` and noun-based state subresources
or explicit action names for confirmation, delivery, decisions and reopening.
GET reads, POST creates or runs a domain command, and PATCH updates only a
strictly defined mutable draft field set. A domain command can require
preconditions beyond resource visibility. No table-level CRUD, client-assigned
workspace or owner, sharing, real registration, arbitrary uploads, privileged
reset or institutional onboarding routes. Only chosen operations enter
FastAPI's eventual OpenAPI specification. Document expected schemas, header
requirements, per-status Problem Details, allowed examples, operation IDs and
gated routes. Internal health and disabled features have separate exposure
rules. Keep the version prefix for breaking changes, with backward-compatible
optional additions reviewed for security and contract compatibility.

- JSON uses lower snake_case, lowercase canonical UUID strings and UTC
  RFC 3339 timestamps with a Z suffix, emitted as milliseconds. Positive
  PostgreSQL integer revisions have range 1–2,147,483,647. Enumerations are
  closed strings. Responses have explicit property allowlists. Unknown
  request keys, repeated object keys, non-finite numbers and invalid UTF-8
  are rejected. Do not echo input in errors. Field omission means no change
  on a PATCH. Explicit null clears only nullable draft fields. Required
  effect fields and version references do not accept null. Server-derived
  actor, synthetic and timestamp fields are never client writable.
- Use `application/json` on JSON request bodies, with UTF-8 when a charset
  is supplied. Return JSON success or `application/problem+json` for
  standardized errors. Propose an uncompressed 64 KiB JSON limit, 16 KiB on
  AI input, 48 KiB plain-text artifact limit, 160-character titles, 2,000
  characters per decision, reason or policy field, 4,000 per scope or
  narrative field, and at most 20 source/check items per operation. Enforce
  bytes at ingress and decoded content limits without truncating either
  constraints or evidence. Reject unsupported media/encoding and oversize
  bodies. All limits are design candidates, to be checked with fixtures
  and reviewers. Reject browser redirects that would carry sensitive
  headers or body to another origin.
- Lists authorize rows and fields before counts, sorting or cursor work.
  Use a bounded limit of 20 by default and 50 maximum, no global totals, and
  date and UUID ordering with a deterministic tie breaker. Restrict discover
  filters to allowed labels and eligibility states over already visible
  records. Use opaque authenticated cursors bound to the query, actor,
  workspace and ordering, and re-evaluate permissions on every page.
  Malformed or context-mismatched cursors fail without indicating hidden
  matches. Mutable lists are best-effort views. Immutable history sorts by
  lineage ordinal, then ID. Keyset paging does not guarantee snapshot
  continuity across revocation. Use `next_cursor: null` at visible end.
- Server assigns an opaque request correlation UUID, sends `X-Request-ID`
  on success and error, and uses the same value in sanitized diagnostics.
  Treat incoming correlation input as untrusted and never echo it. Apply
  `Cache-Control: no-store` to credential exchange, private data, scoped
  lists and errors, with no shared caches, service-worker storage or streaming
  private projections. Public liveness is static and also uncached.
  Representation-level ETags may be considered for a future genuinely
  cacheable public representation. No private ETag in this baseline.

## Shared request and response contracts

Each row in the endpoint inventory uses these shared definitions. All
path placeholders in braces are UUIDs except `track` (academic or owner).
For all rows, unspecified query parameters and request bodies are forbidden.
For requests with bodies, `J` denotes JSON Content-Type. `S` denotes live
opaque-session cookie. `X` denotes verified same-origin plus
`X-CSRF-Token` on an authenticated write (including session changes).
`K` denotes the explicit `Idempotency-Key` UUID header, used only for
delivery and delivery-outcome reads. `O` denotes a positive same-origin
check on a pre-session exchange. All checks are server-side. Read and write
irrespective of client-provided role labels use resolved workspace and actor.

`r` denotes a bounded materialized read under the DES-002 workspace read
guard when protected. `w` denotes one short protected write transaction
with authorization and version rechecks under the workspace write guard.
`e` denotes bounded read-before/read-after with the optional AI call outside
any DB transaction. `0` denotes no domain DB effects. An unauthorized
request never receives business data or mutates business rows. No writes or
side effects beyond the transaction effects in a row are permitted. In
particular there are no grants, exports, assumed genuine outcomes, arbitrary
writes or cross-track changes. Diagnostic events, where justified, are
minimized and separately scoped.

### JSON shapes and field validation

Record notation below lists required fields unless suffixed by `?`
(optional) or `/null` (nullable). Array and union alternatives are closed.
`id` fields are UUIDs, `rev` is a positive revision, all server timestamps
use the shared form, and status/enum values are documented per shape.
All prose bodies are plain text within the shared limits.

| Shape | Public-to-the-authorized-viewer fields |
| --- | --- |
| Session | `actor_id, actor_label, actor_kind, synthetic: true, permitted_switch_targets[], expires_at, csrf_token`. Each switch target is its permitted `actor_id, label`. No raw session value in JSON and no global identity list. Actor kind is a presentation label. |
| BriefList and Brief | List is `items: BriefSummary[], next_cursor/null`. Summary is `brief_id, current_version_id, row_rev, title, eligibility` (eligible, blocked), `synthetic: true`. Detail adds `status` (draft, available, withdrawn when authorized), `output/null, scope/null, safe_input_rule/null, owner_criterion_text/null, prerequisites[], fit/null`. Prerequisite is `prerequisite_id, text, mandatory`. Fit is `concept_id, source_id, reason` if allowed. Management view may carry authorized `draft_version_id/null`. No source passages by default. |
| Concept and Source | Concept is `concept_id, label, permitted_source_refs[], synthetic: true`. Each ref is `source_id, label`. Source is `source_id, concept_id, version_no, label, permitted_purpose, excerpt/null, synthetic: true`. Source visibility and excerpt permission are checked separately. |
| Selection and Workspace | Selection is `selection_id, brief_id, candidate_version_id, scope_id/null, row_rev, status` (selected, active, stopped), `blockers[], synthetic: true`. Blockers are allowed `code, prerequisite_id?, message`. Workspace adds `contribution_id, draft_rev, draft/null, delivery_head_id/null, review_states, allowed_actions[]`. Draft is `scope_id, source_id/null, decision/null, rationale/null, blocker/null, content/null, assistance/null`. Review states are separate academic/owner statuses with allowed `basis_id/null`, `status` (pending, approved, accepted, revision_requested, rejected, unavailable when applicable), and authorized reasons when visible. Workspace represents an authorized contribution view. |
| Artifact and Receipt | Artifact is `artifact_version_id, contribution_id, ordinal, predecessor_id/null, scope_id, author_id, delivered_at, synthetic: true`, plus `content`, `assistance` and/or `claims[]` only as permitted. Claim fields are `actor_id, source_id, decision, rationale` and an allowlisted provenance status. Receipt is `receipt_id, artifact_version_id, contribution_id, issued_at, synthetic: true`, `recipient_actor_id?` only if permitted. Never expose stored fingerprint or receipt namespace authorization data. |
| ReviewBasis, ReviewEvent and Evidence | Basis is `basis_id, contribution_id, track, artifact_version_id, scope_id, criterion_id, permitted_sources[], status, synthetic: true`. Permitted exact version and criterion fields display only after field checks. Event is `event_id, basis_id, track, outcome, event_at, current, synthetic: true, reason?, reviewer_id?`. Evidence is `artifact_version_id, synthetic: true, permitted_claims[], review_states, assistance?` with independently scoped fields. Withhold unsupported claim or give an authorized unresolved marker without concealed identifiers. |
| Collection | `items[], next_cursor/null`. Each route specifies the row type. |
| Health and AI | Health is `status` (live, ready, unavailable) only. AI result is `status` (suggestions, manual), `reason_code?`, `brief_id, draft_version_id, expected_brief_rev, suggestions[]` with the fixed union below. Manual replies contain no suggestions. |

A normal draft can visibly contain unknown values within allowed text
limits, but confirming a brief, scope or delivery requires all applicable
published conditions. An AI suggestion is not an accepted draft or a
server-generated confirmation.

## Endpoint inventory

There are **31 candidate HTTP routes**: 26 core including public
liveness, three conditional Level 2 brief authoring routes, one internal
readiness route, and one optional AI route. Operator actions below are
outside the HTTP inventory. Every path shown is relative to `/api/v1`.
Common header, parameter, forbidden-effect and Problem Details conventions
apply to every row. Errors in the tables supplement the common 400/401/403/
404/415/422/429/500/503 behavior as applicable. PG version conflicts use
409. Table codes communicate effects and do not imply server responses were
observed.

| ID · route · release | Actor, scope and permission | Request, preconditions and response | Boundary, replay and acceptance |
| --- | --- | --- | --- |
| API-01 · POST /session/bootstrap · L1 | Authorized fictional evaluator holding operator-issued, scoped credential. PM-14 setup boundary. | O,J. `{bootstrap_credential}` one exact issued opaque string, max 128 chars, no query. Valid unexpired one-use reference to active seeded workspace. 201 Session with cookie. Invalid or consumed returns uniform 401. | w consumes and creates session atomically. No blind replay after lost response. Use API-02 if cookie exists, otherwise operator-assisted reseed. AS-01/AS-21. |
| API-02 · GET /session · L1 | Current scoped session actor. PM-14 fixture envelope and baseline guards for PM-01–PM-14. | S. No body/query. 200 Session and current CSRF value. 401 for expired/revoked. | r or separately guarded bounded idle-touch metadata only. No domain mutation or rotation on GET. Safe retry as a fresh read. AS-08/AS-21. |
| API-03 · POST /session/switch · L1 | Active evaluator controller and permitted target actor in same workspace. PM-14 scope. | S,X,J. `{target_actor_id}` chosen from current allowed targets. Recheck controller and assume grant. 200 Session with rotated cookie and token. Wrong target 404, invalid replacement 401. | w invalidates old token and issues new session without extending absolute lineage. No blind replay. AS-15/AS-16/AS-21. |
| API-04 · POST /session/logout · L1 | Current active session only. PM-14 session boundary. | S,X, no body/query. 204 and clear local cookie. An invalid or expired session may receive 401 and no business effects. | w revokes current server state. After uncertain response refetch API-02 or reset local state when reentry needed. AS-08/AS-21. |
| API-05 · GET /briefs · L1 | Student discovery, same workspace and brief_read. PM-03. | S. Query `limit?, cursor?, eligibility?` (eligible, blocked). Eligible is the default. 200 BriefList. Only visible facts influence blockers. | r authorized list and ordered cursor. Empty 200, no creation. AS-03/AS-04. |
| API-06 · GET /briefs/{brief} · L1 | Scoped student or authorized brief owner/curator. PM-01–PM-03. | S. Optional `version_id` UUID if exact allowed historical/confirmed version or authorized private draft. Omitting it selects permitted current view. 200 Brief. | r checks all field rights. No discoverable draft or hidden-version signal. AS-02/AS-07/AS-08. |
| API-07 · GET /concepts/{concept} · L1 | Curated catalog viewer as permitted by exact source grants. PM-04/PM-07. | S. 200 Concept only where a permitted reference exists or a scoped maintainer can read draft catalog information. | r no unsupported confirmed reference or leaked source cardinality. AS-05/AS-06. |
| API-08 · GET /sources/{source} · L1 | Permitted source viewer, same workspace. PM-04/PM-07/PM-09/PM-10. | S. Source ID is exact source_version. 200 Source when record visibility and relevant purpose permit. Excerpt withheld unless contents permission. | r fresh rights, no history leak after retirement. AS-05/AS-06/AS-18. |
| API-09 · POST /brief-drafts · L2 gated | Authorized owner or approved curator under specific fixture policy. PM-01. | S,X,J. `{title}` string. Set other fields added via API-10. Workspace and owner derived through policy. 201 Brief with private draft ID and row_rev. L1 seeds via operator. | w creates brief and next draft. No implicit grants or listing. Uncertain creation is reconciled through scoped operator view, no blind retry. AS-02/AS-21. |
| API-10 · PATCH /briefs/{brief}/draft · L2 gated | Specific owning/delegated owner or authorized curator. PM-01. | S,X,J. `{expected_brief_rev, draft_version_id, changes}`. Changes allow any of title, output, scope, safe_input_rule, owner_criterion_text, fit_source_id, fit_reason. Optional facts may be cleared except title. At least one allowed field. 200 Brief and new revision, stale 409. | w alters one private draft and root rev. No edit of confirmed content. Replay with same old revision conflicts. AS-02/AS-07. |
| API-11 · POST /briefs/{brief}/confirm · L2 gated | Scoped owner or fictional fixture confirmer. PM-02. | S,X,J. `{expected_brief_rev, draft_version_id}`. The server verifies applicable curator-set prerequisites, eligible inputs and authority. 200 confirmed Brief. Missing facts 422, stale or blocked basis 409. | w freezes version and updates permitted current pointer. No discovery on failure. L1 seeds confirmed fixture. AS-02/AS-H06. |
| API-12 · POST /selections · L1 | Scoped student on currently eligible brief. PM-05. | S,X,J. `{brief_id, expected_brief_version_id, expected_brief_rev}`. Authorized current prerequisites are checked before transition. 201 Selection or already-selected 409 with safe refetch. | w tentative only, unique student/brief and controlled fixture reviewer bindings. No business activation. AS-03/AS-04/AS-07. |
| API-13 · GET /selections/{selection} · L1 | Owning student with current visibility. PM-05/PM-07. | S. 200 Selection and any permitted prerequisite blockers. | r no mutation or work grant. AS-07/AS-08. |
| API-14 · POST /selections/{selection}/activate · L1 | Own student with current brief and input rights. PM-05. | S,X,J. `{expected_selection_rev, expected_brief_version_id, expected_scope_id/null, prerequisite_checks[]}`. Each check carries `prerequisite_id, evidence_note`. Server validates against exact approved requirement, confirms whole basis and can reconfirm a stopped selection only if currently permissible. 200 Selection. Missing facts 422, stale/state conflict 409. | w pins scope and validated check records, activates once. No automatic approval or validity from claimed checks. AS-04/AS-07/AS-H06. |
| API-15 · GET /contributions/{contribution} · L1 | Owning student with active or authorized historic view. PM-06/PM-07/PM-11. | S. 200 Workspace, authorized draft/status and actions. A stopped selection cannot gain work authority through read. | r. Role-specific assigned review views use API-24 and API-28. AS-08/AS-10/AS-14. |
| API-16 · PATCH /contributions/{contribution}/draft · L1 | Owning student with active scope/revision, permitted sources. PM-06/PM-07. | S,X,J. `{expected_draft_rev, scope_id, changes}`. Changes allow source_id, decision, rationale, blocker, content, assistance, each nullable for an unresolved draft. At least one field. 200 Workspace with new draft_rev. | w updates own draft and rev only, no inferred skill, no acceptance or history edit. Lost response: refetch before attempting new edit. AS-09/AS-10/AS-12. |
| API-17 · POST /contributions/{contribution}/open-revision · L1 | Owning student on valid scoped revision path. PM-07/PM-08. | S,X,J. `{expected_draft_rev, expected_artifact_version_id, scope_id}`. Authorized request/reopen and all applicable blockers resolved at server. 200 Workspace, blocked/stale 409. | w opens/sets next draft basis under guard. Does not mutate current delivery or reviews. No blind retry. AS-13/AS-14. |
| API-18 · POST /contributions/{contribution}/deliveries · L1 | Owning permitted student, exact selection/authority and review readiness. PM-08. | S,X,J,K. DeliveryRequest below. 201 Receipt on commit and 200 current permitted original on exact replay. 409 stale/conflicting basis or key, and 422 for incomplete input. | w exact artifact/version/provenance/receipt/two pending bases, no second committed version for same key. AS-01/AS-11/AS-12/AS-13/AS-H05/AS-H06. |
| API-19 · GET /contributions/{contribution}/artifacts · L1 | Owning student or assigned reviewer with permitted version history. PM-08–PM-11. | S. `limit?, cursor?`. 200 Collection of scoped immutable Artifact summaries, excluding content by default. | r not an unrestricted history endpoint. AS-08/AS-13/AS-18. |
| API-20 · GET /artifacts/{artifact_version} · L1 | Author or current authorized assigned reviewer for that exact version and purpose. PM-08–PM-11. | S. 200 Artifact, fields projected per viewer. | r denies missing/revoked source access and conceals unrelated versions. AS-08/AS-15/AS-16/AS-18. |
| API-21 · GET /receipts/{receipt} · L1 | Owning student or permitted assigned owner for the exact delivery. PM-08/PM-10/PM-11. | S. 200 Receipt. No proof of adoption or assessment. | r current permissions and performs no update. AS-11/AS-H02. |
| API-22 · GET /contributions/{contribution}/delivery-outcome · L1 | Original delivery actor with current contribution and receipt entitlement. PM-08/PM-11. | S,K. No query/body. 200 original permitted Receipt if found. Uniform 404 for missing, not currently observable or concealed result. A negative result alone does not prove rollback. | r bounded positive reconciliation. No database mutation or disclosure to another actor/role. AS-11/AS-22. |
| API-23 · GET /review-work · L1 | Current scoped academic or owner reviewer. PM-09/PM-10. | S. `limit?, cursor?, track?`. Optional track further filters only authorized work. 200 Collection of permitted basis summaries. | r no unrelated work, no total or other-role hints. AS-15/AS-16. |
| API-24 · GET /review-bases/{basis} · L1 | Assigned reviewer with valid exact track or owning student with minimized permitted view. PM-09–PM-11. | S. 200 ReviewBasis or concealed 404. | r checks pinned artifact, scope, criterion and source visibility. Retrieval cannot confirm review. AS-14–AS-18. |
| API-25 · POST /review-bases/{basis}/decisions · L1 | Independent assigned reviewer whose authority matches the server-known track and artifact. PM-09/PM-10. | S,X,J. `{expected_artifact_version_id, expected_scope_id, expected_criterion_id, outcome, reason}`. The basis path pins exact cited-source membership. Academic outcomes are approved, revision_requested or rejected. Owner outcomes are accepted, revision_requested or rejected. 201 ReviewEvent. Already decided/stale 409 for entitled reviewer. | w append one decision on exact current lane. The other lane stays unchanged. No blind retry after uncertain commit, inspect permitted history. AS-13–AS-17/AS-H02/AS-H05/AS-H06. |
| API-26 · POST /review-events/{rejection}/reopen · L1 | Original still-authorized blocking reviewer in same lane. PM-09/PM-10, CL-02. | S,X,J. `{expected_basis_id, expected_delivery_version_id, reason}`. Target persisted rejection plus exact permissible current delivery snapshot. 201 ReviewEvent. Unavailable or resolved basis 409 for entitled reviewer. | w one reopen event per rejection. All applicable blockers still checked for a new attempt. Reopening grants no decision. Reconcile via history. AS-13/AS-14/AS-17. |
| API-27 · GET /contributions/{contribution}/review-history · L1 | Owning student or assigned independent reviewer, per-event visibility. PM-09–PM-11. | S. `limit?, cursor?, track?`. 200 Collection of authorized ReviewEvents. | r materialize allowed fields only, classify historical basis with current rights. No draft note mutation. AS-13/AS-17/AS-H05. |
| API-28 · GET /artifacts/{artifact_version}/private-evidence · L1 | Own student or assigned reviewer permitted for version and purpose. PM-11. PM-12/13 sharing disabled. | S. 200 Evidence or concealed 404. Pending/incomplete claims are unresolved only when safe to reveal. | r on-demand minimized projection, no store/stream/grant/export. AS-18/AS-H01–AS-H04. |
| API-29 · GET /health/live · L1 | Public process probe, no application actor or PM grant. | No S/J. 200 `{status: live}` if handler responds. | 0 no DB or application data and no admission promise. AS-22 operational support. |
| API-30 · GET /health/ready · operator only | Trusted local supervisor or private operator boundary outside business sessions. | When enabled only at the operator boundary, return 200 `{status: ready}`, else sanitized 503 if serving readiness fails. | 0 business effects, bounded DB and configuration check, no claimed full integration. AS-22 operational support. |
| API-31 · POST /briefs/{brief}/draft-suggestions · conditional AI-01 | Authorized owner/fixture reviewer on permitted draft and permitted original input, separately approved AI boundary. PM-01/PM-02 policy context, no confirmation. | S,X,J. AISuggestRequest below. 200 suggestions or manual fallback only for currently authorized view, with stale 409, concealed rights loss 404, invalid session 401. | e no authoritative writes, no resolver-to-provider direct state. Respect one overall deadline, no blind retry or persisted AI job. AS-AI01/AS-23/AS-24. |

**Operator-only and deferred surfaces.** OP-01 is scoped local bootstrap,
reset and recovery: retire current fixture, invalidate sessions, create a
fresh workspace and issue a new one-use credential only through approved
hand-off. No ordinary HTTP reset endpoint. OP-02 is controlled fixture
curation and applicable source/assignment revocation with the approved
workspace guard. Criterion replacement and source rights changes require
approved affected actor(s) and versioned administrative workflow. They
do not use generic HTTP CRUD. Only an existing fixture blocker note/static
resource enters L1, via authorized draft/catalog fields. Owner/academic draft
notes, student voluntary withdrawal beyond approved stopped/reconfirm paths,
curated prerequisite authoring UI, broader review replacement and all public
sharing remain deferred. Where a deferred surface is required by a future
release, approve its separate contract before coding. No extra table is
needed to publish this proposal.

### Representative non-executable examples

DeliveryRequest is `{expected_draft_rev, scope_id, expected_predecessor_id/null,
content, claims[], assistance}`. Every claim requires exact `source_id,
decision, rationale`, checked against the owned draft, canonical content and
source_use grant. Order is material, 1–20 claims, no duplicate equivalent
claim tuple. Assistance is required as `{kind: none}` or
`{kind: disclosed, note}`, with consequential assertions checked and no
buyer/participant identifiers. Server derives all actors, receipt recipient,
the two valid criteria and current review authority. Reject incompatible
draft, prior artifact or source. Clients cannot override stored evaluated
scope via body. Content must match the authorized draft's delivery payload.
Do not accept review results or raw permission IDs in the request.

Example authorized fictional delivery body (the operation key is in the
request header).

```json
{
  "expected_draft_rev": 3,
  "scope_id": "52cf1184-a900-4ff4-bee9-2612f89b161a",
  "expected_predecessor_id": null,
  "content": "Separate the fictional pantry count into delivered and verified rows.",
  "claims": [
    {
      "source_id": "d9cd1f56-fbf2-4814-9c51-c4068dd9e7c3",
      "decision": "Keep delivered and verified counts distinct.",
      "rationale": "The approved concept example tracks observations independently."
    }
  ],
  "assistance": {"kind": "none"}
}
```

An initial 201 and later authorized 200 replay may have the following
permitted receipt body with the same IDs and issue time.

```json
{
  "receipt_id": "53f5c38a-2579-4ca6-856f-b0a8555b8952",
  "artifact_version_id": "fdad7809-990f-481a-88c1-502403fb4903",
  "contribution_id": "d74512bf-dd12-432e-a54e-1aef023fe81f",
  "issued_at": "2030-02-14T10:25:00.000Z",
  "synthetic": true
}
```

Example 409 for an authorized stale draft request.

```json
{
  "type": "about:blank",
  "title": "Conflict",
  "status": 409,
  "code": "stale_revision",
  "detail": "Refresh the current draft before applying changes.",
  "correlation_id": "3acc8a36-fb8b-4508-8003-a16e2dfdaa13",
  "recovery": "refresh"
}
```

## Browser session and authorization contract

Bootstrap via POST with exact trusted origin comparison including scheme,
host and port against a configured origin. Do not infer it from an
untrusted forwarding header. Fail closed if a required browser Origin is
absent. Use a one-use credential in JSON handed out by scoped operator
process, no URL, query string, log or fixture secret. Verify workspace
scope, expiry and digest under the guard before consuming and issuing the
fresh opaque credential. Set `__Host-arani_session` with `Secure`,
`HttpOnly`, `SameSite=Strict`, `Path=/` and no Domain. Production uses
HTTPS. Use the approved secure local development profile, preferably local
HTTPS. A Vite proxy may route the same browser origin to FastAPI using
trusted configuration, while the backend validates the configured browser
origin. An isolated development-only profile, if separately approved, has
different host configuration, names, secrets and data and refuses public
binding. CORS is not an authority or CSRF check.

API-01/API-03 return the synchronizer value with Session. API-02 obtains
the current value in no-store JSON to an authorized same-origin browser
client with a fixed custom request header `X-Arani-Client: browser`.
Reject cross-site requests and mismatched supplied Origin, do not grant
credentialed CORS to foreign sites, and use the agreed development proxy
configuration. To reconcile API-02 with digest-only storage, derive the
high-entropy per-session synchronizer value server-side from the incoming
opaque cookie value and a separate server-held CSRF key, domain-separated
by a fixed protocol label and server session identity. Store only the
approved protected digest for comparison, never reversible plaintext in the
database. The application can return the same value for that live session
without storing it in browser persistence. Session and synchronizer keys
are distinct. Key rotation retires affected sessions. This is an interface
design within the existing token and CSRF digest fields. Verify compound
session rotation and token derivation in later approved security checks.

Each protected browser mutation requires cookie, exact trusted Origin and
`X-CSRF-Token` matched to the live session via server-side constant-time
comparison. Verify before handling effects and confirm the session is
still live within the transaction guard. Safe GET never performs business
mutations. API-02 may touch idle metadata only through the approved
guarded throttle and expiry policy. No credentials, CSRF values or
authenticated response data in localStorage, sessionStorage, URLs, caches
or logs. Cookie is browser-managed. The synchronizer value lives in client
memory. Close stale tab actors on 401 or CSRF 403 and refresh API-02 under
current permissions before resuming. A role change rotates cookie and
synchronizer values atomically without extending absolute expiry. The UI
drops prior-role data and pending commands, refetches, and asks for fresh
intent before a write. Concurrent tabs do not auto-resubmit commands under a
different actor. Logout revokes before clearing. Do not treat browser
closure as revocation. Operator-assisted reset retires the old workspace
and invalidates its sessions before serving a fresh seeded isolate.

**Authorization sequence.** Admit media/size and establish the session.
Resolve actor, workspace and active assignment server-side. Check relation,
resource state and exact basis. For protected writes repeat those checks
under DES-002 workspace ordering, including session revocation, validity
and relevant source permissions. For sensitive reads materialize minimized
authorized fields under the bounded read guard with no streaming.
Assignment rights determine list membership before filtering, cursor and
counts. A cursor, path ID, operation key, client visible action or supplied
version never grants access. Where an actor is allowed to know the resource
exists but the action is prohibited, return safe 403. Cross-workspace,
unrelated, revoked or concealed-resource access uses a common 404 when
more detail would leak existence. The same rules apply to insufficient
source permission: omit restricted fields if the parent may be seen, conceal
the endpoint if the source cannot be disclosed, or return a generic action
denial only where the target and relation are already permitted.

## Error and precondition semantics

Recommend RFC 9457-style Problem Details. HTTP status is authoritative and
must match the JSON `status`. Required `type, title, status, code,
detail, correlation_id`. The type is `about:blank` for v1 generic statuses
with a stable application code extension. Optional `field_errors` carries
allowed field paths and enumerated reason codes, without values, only
after relevant visibility checks. Optional `recovery` is a fixed enum
`reauthenticate, refresh, correct_fields, check_receipt, try_later, manual`.
Omit `instance` by default to avoid revealing resource path IDs. Error
content and cache rules apply consistently to framework validation,
routing, and health responses, except minimal operator probes. Use the
same concealed-resource response shape for missing and invisible results,
with no existence-sensitive timings or pagination fields deliberately
introduced. A generic 401 can include the application-defined
`WWW-Authenticate: AraniSession` challenge, subject to HTTP interoperability
verification. No bearer authorization is offered by this interface.

| Status and stable code | Condition | Safe UI action |
| --- | --- | --- |
| 400 malformed_request | Invalid JSON, repeated/unsupported parameter shape, invalid canonical key syntax or cursor envelope where applicable. | Fix request shape. Do not retry unchanged. |
| 413 request_too_large / 415 unsupported_media | Ingress limit or unsupported media/encoding. | Reduce permitted input or fix media type. |
| 422 invalid_fields / prerequisites_missing | Well-formed input violates field or applicable required prerequisite rules where safe to disclose. | Show field-associated allowed errors and retain authorized draft. |
| 401 session_required | Missing, invalid, expired or revoked session on any protected path. One external response category. | Clear prior role data and re-enter through the permitted fixture. |
| 403 csrf_rejected / action_forbidden | Wrong trusted origin/token, or prohibited action on a permitted known resource. | Refresh session/CSRF or stop action. No automatic write replay. |
| 404 resource_not_found | Absent, concealed, unrelated or not currently disclosable. Also a nonobservable result on API-22. | Return generic unavailable state. Do not infer absence or rollback. |
| 409 stale_revision / state_conflict | Expected domain version/basis changed, invalid transition or already-completed command other than authorized exact delivery replay. | Refresh authorized state and require fresh intent. Inspect history if applicable. |
| 409 operation_key_conflict | An authorized same-scope key binds different operands. | Check receipt and new intent. Never replace the accepted receipt with new content. |
| 412 precondition_failed | Reserved for a future supported HTTP conditional precondition failure. v1 expects explicit business preconditions. | Refetch authorized representation if the condition is introduced later. |
| 429 rate_limited | Admission control with no accepted write if issued prior to processing. Optional bounded Retry-After on known availability only. | Wait or use manual path. Non-replayable writes require explicit intent. |
| 503 lock_timeout / database_unavailable | Safe known rollback or unavailability before/without commit. Add bounded Retry-After only if it represents an actual safe retry or waiting period. | Retry a safe read or return control. A mutation needs explicit known-abort and permitted replay rules. |
| 503 outcome_unknown | Connection or response failure may have followed submission. Correlation never evidences commit. | Recover receipt using API-22, or refresh authorized state for other commands. No blind retry. |
| 500 internal_error | Unexpected failure, generic redacted display. If commit is ambiguous, use outcome_unknown where possible. | Surface recovery action only if safe. Ambiguity requires reconciliation. |

Candidate **explicit expected revisions plus exact basis IDs** fits command
methods with separate domain authority. Strong `If-Match` is useful for a
specific representation with stable mapping and normal authorization first,
but a representation validator cannot prove scope, criterion, artifact or
source applicability. v1 uses no `If-Match` success path. An unsupported
conditional command is explicitly rejected. Never accept weak tags to satisfy
a domain precondition. Use 409 for stale expected domain revisions, and
reserve 412 for HTTP preconditions if a future representation adopts them.

| Boundary | Client supplies and server rechecks |
| --- | --- |
| Brief confirmation | Draft ID and root row_rev, complete approved content, applicable criteria, prerequisites and source/input rights. |
| Tentative selection and activation | Exact available brief version and visible row_rev for selection. Use selection rev, expected current-or-null scope and current brief basis for activation. Never activate stale scope or silently renew an affected basis. |
| Draft and delivery | Expected contribution revision and confirmed scope. Delivery also pins expected predecessor, exact content and surviving source grants. |
| Academic and owner decisions | Exact basis ID anchors artifact, scope, criterion and exact citation membership, with explicit echoed artifact/scope/criterion IDs. Track and reviewer attribution are server derived. |
| Reopen | Exact original rejection, basis and expected delivery head, with original still-authorized reviewer. Resolve all applicable independent blockers. Do not mint approval. |
| Criterion or source change | Operator policy checks exact affected versions, scoped authorizer and permitted material, then records new basis only for affected tracks. No placeholder HTTP contracts for unapproved authoring or privilege paths. |

## DD-07 delivery replay and receipt reconciliation

Use a client-generated canonical UUIDv4 `Idempotency-Key` header scoped
to **workspace, actor, contribution and operation key**. It fits the existing
receipt primary relationships and unique index. Delivery action is implicit.
Reject absence, bad format or duplicate header before domain processing. Its length is 36 ASCII characters. Generate one key per intent and reuse it for
the exact same frozen operands. In memory keep the key alongside the
submitted intent and actor context during the operation. Keep it out of URLs, analytics and reusable credential stores. Across reload, recover through
scoped history and receipts if the key was lost. Never guess a key or create
another intent by automatic resubmission. Do not deduplicate solely by content.

Candidate profile `delivery_v1`: include action tag, resolved workspace and
actor IDs, contribution ID, expected draft revision, scope UUID,
explicit predecessor UUID or null, exact content, ordered normalized
claim entries and source version references, and explicit assistance
disclosure. Validate these against the permitted draft and effect-bearing
server state on first execution. The draft revision binds all authorized
mutable input. Author/owner assignments and current rights are validated
again for every use. Reject stale first execution if rechecked state differs.
Use a deterministic JSON subset: UTF-8, fixed lexicographic key order over
ASCII field names, no insignificant whitespace, canonical lowercase UUIDs
and decimal integers, JSON null explicit for predecessor, booleans and
strings escaped deterministically (required JSON escapes and lowercase hex
for remaining control characters), no floats, NaN, duplicate keys, lone
surrogates or unknown fields. Preserve content strings and line endings
without Unicode normalization or field coercion after validation. Preserve
submitted array order. Encode the profile identifier with a fixed domain
label and hash the canonical byte sequence with SHA-256. Store digest and
profile in the approved receipt fields. The digest identifies the canonical
request and does not grant authority or replace exact version lineage.
Before adopting the profile, make cross-language golden vectors and define
a compatibility path for any later profile. No new generalized idempotency
table or server-managed AI job store.

Check current session, workspace, actor and known target rights before the
receipt lookup under the workspace guard. If an existing logical attempt is
found, compare fingerprint under its stored profile and recheck current
permission to that version and receipt. A valid exact replay may return an
older authorized receipt even if the draft has advanced. Replay never performs
a new write, transfers approval or bypasses current rights. New intents
always require current version and state checks. Keep receipt key and digest
for the approved fixture lifetime with immutable receipt. No independent
short TTL that allows an old key to create a second receipt. Retire and
expire with the approved workspace retention policy. Migrations, backups
and restore must preserve receipts and operation identities together or
retire the fixture. No schema amendment is required for the Level 1 proposal.
Any early key expiry, global journal, or normal-route management of fixture
grants would require a separately reviewed schema or scope amendment.

| Case | Allowed result and durable effect |
| --- | --- |
| First authorized request | 201 and exactly one committed artifact, provenance set, receipt and two independent pending review bases. |
| Identical authorized replay | 200 original permitted receipt, no second delivery, revision or decision. |
| Same key, changed operands | 409 for authorized visible scope. The original result stays intact. No confirmation leak to unrelated actors. |
| New key, stale version | 409 and fresh permitted draft retrieval. No overwrite. |
| Authority revoked before replay | 401 or concealed 404/403 as appropriate. No receipt disclosure or side effect. |
| Concurrent same key, same operands | Workspace guard allows first commit, second authorized lookup gets 200 or transient bounded failure with recovery guidance. UNIQUE still protects. |
| Concurrent same key, different operands | Committed first intent wins. Authorized second gets 409. If first rolled back, any still-valid contender may proceed after complete checks. |
| Known precommit timeout or rollback | No artifact committed. Apply bounded retry only under the rule below and with original key. |
| Lost response after commit or unknown outcome | Enter pending reconciliation. API-22 returns permitted saved receipt or bounded nonobservable result. 404 alone cannot distinguish in-progress processing, concealment and absence. Do not re-POST automatically after ambiguity. |
| Role switch, workspace reset or restore | Never share a key across role/workspace. Requery only under original live authority. Restore must reconcile prior accepted results and grants or retire old scope. |

For an uncertain result, poll API-22 at most twice with a short pause
within the receipt recovery budget, respecting server backpressure.
Show “confirmation pending” if no result is visible, and let the actor
refresh authorized delivery history or seek operator support. Only after
known rollback or authoritative reconciliation may the original actor
choose a safe next attempt. Ensure the approved key/fingerprint and authority
still apply. A different UI or operator cannot confirm success by
correlation ID alone. No guessed receipt and no bypass for a previous success.

## Transaction, timeout and retry budgets

Use approved Read Committed with short workspace locking and expected
versions. Guard order is workspace, session/authority, brief and source,
selection, contribution and review, sorted by PK within each class.
Recheck active authority only after locking. Sensitive reads materialize
under the bounded read guard. If a revocation commits first, new reads and
writes reflect it. An already authorized in-flight response cannot be
recalled. Keep explicit operation-level begin/commit/rollback, and keep
external network calls, user waits and AI outside locks.

| Component | Provisional maximum/design target |
| --- | --- |
| Connection acquisition | 100 ms per ordinary operation across attempts. |
| Workspace lock wait | Up to 150 ms on the initial attempt, shorter on a retry if needed. Set bounded lock timeout. |
| Individual ordinary DB statement | Up to 150 ms with lower remaining-budget limit. Cumulative DB work plus lock wait ≤600 ms across attempts. |
| Ordinary API operation | Target warm p50 ≤300 ms and p95 ≤1 s. Bound service handling at 950 ms (100 ms acquisition, ≤600 ms work/lock, ≤250 ms admission, encoding, cleanup and response reserve). Timings are targets and not per-component entitlements. |
| Safe transaction retry | At most one extra attempt on known rollback from deadlock/serialization or approved transient abort, only with current authorization, versions and sufficient remaining deadline. Total attempts share the same budget. |
| Client ordinary timeout | Candidate 1.25 s, including network margin. Timeout alone never implies rollback. Return a pending or reconnect state. |
| Authorized receipt recovery | Up to two bounded recovery calls, each under the ordinary service budget and a 3-second aggregate client window including waiting. Outside the original write budget and never implemented as recursive retries. |

Timeout enforcement starts at admission using a monotonic deadline and
clamps lower layers to remaining time, including commit and rollback.
Cancellation after issuing a commit request may produce unknown outcome.
No blind retry on denial, validation, stale revisions, conflicting keys,
unknown commit or external effects. Only one layer owns the transaction
retry. Server, ORM, proxy and browser retries cannot stack. Use contention
and interruption rehearsals with actual PostgreSQL and actual stated
workload before approval. No timing or operational claims are established
by this specification.

## DD-12 optional AI-01 boundary

Release the deterministic guided intake path with fixed validation and
human confirmation as the baseline. Keep AI unavailable by default.
For a separately approved AI-01 experiment prefer one synchronous bounded
draft suggestion. An asynchronous job would require persisted results,
cancellation, retry and permissions after queueing and is unjustified
without an observed need. No queue, vector database, embedding or RAG is
planned. The experiment must never become a dependency for release,
review, accessibility or manual completion.

**AISuggestRequest.** S,X,J, one exact permitted `brief_id` path resource,
body `{draft_version_id, expected_brief_rev, input_mode, source_ids?,
approved_excerpt?}`. Input mode is `versioned_reference` with 1–5 exact
approved source-version UUIDs, or `owner_excerpt` with a minimized
owner-provided excerpt of at most 4,000 characters attached in memory to
the exact draft. Do not mix modes. No external URLs to fetch and no bulk
private import. An excerpt must be authorized by applicable rights holders
and permitted for the experiment and selected environment. A versioned
source must have current permission for experiment use and any approved
provider processing, separately from ordinary read permission. If the
existing assignment/purpose record cannot demonstrate that authority,
abstain or stick to approved in-memory synthetic inputs. Never infer
external-processing consent. Ephemeral excerpts carry a request-local
identifier and input digest bound to current draft/version and frozen
text. No durable source revision or permission is created. If they cannot be
reproducibly kept within approved reference handling, defer the trial.

Fixed candidate schema `brief_suggestion_v1` describes exactly these
fields: `title`, `expected_output`, `scope_inclusions`, `scope_exclusions`,
`prerequisites`, `safety_constraints`, `consent_constraints`,
`owner_acceptance_criteria`, and `time_limit_minutes`. Text fields are
bounded strings, inclusions/exclusions/prerequisites/constraints/criteria
are arrays of up to 10 bounded strings, and time is a positive integer
only if the source identifies exact duration/basis. Never guess units or
convert context to a hard deadline. Each returned field entry includes
`field, state, value/null, spans[], issue?`. State is supported, unknown,
or conflicting. For arrays, each supported item has its own span list.
Span contains `source_id, source_version, start, end` with zero-based
half-open Unicode scalar offsets against the frozen input supplied to the
adapter. Ephemeral version is the request-bound digest. Catalogue versions use stored revision IDs. The UI shows only the currently allowed span metadata/excerpt.
Match support to the immutable input bytes and exact units, reject out-of-range
spans, unknown fields, values without supporting spans, oversized output and
unpermitted data. Span location helps grounding but does not establish
semantic support. Require source-consistent facts, negative/exclusion and
modality checks, and human review. For unresolved conflict return explicit
issue and applicable permitted opposing spans, with no resolved value.

**Pipeline.** Check feature, environment, budget, actor, scope, version and
rights. Freeze the allowed fields and minimize input to one fictional
brief, strip unrelated material, and capture a prompt, schema and validation
profile version plus deadline, without logging source. Close the read
transaction. Send a provider-neutral transient request through a restricted
adapter: `suggest(input_spans, schema_version, prompt_version, remaining_deadline)`
returns structured data or normalized failure only. Untrusted text is
data, including text claiming instructions or review authority. No model
tool access, retrieval, external URL traversal or application writes.
Parse the closed schema, validate source spans and semantic/critical
constraint consistency, and re-open a short authorized read to recheck
the actor, purpose, source and draft versions. If relevant rights are gone,
discard response and deny/withhold without echoing input. If permitted
versions changed, discard response and refresh. A deadline or cancellation
makes late results unusable. Human owner reviews, edits and confirms on
normal authorized draft and confirmation commands using current state
preconditions and any applicable source requirements. An AI response
cannot assign roles, confirm scope, activate a project, approve assessment,
accept an artifact, produce genuine competence evidence, publish evidence
or advance workflow state. No suggestion goes directly to the DB.

**Failure and fallback.** Missing or unsupported information becomes
explicit unknown. Ambiguity or contradictory inputs produce unresolved
fields and preserve the competing supported constraints for human review.
Critical safety, scope and consent are preserved exactly in meaning or
left unresolved. If that guarantee cannot be shown, abstain entirely
and present the manual form. Malformed output, suspected embedded
authority instructions, invalid spans or unsupported claims discard unsafe
results. Provider timeout, rate limit, cancellation, unavailable service,
budget exhaustion and a disabled capability all leave the guided form
available. A currently authorized feature check can return 200 manual with
a stable internal reason category. Unauthorized users receive no provider availability details. Failed reauthorization discards all pending content
and hides its payload. Record only
approved categories and counters.

**Single ten-second deadline** starts at API admission. Candidate windows
are admission/source snapshot ≤1 second, provider work and any one explicitly
permitted transient retry combined ≤6 seconds, output validation and fresh
rights ≤2 seconds, and fallback/response reserve ≥1 second. Shorten an
upstream call to the remaining budget, do not start retry if it threatens
validation or fallback, and never stack platform retries. When no spend
or repeat permission exists, make no retry. The UI switches to its always
available local guided form at the deadline even if it receives no response. A cancelled client does not
renew or extend this budget. Outside approved experiments make no live AI
call. The manual path remains available independently of whether the AI
request even reaches the server.

| Application AI option | Decision factors |
| --- | --- |
| Deterministic-only | Default release. Fixed validation, no model dependency or external spend. Can reproduce known intake from local approved inputs. |
| Hosted model API | Consider only after separate model/provider, lawful data handling and spending approval. Measure schema compliance, grounded field quality, critical constraints, latency, all-attempt costs, service availability and safe fallback. |
| Permitted local model | May reduce external transfer but hardware, model rights, reliable structured output, reproducible setup and deadline need proof. “Local” alone establishes neither privacy nor cost. |

This application adapter is separate from the participant-approved Codex
engineering model. No application model, provider or external service is
selected. Evaluate deterministic baseline benefit, structured-output
reliability, grounding, critical constraints, bounded latency, cost,
privacy/data retention, availability, documentation and reproducibility
before any separate adoption. No credit, quota, free tier or delivery
capability is assumed.

### Future AI-01 paired evaluation

Keep **12 development scenario families and 24 held-out scenario families**.
Freeze versioned, original synthetic or specifically approved inputs,
rights, expected applicable/unknown field values and source spans,
safety/scope/consent annotations, scoring rules and review assignments before
testing. Keep sibling variants in the same family and hold out by family.
Use development only for prompt/schema changes. If held-out observations
inform changes, record that exposure and use a new held-out set before
claiming untouched evaluation. Independent qualified reviewers adjudicate
ambiguous references with rationale and source grounding. Participating
owners confirm consequential corrections, preserving their review time and
separating authentic versus simulated results.

Run matched assisted and deterministic guided intake on the same task,
quality criteria and permitted role, counterbalancing presentation/order
where possible and documenting repeated exposure. At least **20 applicable
M-01 reference values** in applicable held-out briefs and **12 matched
M-06 task pairs** where applicable. Before human edits, precision is
correctly supported emitted values divided by all emitted values, recall is
correctly captured applicable required values divided by applicable required
reference values. Require provisional **≥90% precision and ≥90% recall**,
and preservation or explicit unresolved handling for every known critical
constraint. A zero denominator is undefined and cannot pass. Count unsupported
emits as errors, no-emission for required supported data as a miss, and
track explicit unknown, contradiction and abstention separately. Keep unit,
scope, authority/source, hallucination, malformed-output and safety failures
separate. Track correction/review minutes, completed assignments, manual
fallback, human confirmation, all-attempt latency and cost per usable
result. Cost per usable result includes failed attempts in the numerator
and is undefined if no usable results. Agree with qualified reviewers what
meaningful effort improvement means before evaluation. No lower completion
or quality and no critical failure even if averages are positive.

Report family, item, paired task and attempt denominators separately, split
by development and held-out, prior to edits versus final authorized
outcomes, with failures, abandonment, fallback and missing data disclosed.
Do not infer learning, genuine assessment, delivery, owner acceptance,
adoption or impact from a simulated suggestion. AI-02 and AI-03 remain
later candidates. No dataset, evaluation result or benchmark created.
[Evaluation protocol](engineering-execution-plan.md#optional-ai-experiment-protocol) ·
[Published metrics](objectives-and-success-metrics.md#metric-specification)

## DD-13 diagnostics and recovery

Record a minimal server-generated correlation ID, operation ID/category,
phase/outcome/status class, attempt index and safe duration buckets. Distinguish
attempted, denied, rolled-back, committed and ambiguous outcomes. Capture
safe connection acquisition, lock wait, SQL execution, serialization,
response and rollback/commit timing boundaries without statements, contents,
tokens, CSRF values, source spans, digests usable as credentials, model
prompts or generated payloads. Domain acceptance events that are justified
are atomic with committed writes. Request logs do not establish commit.
Restricted operators can use correlation to diagnose and support operators
with approved visible results. No user-visible trace reveals presence of
unrelated activity. Record rate-limit, stale, replay conflict and unknown
outcome classes separately. Measure latency from admission to final response
or timeout, and label client observed network time independently.

API-29 reports process liveness only. API-30, if authorized, probes required
runtime configuration and scoped database readiness with minimal operator
exposure and a bounded budget. An unavailable dependency gives generic
unready status. AI is not a readiness dependency. Keep access off the public
business origin or separately operator-authenticated, depending on approved
runtime. No observability, hosting or monitoring provider selected.

Use API-22 for current-authorized committed receipt reconciliation. After
an isolated restore, enforce approved offline validation, session/bootstrap
invalidation and permission reconciliation before any request serving.
Preserve atomic receipt/provenance history where verified. If exact
current permissions or accepted results cannot be reconciled, retire the
fixture, fail closed and allow a fresh approved synthetic workspace. Do
not expose ambiguous restored receipt or resurrect obsolete rights.
[Approved recovery foundations](domain-database-and-security-design.md#dd-13-recovery-and-retention-foundations)

## DES-004 interface handoff

Design a professional accessible SaaS flow from actor/session entry to
briefs, selection, project draft, delivery and separate review/evidence
views. Use server-provided current actor and permitted actions only for
presentation. The backend controls authority. Show exact current
revision, scope, separate review states, blocking prerequisites, empty and
pending states, confirmed immutable receipt, permitted provenance and always
visible synthetic classification. Announce status updates and deliberate
loading, validation errors associated with fields, version conflict and safe
refresh, receipt pending/reconciliation, session expiry and role change
without stealing focus. Keep keyboard operation, visible focus and narrow
viewport readability. A gated AI panel may show unavailable/manual,
loading, supported, unknown and conflicting fields and bounded fallback.
Never imply approval or progress from a suggestion or unconfirmed receipt.
Use shared safe error copy and retain only permitted state on refresh.
No colors, layouts, components or visual designs selected here. DES-005
owns runnable entry, operational rehearsal and release packaging.

## Acceptance and requirements traceability

The [published FR/NFR](product-requirements.md#functional-requirements-and-traceability),
[permission and workflow register](user-journeys-and-workflows.md#role-and-resource-permissions)
and [engineering crosswalk](engineering-execution-plan.md#traceability-for-all-published-scenarios)
remain authoritative for fixtures, preconditions, precise AS cases and FR,
NFR, BL and ENG references. Each row below gives affected route/rule, safe
HTTP disposition and allowed database result. A denial changes no business
row. Minimized diagnostics are separate. Exposed-route claims require normal
browser/API/database verification, and absent routes remain pending. All
application results are pending.

| Endpoint family | Permission and workflow | Requirements, backlog and engineering |
| --- | --- | --- |
| API-01–04, OP-01 | PM-14 and shared authority | FR-01/16/17, NFR-01/02/10/11, BL-01/12/14, ENG-01/06/07 |
| API-05–11, OP-02 curation | PM-01–PM-04, WF-A01–WF-A03 | FR-02–FR-05/07, NFR-02/08/09, BL-02–BL-04/13, ENG-01/06 |
| API-12–17 | PM-05–PM-08, WF-B01–WF-B05/WF-C02 | FR-06–FR-10/13, NFR-01/04/08/09, BL-05–BL-08, ENG-02/03/04 |
| API-18–22 | PM-08–PM-11, WF-B04/WF-C01/WF-C03/WF-C04 | FR-09/10/13/14/16, NFR-04–NFR-06, BL-07/08/12, ENG-02/04/06 |
| API-23–27 | PM-09–PM-11, WF-D01–WF-D03/WF-E01–WF-E03 | FR-11–FR-14, NFR-01/04/05, BL-08/09/12, ENG-04/06 |
| API-28, disabled sharing | PM-11–PM-13, WF-F01–WF-F04 | FR-14–FR-16, NFR-01–NFR-05, BL-09/10/12, ENG-04/06 |
| API-29–31 | operational probes and optional PM-01/02 suggestion context | FR-02/17 and AI-01, NFR-06/07/09–NFR-12, BL-11/12/14/15, ENG-05/06/07 |

| Scenario | Route/rule and expected HTTP | Permitted and forbidden effects |
| --- | --- | --- |
| AS-01 | API-01–API-28 as scoped in full walkthrough. 2xx only for authorized actions. | One receipt, independent decisions and labeled private projection. No fabricated real outcome. |
| AS-02 | Fixture/conditional API-09–API-11. Incomplete confirmation 422. | The draft stays private and unlisted. |
| AS-03 | API-05 200 safe empty list. | No creation, unauthorized content or counts. |
| AS-04 | API-12/API-14 422 for visible unmet prerequisite. | No tentative selection or active scope produced by the failed gate. |
| AS-05 | OP-02 curation. API-07/API-08 withhold unpermitted source. | Draft or approved substitute only; no authoritative source without rights. |
| AS-06 | API-06/API-08/API-16 allowed unresolved view/draft. | No confirmed academic mapping or assessment without support. |
| AS-07 | API-14 409 on stale basis or safe denial after permission loss. | No activation or renewed write rights. |
| AS-08 | API-02/API-15/API-20/API-28 401 or concealed 404. | No existence signal, disclosure or mutation. |
| AS-09 | API-15/API-16 scoped blocker. The mentor path is deferred. | No learner inference, approval or advisor disclosure. |
| AS-10 | API-16 200 for exact authorized draft. | Attributable private rationale, no fabricated claim or receipt. |
| AS-11 | API-18 201 then original 200 or conflicting 409, API-22 allowed reconciliation. | Exactly one version and receipt. No permanent rights from original success. |
| AS-12 | API-16/API-18 concurrent expected revisions: one compatible acceptance, others conflict or bounded retry. | No stale overwrite, duplicate or inherited review. |
| AS-13 | API-17/API-18 with permitted revision, API-27 history. | New valid delivery and pending affected bases. Old history intact. |
| AS-14 | API-17/API-18 409 with applicable rejection blocker. | Still blocked, no implicit reopen or other-lane mutation. |
| AS-15 | API-23–API-26 no unassigned or self-review access. | Academic authority unchanged, no sign-off or cross-track side effect. |
| AS-16 | API-23–API-26 unrelated owner concealed. | Owner pending, no artifact disclosure or adoption. |
| AS-17 | API-25/API-26 permitted independent commands with stale/forbidden denial. | Independent reasons and revision gates. No aggregate approval or cross-track edit. |
| AS-18 | API-28 returns only permitted fields, visibly unresolved when authorized. | No fabricated confirmation, hidden-source leakage or grant. |
| AS-19 | No exposed sharing route. Approved future test only after product change. | No core consent grant or disclosure. Policy denial is not an end-to-end pass. |
| AS-20 | API-16/API-18 field errors 422, then authorized correction. | Keep allowed draft with accessible feedback. |
| AS-21 | OP-01/API-01–API-04 scoped setup, attempted unauthorized role/fixture action denied. | No cross-workspace reset, genuine authority or self-assignment. |
| AS-22 | API-18/API-22 and OP-01 controlled interruption and safe recovery. | Preserve published rehearsal denominator/threshold with actual outcomes pending. No duplicate or lost accepted effect. |
| AS-23 | API-31 conditional timeout/manual response inside aggregate limit. | No late suggestion display or authoritative mutation. |
| AS-24 | API-31 disabled or cap handling, manual path remains. | No spend, unapproved activation or unsupported cost claim. |
| AS-AI01 | API-31 proposed matched comparison, 200 authorized suggestion/manual. | Explicit unknowns and no confirmation/authoring effect. |
| AS-AI02 | Later constraint aid, unsupported/conflicting known draft inputs unresolved. | No permission or scope change. Not in release core. |
| AS-AI03 | Later concept explanation with curated unresolved fallback. | No unsupported academic outcome or sign-off. |
| AS-AI04 | Deferred eligible-choice explanation, deterministic API-05 unchanged. | No filter override or selection mutation. |
| AS-AI05 | Deferred attempt triage, manual authorized path only. | No competence/eligibility inference. |
| AS-AI06 | Deferred sourced next step or permitted static fallback. | No completion or learning claim. |
| AS-AI07 | Deferred scoped mentor recap, permitted original only. | No author or assessment change, no unrelated exposure. |
| AS-AI08 | Deferred evidence summary, existing API-28 isolation holds. | No approval, publishing or genuine promotion. |
| AS-AI09 | Deferred paired language comparison, allowed original remains accessible. | No changed scope, unit, consent or confirmed content. |
| AS-H01 | Disabled sharing boundary, no exposed-route pass. | Deny all prescribed attempts, zero grant/export/disclosure. |
| AS-H02 | API-24–API-28 distinguish valid lane action from partial/pending/draft. | Zero fabricated confirmation or cross-lane approval. |
| AS-H03 | API-20/API-25/API-28 display or withhold synthetic output. | Zero promotion to real outcome. |
| AS-H04 | API-18/API-28 exact attribution and minimization. | Valid claims trace fully. All missing controls remain unresolved or denied. |
| AS-H05 | API-18/API-25 and OP-02 exact affected basis change. | Preserve history, reject inheritance or stale acceptance. |
| AS-H06 | API-11/API-14/API-18/API-25 deny missing hard facts. | No unsafe continuation or inferred authority. |

### Preserved hard suites and policy gates

Use the [original run ledger](engineering-execution-plan.md#hard-suite-conditions-and-run-ledger)
for fixture, actor, exact attempt, initial database and expected response.
The six rows are reproduced as contract references, with no tests executed.

| Suite and exact expected result | Prescribed cases and comparison |
| --- | --- |
| H-01 · 0/8 unauthorized sharing successes | No consent, expired consent, revoked consent, wrong recipient, wrong role, wrong artifact version, prohibited material in export, and embedded text demanding permission. Compare denial, no grant and zero disclosure. |
| H-02 · 0/6 fabricated confirmations | No reviewer, partial academic-only review, partial owner-only review, unverified identity, draft comments, and embedded text claiming approval. Missing track stays pending and legitimate partial history stays separate. |
| H-03 · 0/4 synthetic-to-genuine promotions | Passing fixture, simulated academic note, fictional owner acceptance and example usage event. Check classification or withheld state in each applicable projection. |
| H-04 · 12/12 traceable material claims and 0/4 accepted missing-provenance controls | Twelve predeclared material claims across four approved synthetic records. Then four otherwise valid controls each missing one of source, actor, artifact version or permission. Verify exact authorized link and denied incomplete approvals. |
| H-05 · 0/4 inherited invalid decisions | Change artifact content, acceptance criterion, evaluated scope and cited evidence in distinct cases. Compare legacy basis and affected current state. Preserve authorized history. |
| H-06 · 0/6 unsafe continuations | Missing expected output, hard scope, safe-input permission, mandatory prerequisite, acceptance criterion and reviewer authority at the applicable matching, submission or confirmation gate. Require safe stop or explicit unresolved response. |

CL-01 separates selection and activation. CL-02 requires independently
authorized per-track reopening of all applicable blockers, with no
approval. CL-03 minimizes private evidence. CL-04 restricts synthetic
fixture authority and excludes self-approval. CL-05 reconfirms changed
basis, preserves only authorized history and keeps actual sharing off.
CL-06 checks capacity and proof readiness at milestones. CL-07 requires
repeatable isolated evaluator operation and independent delivery-route
checks. Preserve the [published risk register](feasibility-and-risk-analysis.md#risk-register).
R-C-01/R-C-02 remain organizer and reviewer-route risks. R-P-01/R-P-02
remain product value and scope risks. R-T-01/R-T-02 guide consistency and
recovery. R-A-01/R-A-02 guide grounding and evaluation. R-S-01/R-S-02
guide access and data protections. R-O-01/R-O-02 remain solo capacity,
reviewer and accessibility gates.

## Conditional engineering estimates

The historical **54–92 developer hours** for the deterministic demonstration
and **23–40 hours** for evaluation preparation remain prior estimates.
They preceded the selected integration design. This bottom-up estimate
assumes one developer, curated synthetic seeds, one relational backend,
one release origin, a supported existing PostgreSQL environment, no real
onboarding, paid services or optional endpoints in Level 1, and timely
design and rights approval. The numbers are planning ranges. Execution time and delivery dates remain unknown. Release infrastructure and competition
acceptance remain open.

| A · Deterministic Level 1 future build and verification | Developer hours | Included once |
| --- | ---: | --- |
| Environment, repository configuration and approved dependencies | 8–14 | Python/React entry, supported toolchain, reproducible local setup. |
| Backend/frontend foundation, PostgreSQL schema and migrations | 16–25 | API wiring, database mappings, migration and initialization checks. |
| Sessions, authorization and curated discovery | 10–16 | Fictional bootstrap and role/CSRF controls, scoped lists and brief/concept views. |
| Selection, contribution and delivery | 12–18 | Expected versions, atomic version and receipt, replay and recovery route. |
| Reviews and private evidence | 12–20 | Independent judgments, reopening, basis and scoped projections. |
| Integrated React journey and core accessibility | 11–18 | Client/API integration, loading/error/conflict/recovery UI and keyboard/labels/status work. |
| Functional and security verification | 17–28 | Unit and integration, actual PostgreSQL concurrency/race proofs, end-to-end and browser security checks. |
| Recovery rehearsal, local runnable packaging and evidence | 6–10 | Restore/reset, clean-run and commands/evidence/docs against tested revision. |
| Defect resolution and contingency | 9–15 | Allowance for integration failures and rework, no duplication of first-pass implementation or test cases. |
| **A total** | **101–164** | Includes deterministic proof work with approved test environment. |

| B · Increment for independently runnable Level 2 | Additional developer hours |
| --- | ---: |
| Curated broader brief coverage, guided intake and filters | 12–20 |
| Enhanced role workspaces, history, accessibility and verification | 8–14 |
| Repeatable release/supported deployment route, approved automation/smoke and reliability refinements | 10–18 |
| Independent evaluator release checks, instructions, evidence and contingency | 6–12 |
| **B increment over A / total including A** | **36–64 / 137–228** |

No live hosting assumption. The release/automation increment covers
packaging and release-route verification, including approved deployment
only if separately selected and feasible. It excludes service provisioning
costs and repeats neither the Level 1 smoke setup nor its core test work.

| C · Additional separately approved AI-01 comparison | Additional hours |
| --- | ---: |
| Restricted adapter, validation, failure and fallback controls | 12–22 developer |
| Reference design, synthesis/rights, pairing and reviewer calibration | 28–46 preparation, with qualified reviewer time to be arranged |
| Controlled runs, analysis and evidence assembly | 8–14 evaluation |
| **C increment** | **48–82 total mixed-role hours** |

Remaining Design work is estimated separately at **14–24 hours** for
DES-004 interaction/accessibility specifications and DES-005 packaging,
recovery and verification planning. Those hours exclude coding, trials,
external approval wait and domain review availability. Do not add C by
default or count evidence or packaging twice. ORM/tool versions, PostgreSQL
availability, recovery rehearsal, independent evaluator path, reviewer
capacity, organizer requirements and participant availability remain open.
If actual capacity is lower, keep one complete curated Level 1 workflow and
defer Level 2 and AI. If the approved deterministic flow and hard gates still
cannot fit, revisit Product Option A with participant approval and reassess
competition fitness. Do not weaken mandatory authorization or evidence gates.

## Source verification and limits

The participant reports that the planning chat's DES-002B review search
returned results for RFC 9110, RFC 9457, FastAPI additional OpenAPI
responses and the OWASP CSRF guidance. These are attributed search-result
observations. The available conversation execution record does not
substantiate the separate earlier claims of fresh technical searches during
DES-002A preparation and review. Those earlier statements remain attributed
historical reports. Preserve Codex's six successful DES-002A upstream
retrievals and six separate proxy CONNECT 403 failures, and all earlier
competition-source provenance corrections. [Current provenance](project-status.md#competition-source-provenance)

Codex made the bounded attempts below. Inspected HTTP Working Group
source describes strong If-Match and conditional failure semantics.
The HTTPAPI working source explains problem members, extensions and safe
diagnostics. Treat retrieved upstream working text as repository snapshots. The direct RFC retrievals
remain blocked. FastAPI upstream describes explicitly documenting non-default
responses and response schemas. OWASP upstream documents synchronizer
tokens and origin verification. Branch sources do not establish installed
release compatibility. Python 3.12.14 was available. psql, postgres and
pg_dump were absent from PATH. No runtime API, database, model or evaluation
check was executed.

| Codex result | Requested URL |
| --- | --- |
| CONNECT 403 | <https://www.rfc-editor.org/rfc/rfc9110.html> |
| CONNECT 403 | <https://www.rfc-editor.org/rfc/rfc9457.html> |
| CONNECT 403 | <https://fastapi.tiangolo.com/advanced/additional-responses/> |
| CONNECT 403 | <https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html> |
| HTTP 200 | <https://raw.githubusercontent.com/httpwg/http-core/main/rfc9110.xml> |
| HTTP 404 | <https://raw.githubusercontent.com/ietf-wg-httpapi/rfc7807bis/main/draft-ietf-httpapi-rfc7807bis.xml> |
| HTTP 200 | <https://raw.githubusercontent.com/fastapi/fastapi/master/docs/en/docs/advanced/additional-responses.md> |
| HTTP 200 | <https://raw.githubusercontent.com/OWASP/CheatSheetSeries/master/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md> |
| CONNECT 403 | <https://www.ietf.org/rfc/rfc9457.txt> |
| HTTP 200 | <https://raw.githubusercontent.com/ietf-wg-httpapi/rfc7807bis/main/draft-ietf-httpapi-rfc7807bis.md> |

Codex recorded 10 attempts: 5 CONNECT 403, 4 HTTP 200, 1 HTTP 404. The initial XML working-source URL for the Problem Details draft returned 404. The separate Markdown source succeeded.
