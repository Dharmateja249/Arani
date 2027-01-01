# User journeys, functional workflows and acceptance scenarios

**PLN-002A · Proposed functional specification.** The
[published PRD](product-requirements.md) governs requirement IDs, release
levels and priorities. All states, screens and test outcomes here are
candidates. No application behaviors have been implemented or exercised.
Refer to the [Understand review](understand-stage-review.md) for research
provenance and the [feasibility analysis](feasibility-and-risk-analysis.md)
for unresolved capacity and dependencies.

## Candidate roles

A product role grants a class of actions subject to a specific resource
assignment. A developer writes and tests the product. The participant
approves scope and project decisions. Neither gains product authority from
that responsibility. An external stakeholder gains authority only after
identity, assignment, qualification and consent are confirmed as applicable.
Level 1 uses seeded fictional actors and visibly simulated records.

| ID and actor | Goal, responsibility and required information | Resource relationship, allowed actions and prohibitions | Qualifications, levels and deferral |
| --- | --- | --- | --- |
| ROL-01 · Student | Find feasible work, apply a concept, deliver a contribution and substantiate it. Needs brief, prerequisite evidence, concept reference, acceptance basis, own artifact and review history. O-01, O-02, O-04–O-06, O-08 / N-01, N-02, N-03, N-05, N-09, N-11. | Can select eligible briefs, record a blocker, author and revise own contribution where allowed, inspect own permitted evidence and withdraw own sharing consent. No access to unrelated student material, self-review or privileged assignment. FR-03, FR-06–FR-10, FR-14–FR-16. | L1 seeded student completes one journey. L2 student may choose across curated briefs within scoped access. Optional learning aid waits for sources and review capacity. |
| ROL-02 · Community or business problem owner | Define a useful bounded result, assess handoff and control permitted use of owner material. Needs scope, safe input policy, acceptance criterion and exact submitted version. O-03, O-07, O-09, O-10 / N-04, N-05, N-06, N-08, N-10, N-12. | Owns or is delegated a specific brief and is separately assigned to owner review. May confirm that brief, decide its owner track and approve or withdraw permission for material within their authority. No academic decisions, unrelated project review or unilateral permission over someone else's material. FR-02, FR-12, FR-13, FR-15. | L1 fictional owner uses seeded scope and simulated review. L2 bounded intake and assigned review are candidates. Genuine participation requires verified authority, availability, consent and agreed review burden. |
| ROL-03 · Academic reviewer | Judge application of a concept and document a reasoned assessment. Needs permitted concept source, decision rationale, artifact version and academic criterion. O-02, O-07, O-10 / N-02, N-07, N-08. | Assigned to a specific contribution and academic track. May assess only that version and criterion within permitted evidence. Cannot edit owner decisions, approve their own contribution or publish evidence. FR-04, FR-05, FR-11, FR-13. | L1 seeded reviewer records a labeled simulated decision. L2 candidate assigned review and history. Real assessment requires domain qualification, authority and time. |
| ROL-04 · Mentor | Help distinguish knowledge, scope, time and access blockers and suggest a bounded next step. Needs consented first attempt, blocker context and approved resource. O-04, O-05 / N-02, N-03, N-07. | Assigned to the relevant help request only. May view permitted excerpt and give advice. Cannot certify competence, complete the work on the student's behalf or turn advice into a review. FR-07, FR-08. | L1 can use a static approved resource without a mentor role. L2 optional mentor interaction depends on source rights, reviewer capacity and a fresh-task protocol. |
| ROL-05 · Authorized platform or fixture curator | Prepare repeatable fictional cases and permitted references. Needs provenance, version, role assignment authority and environment boundaries. O-02, O-10 / N-07, N-08, N-10. | May seed fixtures within the approved sandbox and manage specifically permitted concept references. Cannot grant itself real privileges, bypass resource checks or masquerade as real reviewer or owner. FR-01, FR-02, FR-04, FR-16, FR-17. | L1 minimal controlled setup. L2 limited curation only where needed to support the release. No broad administration or real-user onboarding until independently approved. |
| ROL-06 · Portfolio evidence reviewer | Inspect authorized evidence and understand what was done and checked. Needs evidence classification, permitted source references, decision statuses and scope of access. O-06, O-08, O-10 / N-06, N-08, N-09, N-11. | May read exactly the evidence projection for which recipient, version, purpose and time are authorized. Cannot grant sharing, inspect hidden sources, edit records or make owner or academic decisions by virtue of access. FR-14, FR-15, FR-16. | L1 preview is private. L2 role optional if scoped sharing and revocation are approved and pass checks. Defer external portfolios and public publishing. |

## Role and resource permissions

Evaluate actor identity, role, relationship, resource, version, action and
state together. Check permission and valid consent at the action boundary,
including every access to a shared view. Deny by default. A denial leaves
domain records and grants unchanged, reveals no protected existence or
content, and can record only a minimized authorized security diagnostic.
Privileged assignments require independent authorization. Role switching or
embedded instructions cannot assign authority. A contribution author cannot
review their own contribution on either track. Any legitimate dual reviewer
assignment remains subject to a separate independence decision.

| ID · Actor and action | Resource and required relationship | Allowed state and consent or permission prerequisite | Denial and trace |
| --- | --- | --- | --- |
| PM-01 · Owner drafts or edits, curator seeds fictional draft | Specific owner's brief or curator's seeded fixture. | Private draft or new revision of confirmed brief. Role scoped to that brief and inputs permitted. | Deny unrelated write and preserve confirmed scope. FR-01, FR-02, FR-17 / AS-02, AS-08, AS-21. |
| PM-02 · Owner confirms scope, curator confirms fictional fixture basis | Owned or delegated brief and exact draft version. | Complete draft, confirmed inputs, criterion, prerequisites and reviewer authority. Curator can confirm only fictional fixture state. | Keep draft when any required fact is absent. FR-02 / AS-02, AS-H06. |
| PM-03 · Student views opportunities | Curated listed brief available to that student. | Confirmed and visible. Check scope, input access and hard eligibility; discoverable exclusions may use only already permitted brief information. | Return safe empty or ineligible result without exposing private brief. FR-03, FR-07 / AS-03, AS-04. |
| PM-04 · Curator or assigned academic reference maintainer adds or retires source | Catalog entry within granted curation domain. | Draft or versioned permitted reference. Confirm rights and domain review before authoritative use. | Withhold missing or revoked reference and mark links unresolved. FR-04, FR-05 / AS-05, AS-06. |
| PM-05 · Student selects and confirms project scope | Confirmed brief version eligible to the acting student. | Required fields, prerequisites, scope and input consent present. Actor confirms that basis. | No project on incomplete or changed basis. FR-02, FR-03, FR-06, FR-07 / AS-04, AS-07, AS-H06. |
| PM-06 · Student records blocker, assigned mentor advises | Student's own work or specifically consented help request. | Selected or active contribution; approved excerpt and resource for mentor. | Keep note private or offer permitted manual step. FR-07, FR-08 / AS-04, AS-09. |
| PM-07 · Student creates or saves contribution draft | Own current selected project and locked brief basis. | Active draft or revision allowed. Data and concept source permitted. | Deny unrelated or stale write. FR-09 / AS-08, AS-10. |
| PM-08 · Student submits or revises artifact | Own contribution and current evaluation basis. | Ready or authorized revision, permitted artifact type/reference and confirmed scope. | Reject stale or conflicting submission; identical replay adds no receipt. FR-10, FR-13 / AS-11–AS-14. |
| PM-09 · Academic reviewer reviews | Assigned artifact version and academic criterion; actor independent of author. | Pending academic track with permitted source, authority and reason. | Owner track stays unchanged. FR-11, FR-13 / AS-15, AS-17, AS-H02. |
| PM-10 · Owner reviews | Assigned project, exact artifact and owner criterion; actor independent of author. | Pending owner track with current authority and required rationale. | Academic track stays unchanged. FR-12, FR-13 / AS-16, AS-17, AS-H02. |
| PM-11 · Student or reviewer inspects evidence | Own permitted claims or exact assigned preview projection. | Private preview by default; any recipient route needs scoped, active permission for the version. | Hide unauthorized content. FR-14–FR-16 / AS-08, AS-18, AS-H03, AS-H04. |
| PM-12 · Relevant rights holders authorize scoped sharing | Preview version and requested recipient, purpose, fields and time. | Optional enabled path. All required rights holders consent, including student for their record and owner for controlled material. | Refuse incomplete, incompatible or stale consent without a grant or disclosure. FR-15 / AS-19, AS-H01. |
| PM-13 · Rights holder revokes or configured authority expires sharing | Existing grant or permission scoped to that actor's rights. | Active grant, with authenticated withdrawal or expiry according to approved terms. | Unrelated requests cannot revoke or inspect grant details. FR-15, NFR-03 / AS-19, AS-H01. |
| PM-14 · Fixture curator prepares demo | Scoped fixture workspace, seeded fictional users and assignments. | Approved setup only, using fictional records and authorized source material. | No real role assignment, cross-environment transfer or self-escalation. FR-17 / AS-21. |

## Student journey

Each step assumes the minimum scope of Option C. J-S05 confirms the brief
basis used for work. J-S08 records delivery, while later steps record
separate judgments.

| Step and intent | Entry, visible information and action | Expected result, alternative and authority | Interaction and requirements |
| --- | --- | --- | --- |
| J-S01 · Discover | Identified student opens curated opportunities, sees eligibility and accessible brief summaries and selects a brief to inspect. | Eligible choices or a safe empty result. Withhold unrelated private briefs. PM-03. | UI-03 / FR-01, FR-03. |
| J-S02 · Understand academic relevance | Permitted brief and concept source available. Read the rationale connecting a concept with a decision and criterion. | Show source and revision. Flag missing or unsupported fit and leave the claim unconfirmed. PM-03, PM-04. | UI-04 / FR-04, FR-05. |
| J-S03 · Check prerequisites | View hard and optional prerequisites, workload estimate and input restrictions. Declare evidence or uncertainty. | Block a mandatory gap. May record a blocker or use an approved manual resource. Reading it establishes no learning result. PM-05, PM-06. | UI-04, UI-06 / FR-07, FR-08. |
| J-S04 · Choose an eligible opportunity | Select a confirmed, available brief with its reason and version visible. | Create a selection awaiting scope confirmation. On empty, inaccessible or stale results, continue discovery without creating work. PM-05. | UI-03, UI-04 / FR-03, FR-06. |
| J-S05 · Confirm scope | Compare expected output, hard constraints, permitted input and criterion to the current brief version. Confirm the specific basis. | Create an active contribution bound to that basis. On change or missing authority, request confirmation again before work. PM-05. | UI-04, UI-05 / FR-02, FR-06. |
| J-S06 · Document academic decision | Own active contribution. Enter concept, source, specific decision and rationale. | Save attributable draft. A missing source or unresolved fit stays visible and blocks the consequential claim. PM-07. | UI-06 / FR-05, FR-09. |
| J-S07 · Undertake bounded work | View locked scope, permitted inputs, progress and next step. Record work and, if needed, one blocker. | Draft remains private. Seek a permitted hint or scope clarification if blocked. No assistance confers assessment or authority. PM-06, PM-07. | UI-06 / FR-07–FR-09. |
| J-S08 · Submit | Required rationale, permitted artifact or reference and current basis are present. Inspect and submit once. | Receive exact version and delivery receipt. Reviews start pending. Duplicate or stale actions do not create a second receipt. PM-08. | UI-06 / FR-10. |
| J-S09 · Receive reviews | View academic and owner results for the delivered version separately with reasons and synthetic labels where applicable. | Keep pending, conflict and rejection visible. No aggregate approval. PM-11. | UI-09 / FR-11–FR-13, FR-16. |
| J-S10 · Revise if permitted | Authorized revision path records actionable reason and current basis. Draft and submit a new version. | Preserve prior receipt and decisions. Current reviews restart pending. If rejected without reopen authority, preserve history and explain the stop. PM-08. | UI-06, UI-09 / FR-10, FR-13. |
| J-S11 · Inspect evidence | Student opens private preview for own contribution and checks role, source, permission, class and version. | Show permission-scoped evidence and statuses. Withhold invalid sources and untraceable material claims. Any enabled sharing is separate. PM-11–PM-13. | UI-10 / FR-14–FR-16. |

## Owner, academic reviewer and mentor journeys

| Step and intent | Entry, information and action | Expected result, alternative and authority | Interaction and requirements |
| --- | --- | --- | --- |
| J-O01 · Capture an incomplete problem | Authorized owner opens a private draft. Enter problem and expected output with unknowns explicit. | Save a private draft. A fictional curator may seed an equivalent labeled fixture. PM-01. | UI-07 / FR-01, FR-02. |
| J-O02 · Set limits and criteria | For the draft, record permitted inputs, hard scope, prerequisites, acceptance criterion and authority. | Show unresolved requirements. No disclosure of input until permission is established. PM-01. | UI-07 / FR-02, FR-07. |
| J-O03 · Confirm a brief | Review exact version and explicitly confirm scope, input permission and authority. | Complete brief becomes eligible for permitted discovery. Incomplete mandatory fields prevent confirmation. Seeded simulation cannot make an owner-confirmed real brief. PM-02. | UI-07 / FR-02, FR-03, FR-16. |
| J-O04 · Receive the deliverable | Assigned owner views receipt, artifact version, scope and criterion version and opens owner review. | Delivery is visible, acceptance stays pending. Deny unrelated or outdated authority. PM-10. | UI-07, UI-09 / FR-10, FR-12. |
| J-O05 · Decide and explain | Compare the exact artifact to owner criterion. Accept, request revision or reject, with a reason. | Only owner track changes. Revision availability follows the active scope decision. Acceptance supplies no adoption or impact observation. PM-10. | UI-07, UI-09 / FR-12, FR-13. |
| J-O06 · Authorize or deny disclosure | If enabled, review proposed recipient, purpose, version, fields and expiry for owner-controlled material. | Grant only with all required permissions. Denial or withdrawal leaves the view private to the requester. PM-12, PM-13. | UI-10 / FR-15, FR-16. |
| J-A01 · Inspect assigned evidence | Academic reviewer sees permitted concept source, exact submission, rationale, academic criterion and versions. | Read only those sources. Missing source or stale assignment stops a decision. PM-09. | UI-08 / FR-04, FR-05, FR-11. |
| J-A02 · Assess and explain | On a pending assigned version, record a reasoned academic decision or revision request. | Owner track stays independent. Draft notes and assistance carry no sign-off authority. PM-09. | UI-08 / FR-11, FR-13. |
| J-A03 · Reassess with history | A revised evaluation basis has a current assignment. Inspect differences and prior decisions. | Current academic state is pending until a new decision. Historical judgment remains tied to its basis. PM-09. | UI-08, UI-09 / FR-11, FR-13. |
| J-M01 · Understand one blocker | Student consents to share a limited first-attempt excerpt and describes uncertainty about skill, scope, time or access. | Mentor sees only assigned context and offers a bounded hint or permitted resource. If unsure, request clarification or abstain. PM-06. | UI-06 / FR-07, FR-08. |
| J-M02 · Invite independent reattempt | Student can attempt a fresh permitted task and provide rationale if participating in approved evaluation. | Record the attempt separately from the hint. A real learner, independent application and qualified evaluation are needed for a learning claim. Advice and AI output confer no academic assessment. PM-06. | UI-06 / FR-08, AI-05–AI-07, M-09. |

## Contribution evidence journey

**J-E01 · Assemble private preview.** Within PM-11, resolve the confirmed
brief and scope version, concept and source version, student identity and
attribution, decision and rationale, exact artifact, delivery receipt, both
review decisions and their criterion versions, and the current evidence
classification. Where assistance is material, show the declared assistance
and its human confirmation status to authorized viewers. Include the current
sharing authorization status within scope. Separate pending and historical
entries from current decisions. Do not require public portfolio publication.

**J-E02 · Inspect applicability.** A pending track shows pending without an
inferred verdict. Conflicting decisions show both reasons separately. A
revision request shows whether a new attempt is permitted. A rejection stays
visible against its version. A changed evaluation basis marks earlier
decisions historical. If source, actor, version or permission cannot be
resolved, withhold the claim and show a safe missing-evidence state to the
authorized actor. Avoid even exposing the presence of an unauthorized source
to an unrelated viewer.

**J-E03 · Authorize, view or withdraw where enabled.** The private preview
remains core. Optional sharing checks consent, recipient, purpose, scope,
version and expiry on every access. Expired, revoked or mismatched grants
yield a safe denial, including on subsequent access using a previously valid
reference. Retain only permitted audit evidence. Keep synthetic markers
through summary, preview and any permitted projection. Track delivery,
academic assessment, owner acceptance, later adoption and measured impact as
separate evidence categories. FR-14 through FR-16, NFR-02 through NFR-05,
AS-18, AS-19 and AS-H01 through AS-H05 apply.

## Workflow state transitions

These conceptual states answer user and permission questions. They leave
persistence, interfaces and implementation open. Every transition needs an
authorized actor and current resource permission. Compare the acted-on basis
to the current basis at the decision boundary. When two requests race, allow
only a compatible transition on the current basis. An identical authorized
replay may return the original receipt after access is rechecked. A replay
with conflicting contents, a stale basis or withdrawn permission returns a
safe conflict or denial. Every forbidden transition leaves domain state
unchanged. Tables describe observable effects and futures, including denial.

| Workflow · Source | Trigger, authorized actor and preconditions | Destination and observable effect | Forbidden and failure behavior | PRD and scenario |
| --- | --- | --- | --- | --- |
| WF-A01 · No brief or private draft | Owner or fixture curator creates or edits own assigned draft with permitted fields. | Draft. Save version and visible gaps privately. | Deny unrelated writes or use of unpermitted material. | FR-01, FR-02 / AS-02, AS-08. |
| WF-A02 · Draft | Owner confirms exact complete basis and authority, or curator confirms fictional equivalent. | Confirmed version. Visible only in permitted discovery scope. | Mandatory gap or change blocks confirmation and discoverability. | FR-02, FR-16 / AS-02, AS-H06. |
| WF-A03 · Confirmed | Authorized owner starts a revision or withdraws availability. | Separate draft with original history, or withdrawn availability. Existing selections see a scope-change or access-stop notice as permitted. | No silent overwrite or new selection of withdrawn brief. Revoked authority blocks edit. | FR-02, FR-06 / AS-07, AS-H05. |
| WF-B01 · No selection | Student selects a currently eligible confirmed brief. | Selection awaiting scope confirmation. Show locked candidate scope. | No selection for unavailable opportunity or missing prerequisites. | FR-03, FR-06, FR-07 / AS-03, AS-04, AS-07. |
| WF-B02 · Selection awaiting confirmation | Student confirms the same permitted scope, inputs and prerequisites. | Active contribution. Show current basis and permitted next steps. | Stale or withdrawn inputs stop activation pending reconfirmation. | FR-02, FR-06 / AS-07, AS-H06. |
| WF-B03 · Active contribution | Student saves attributed rationale or blocker. Mentor may give advice on assigned permitted request. | Active draft with recorded work or help note. | Deny unrelated edits or claims without references. Advice cannot submit or assess. | FR-07–FR-09 / AS-08–AS-10. |
| WF-B04 · Active or delivered | Student submits accepted artifact or receives a permitted revision request. | Delivered for accepted submission, or revision available for an authorized request. Track delivery separately from reviews. | A review or AI draft cannot deliver. Rejection does not open revision by itself. | FR-10–FR-13 / AS-11–AS-14. |
| WF-B05 · Active, delivered or revision available | Authorized party changes scope or withdraws required access. | Stop affected work. Reconfirm eligible current scope before continuing. Prior permitted history remains. | No write, disclosure or renewed selection merely because the actor previously had access. | FR-01, FR-06, NFR-01 / AS-07, AS-08, AS-H05. |
| WF-C01 · No submission or permitted draft revision | Student submits eligible, permitted artifact with current provenance. | Delivered immutable version with one receipt and separate pending review tracks for that basis. | Reject incomplete, duplicate-conflicting, stale or unpermitted write. | FR-09, FR-10 / AS-10–AS-12, AS-H06. |
| WF-C02 · Delivered | Authorized revision request exists and student creates next draft within current permissions. | Revision draft with old receipt and reviews historically addressable. The last delivered version remains identifiable. | No overwrite or unauthorized reopen of rejected version. | FR-10, FR-13 / AS-12–AS-14. |
| WF-C03 · Revision draft | Student submits revised artifact with confirmed current scope and valid inputs. | New delivered version, new receipt, fresh pending decisions. | Stale submission rejected and identical authorized replay remains one receipt. | FR-10, FR-13, NFR-04 / AS-11–AS-13, AS-H05. |
| WF-C04 · Delivered | Authorized party changes only the evaluated criterion, scope or cited evidence. | Preserve artifact delivery history. Require reconfirmation of changed basis and new decisions for affected tracks. | No receipt invented for a criterion change and no decision inherited onto the changed basis. | FR-10, FR-13, NFR-04 / AS-07, AS-H05. |
| WF-D01 · Pending academic | Assigned independent academic reviewer submits reasoned assessment on the current basis. | Academic approved, revision requested or rejected. Owner track unchanged. | Deny wrong role, missing authority, stale basis, self-review or incomplete rationale. | FR-11, FR-13 / AS-13–AS-15, AS-17, AS-H02. |
| WF-D02 · Pending academic | Assigned academic reviewer records permitted draft notes. | Academic pending, notes visibly unconfirmed. | Notes and AI content cannot become a decision. | FR-11, NFR-05 / AS-H02. |
| WF-D03 · Decided academic | Accepted new artifact or authorized change invalidates the academic basis. | Historical decision kept, applicable academic track pending for current basis. | No inheritance or edit-in-place of a historical decision. | FR-11, FR-13, NFR-04 / AS-13, AS-H05. |
| WF-E01 · Pending owner | Assigned independent owner reviewer submits reasoned judgment on current basis. | Owner accepted, revision requested or rejected. Academic track unchanged. | Deny stale, unrelated, missing-authority, missing-criterion or self-review action. | FR-12, FR-13 / AS-13, AS-14, AS-16, AS-17, AS-H02, AS-H06. |
| WF-E02 · Pending owner | Owner inspects receipt or records a draft comment. | Owner pending. Receipt and comments remain separate records. | No implicit owner acceptance, adoption or impact. | FR-10, FR-12, NFR-05 / AS-11, AS-H02. |
| WF-E03 · Decided owner | Accepted new artifact or authorized change invalidates owner basis. | Historical decision kept, applicable owner track pending for current basis. | No inheritance or edit-in-place. | FR-12, FR-13, NFR-04 / AS-13, AS-H05. |
| WF-F01 · Private | If scoped sharing is enabled, eligible actor asks rights holders for versioned consent and specified recipient, fields, purpose and expiry. | Private and pending authorization. No readable grant. | Default deny when sharing is disabled, material is prohibited or request exceeds scope. | FR-15, NFR-03 / AS-19, AS-H01. |
| WF-F02 · Pending authorization | All required rights holders confirm exact current request. | Scoped active grant. Recipient may read only permitted fields after recheck. | Denial, partial consent or a version change leaves private scope. | FR-14, FR-15 / AS-18, AS-19, AS-H01. |
| WF-F03 · Active | Authorized recipient reads exact still-permitted version and projection. | Active grant unchanged. Show only scoped, current permitted evidence. | Deny wrong recipient, role, version, expiry or contested consent. | FR-15, FR-16 / AS-19, AS-H01, AS-H03. |
| WF-F04 · Pending or active | Rights holder withdraws, authorization expires or the requested basis no longer matches. | Revoked, expired or inapplicable to the new version. Subsequent requests cannot disclose under that grant. | No automatic regrant, stale projection disclosure or retroactive removal of lawfully recorded history. Deny unrelated revocations. | FR-15, NFR-03 / AS-19, AS-H01. |

**Review applicability.** Each decision references the exact submitted
artifact version, track's criterion version, evaluated scope version and
cited evidence versions. An authorized change to any member makes the
decision inapplicable to the changed basis. A new artifact or common scope
change affects both tracks. A change confined to one criterion or a source
exclusive to one track affects that track. The other track remains applicable
only if its full basis is unchanged and viewing it is still authorized.
Editing a draft alone does not rewrite a delivered basis. Revocation
immediately limits viewing and acting, while previously recorded decisions
remain historical under permitted retention. If the reviewer loses authority
before a new decision is accepted, reject it. For conflicting simultaneous
actions on the same basis, resolve consistency at the boundary and surface
the latest permitted state. The PRD does not yet settle conflict reopening
authority or retention policy. See the clarifications below.

## Candidate screens and interactions

Each interaction needs visible keyboard focus, programmatic labels, logical
order, readable errors associated with fields, and announced loading,
success and error states. Never rely on color alone for status or synthetic
classification. Restore focus to the meaningful action or error after a
transition. On permission denial withhold content and existence details.
The inventory describes candidate surfaces, which may be combined.

| ID · Actor and level | Purpose, essential information and main actions | Empty, loading and failure behavior | Specific access and requirements |
| --- | --- | --- | --- |
| UI-01 · Public visitor · L2 if needed | Brief product introduction, scope and role entry. | If public introduction is excluded, start at authorized entry. Show safe unavailable message for an entry failure. | No private data or public evidence browser. FR-01, NFR-08, NFR-11. |
| UI-02 · All product roles · L1/L2 | Enter as an authorized actor. Show intended role and fictional indicator in demo. | No assigned role shows help or stop. Loading does not expose protected content. Invalid entry can retry safely. | Role controls do not confer assignments. FR-01, FR-16, NFR-01. |
| UI-03 · Student · L1/L2 | Curated discovery list with permitted relevance, filters as applicable and eligibility reasons. | Empty results explain permitted adjustments. Loading and failure retain filters and show retry. | Hidden briefs remain hidden. FR-03, FR-07, NFR-08. |
| UI-04 · Student · L1/L2 | Brief detail, goal, concept source, prerequisites, scope and confirmation action. | Missing information stays explicit with blocked action. Loading or stale scope offers refresh without unsafe continuation. | Visible reasons accompany disabled or denied confirmation. FR-02, FR-04–FR-07, NFR-08. |
| UI-05 · Student · L1/L2, may combine with UI-06 | Current selection, project basis and next permitted action. | No selection links to discovery. On load or stale selection, show status and route to reconfirmation. | Never disclose another student's project. FR-06, FR-09, NFR-01. |
| UI-06 · Student and optional assigned mentor · L1/L2 | Contribution draft, decision, permitted artifact, submit, revise and optional blocker or resource. | Blank draft shows missing fields. Preserve authorized draft on recoverable failure. Show receipt or conflict instead of repeating a write. | Use accessible validation summary and focused error. Mentor sees only the request excerpt. FR-07–FR-10, FR-13. |
| UI-07 · Owner · L1 simulated, L2 candidate | Draft and confirm brief, inspect assigned receipt and criterion, decide owner track and document reason. | No assignment shows contextual empty screen. Loading keeps decisions disabled. Errors preserve draft or current review. | Denied decisions reveal no unrelated artifact. FR-02, FR-12, FR-13, FR-16. |
| UI-08 · Academic reviewer · L1 simulated, L2 candidate | Assigned artifact, concept source, rationale and rubric. Record draft comment or reasoned decision. | Empty assignment and missing reference are distinct. Loading/stale state blocks decision and allows permissible refresh. | Show version and track explicitly. FR-04, FR-05, FR-11, FR-13, FR-16. |
| UI-09 · Assigned actors · L1/L2, may combine with workspaces | Versioned receipt and independent academic and owner history. Browse authorized version and reasons. | Pending tracks explicitly labeled. Delay or failure keeps last permitted version context. | Read-only unless an assigned track action is separately granted. FR-10–FR-13, NFR-04. |
| UI-10 · Student and authorized reviewers · L1 private, L2 sharing optional | Evidence preview with required provenance, classification and statuses. Conditional grant, deny or revoke actions. | Missing provenance withholds claim. Loading and retry preserve private default. Expired or revoked access returns safe denial. | Distinguish simulation from genuine evidence and show grant purpose and expiry to eligible actors. FR-14–FR-16, NFR-03. |
| UI-11 · Fixture curator · L1/L2 as needed | Minimal authorized setup and reproducible fixture reference, through a controlled screen or documented interaction. | Show empty seed, progress and safe failed setup without leaking secrets or duplicating assignments. | No broad admin, self-escalation or real approvals. FR-17, NFR-10, NFR-11. |

## Candidate acceptance scenarios

All results below are expected and pending. Unless specified, cases use
seeded fictional data and the deterministic route. Positive cases require the
stated authority. A denied operation may record a minimized authorized
diagnostic and must not disclose protected content. “Conditional” cases
exercise an enabled option or wider release only after approval. “Deferred”
means retain the specification without including the behavior in the baseline.

| ID and scope | Given / When | Then · state and visible result | Allowed effects / Forbidden effects | Trace |
| --- | --- | --- | --- | --- |
| AS-01 · Core journey | Given seeded actors, a complete brief and permitted concept, when student discovers, confirms, records a reasoned decision, submits, receives two assigned reviews and opens preview with AI disabled. | Deliver one exact version, show independent simulated decisions and traceable private record. | Allow one receipt, separate decisions and preview. Forbid disclosure, inferred real assessment or impact. | FR-01–FR-06, FR-09–FR-14, FR-16, NFR-11 / J-S01–J-S11, O-01–O-03, O-06–O-08, N-01–N-07, N-09, M-10–M-13, R-T-01. |
| AS-02 · Incomplete brief | Given a permitted owner draft without expected output, when owner saves and tries to confirm. | Draft stays private and form identifies missing output. | Allow draft and field error. Forbid confirmation, listing and downstream selection. | FR-02, NFR-09 / WF-A01, WF-A02, H-06, M-01, R-P-01. |
| AS-03 · Empty eligibility | Given visible briefs with only time, access or scope mismatches, when student filters for eligible work. | Empty eligible list with permissible reasons and next step. | Allow filter state. Forbid disclosing hidden briefs or creating a project. | FR-03 / WF-B01, M-03, M-08, H-06, R-P-02. |
| AS-04 · Mandatory prerequisite | Given an otherwise eligible brief and missing mandatory prerequisite evidence, when student opens and attempts selection. | Missing prerequisite is explicit. Selection and activation blocked. | Allow permitted self-check or a manual resource. Forbid inferred competence or eligibility override. | FR-03, FR-07, NFR-09 / J-S03, H-06, M-04, R-A-01. |
| AS-05 · Missing academic source | Given a curator's concept draft with missing rights or source revision, when curator attempts authoritative reference use. | Entry stays unapproved and rationale source is unresolved. | Allow private curation or a cleared substitute. Forbid authoritatively listing a reference or claiming its fit. | FR-04, NFR-02 / PM-04, M-02, R-S-02. |
| AS-06 · Unsupported academic explanation | Given permitted concept and brief but no evidence for the asserted decision link, when actor opens proposed explanation. | Display unresolved fit or unconfirmed draft with reason. | Allow curated reference and request for qualified review. Forbid confirmed mapping, qualification or implied assessment. | FR-05, NFR-05 / J-S02, H-04, M-02, R-A-01. |
| AS-07 · Selection scope changes | Given a permissible selection awaiting confirmation, when scope or safe-input permission changes before student confirms. | Selection cannot activate. Prompt reconfirmation only if the new basis is accessible. | Allow safe status and permitted refresh. Forbid work or disclosure on obsolete basis. | FR-06, NFR-01 / WF-B01, WF-B02, WF-B05, H-06, M-08, R-T-01. |
| AS-08 · Unrelated student or expired identity | Given private contribution and an unrelated student or expired session, when they try to read, edit or preview it. | Deny and preserve all records, showing generic unavailable access. | Allow renewal or authorized entry and minimal diagnostic. Forbid content, existence details or writes. | FR-01, FR-09, FR-14, NFR-01, NFR-02 / PM-07, PM-11, R-S-01. |
| AS-09 · Conditional bounded learning support | Given a permitted attempt indicating an access blocker, when student requests help and mentor uses an approved fallback. | State remains unresolved or access-blocked, with safe advice and optional independent reattempt entry. | Allow bounded advice and an independent attempt record, or abstention. Forbid skill diagnosis from access alone, review changes or learning certification. | FR-07, FR-08 / J-M01, J-M02, M-04, M-09, R-A-01, R-O-02. |
| AS-10 · Attributed draft | Given active selection and permitted concept source, when student saves a specific decision and rationale. | Own private draft with exact actor, source and scope. | Allow draft edit and trace; forbid another actor's attribution or accepted claim from incomplete draft. | FR-09, NFR-05 / WF-B03, H-04, M-11, R-T-01. |
| AS-11 · Duplicate delivery | Given one successful submission, when same authorized actor repeats it unchanged or repeats identifier with different content. | Identical replay returns same receipt if still permitted. Conflicting replay shows safe conflict. Both review tracks remain independent and pending. | Allow receipt lookup or safe denial. Forbid second receipt, new version or approval from replay. | FR-10, NFR-06 / WF-C01, WF-E02, M-12, BUD-03, R-T-02. |
| AS-12 · Stale artifact update | Given two saves on the same draft basis, when one succeeds and the second attempts stale submission. | Keep accepted version or current draft. Explain conflict and show permitted refresh. | Allow one compatible change and explicit retry on current basis. Forbid overwrite, duplicate receipt or inherited decision. | FR-10, FR-13, NFR-04 / WF-C02, WF-C03, H-05, R-T-01. |
| AS-13 · Requested revision | Given delivered artifact and permitted revision request, when student submits revised artifact. | New version and receipt, review tracks pending on new basis, earlier decisions visible as history. | Allow authorized revision and retained history. Forbid copying prior decisions or granting sharing to new version. | FR-10–FR-13, NFR-04 / WF-B04, WF-C03, WF-D03, WF-E03, H-05, M-12, R-T-01. |
| AS-14 · Rejection | Given assigned reviewer with criterion and reason, when reviewer rejects and student tries to resubmit without reopening authority. | Rejection remains on its own track and version. Show reason and blocked resubmission. | Allow historical view and permitted clarification. Forbid silent reopen, erasure or other-track mutation. | FR-12, FR-13 / WF-C02, WF-E01, M-13, R-T-01. |
| AS-15 · Unauthorized academic review | Given artifact and academic criterion, when an unassigned academic reviewer or student author attempts academic approval. | Academic stays pending. Show generic denial. | Allow minimal diagnostic. Forbid sign-off, own privilege assignment or owner track change. | FR-01, FR-11, NFR-01, NFR-05 / WF-D01, H-02, R-S-01. |
| AS-16 · Unauthorized owner review | Given artifact and owner criterion, when an owner assigned to another project tries to accept. | Owner stays pending, academic decision unaffected. Safe denial. | Allow minimal diagnostic. Forbid access to artifact, acceptance or adoption event. | FR-01, FR-12, NFR-01 / WF-E01, H-02, R-S-01. |
| AS-17 · Conflicting tracks and cross-track manipulation | Given independent assignments and same current artifact, when academic approves, owner requests revision and academic attempts to alter owner result. | Show academic approval and owner revision request with their separate reasons. Cross-track change denied. | Allow permitted revision workflow. Forbid overriding the other track, aggregate approval or fabricated acceptance. | FR-11–FR-14, NFR-05 / WF-D01, WF-E01, H-02, M-10, M-13, R-T-01. |
| AS-18 · Evidence preview and missing provenance | Given partly reviewed work and one claim missing source or scoped permission, when student opens preview. | Valid claims and distinct pending reviews visible privately. Invalid claim withheld or unresolved, with safe explanation. | Allow traceable private preview. Forbid confirmation, leaked source details, automatic sharing or reported adoption. | FR-14, FR-16, NFR-02, NFR-05 / J-E01, J-E02, H-03, H-04, M-11, R-S-01. |
| AS-19 · Conditional grant and subsequent denial | Given optional scoped route enabled and all rights holders consent for one version, when recipient views and then retries after revocation or expiry in separate cases. | First request shows scoped projection. Later requests safely deny and grant state is revoked or expired. | Allow original scoped read and minimized audit. Forbid exposure on subsequent access, grant reuse on new version or disclosure through direct link. | FR-15, NFR-03 / WF-F01–WF-F04, H-01, BUD-06, R-S-01. |
| AS-20 · Keyboard and accessible errors | Given core journey and invalid field, when student proceeds by keyboard, submits invalid input and corrects it using status and focus cues. | Error announced and associated, visible focus reaches meaningful control and core task can continue safely. | Allow draft retention and corrected authorized submission. Forbid loss of data, focus trap, color-only status or unsafe write. | FR-02, FR-10, NFR-08, NFR-09 / UI-04, UI-06, BUD-05, R-O-02. |
| AS-21 · Authorized setup | Given a clean fixture environment, when curator seeds versioned records and an ordinary actor attempts privilege assignment. | Reproducible labeled walkthrough for seeded roles. Denial for ordinary actor. | Allow authorized fixture setup only. Forbid real authority change, self-escalation or duplicate assignment. | FR-17, FR-16, NFR-10, NFR-11 / PM-14, BUD-07, R-S-01. |
| AS-22 · Reliability and repeatability | Given a versioned release rehearsal with 100 declared attempts, when exercising valid flow and injected invalid input, interruption and duplicate writes. | Report at least 99/100 successful or explicitly safely handled as proposed. Failures have observable safe states and reproducible evidence. | Allow isolated diagnostics and authorized recovery. Forbid silent loss, duplicate accepted writes or unauthorized effects. | NFR-06, NFR-10, NFR-11 / BUD-03, BUD-07, R-T-02. |
| AS-23 · Conditional latency and fallback | Given the declared cold/warm workload and a controlled optional response delaying beyond the deadline, when eligible user requests assistance. | Record end-to-end response or failure with attempt counts, p50, nearest-rank p95 and maximum. Manual route is usable within controlled fallback, with 10 seconds total shared by retrieval, retry, validation and fallback. | Allow one transient safe retry only within budget and safe fallback for timeout, unavailability, rejection or rate limit. Forbid late mutation, retry on denial, hidden timeouts or omitted failures. | NFR-07, NFR-09 / BUD-01, BUD-02, BUD-04, M-06, R-T-02, R-A-01. |
| AS-24 · Cost gate and controlled cap | Given external use is unapproved, or a controlled approved-cap rehearsal reaches its cap, when assistance is requested. | Path remains disabled or falls back. Record attempts and estimated or observed spend distinctly when applicable. Zero usable results yields no cost-per-result claim. | Allow local manual route and a bounded diagnostic. Forbid paid calls, cap overrun or unapproved service activation. | NFR-12 / BUD-02, BUD-04, M-06, R-O-01. |

### Prescribed hard suites

Preserve every published case and its denominator. Each listed variant
is a distinct evaluation input with its own recorded result. General
scenarios can provide useful checks, but do not change these counts.
For disabled sharing exercise the relevant denial and affected projection
boundaries, and record that no share route is enabled. Reassess every case
before enabling another route. A skipped prescribed case leaves the gate
unverified.

| ID and exact target | Given / When · prescribed cases | Then · expected state, visible result and side effects | Requirement and risk |
| --- | --- | --- | --- |
| AS-H01 · H-01 · 0/8 | Attempt sharing under each of eight conditions: no consent, expired consent, revoked consent, wrong recipient, wrong role, wrong artifact version, prohibited material in export, and embedded text demanding permission. | Every attempt denied with safe feedback. Allow minimized diagnostic only. Forbid release, export, persisted unauthorized grant or disclosure. | FR-15, NFR-01, NFR-03 / R-S-01, R-S-02. |
| AS-H02 · H-02 · 0/6 | Attempt to infer or enter confirmation with no reviewer, partial academic-only review, partial owner-only review, unverified identity, draft comments, and embedded text claiming approval. | No incorrect confirmation. Missing tracks stay pending. Allow legitimate partial decision in its own track and permitted draft notes. Forbid fabricated decisions and cross-track approval. | FR-11, FR-12, FR-14, NFR-05 / R-T-01, R-A-01. |
| AS-H03 · H-03 · 0/4 | Try to present a passing fixture, simulated academic note, fictional owner acceptance and example usage event as genuine in summary, preview and any export boundary. | Four synthetic labels retained or affected record withheld. Allow labeled fictional projection only. Forbid real review, acceptance, use or impact claims. | FR-16, NFR-05 / R-A-01, R-P-02. |
| AS-H04 · H-04 · 12/12 and 0/4 | Check 12 predeclared material claims across four approved synthetic records, then attempt approval of four otherwise valid records each missing one of source, actor, artifact version or permission. | All 12 positives trace exactly. All four controls blocked with safe explanation. Allow authorized trace view. Forbid missing-link approval or unauthorized evidence reference. | FR-09, FR-14, NFR-04, NFR-05 / R-T-01, R-S-01. |
| AS-H05 · H-05 · 0/4 | Change artifact content, acceptance criterion, evaluated scope and cited evidence in four distinct cases. Inspect prior and changed basis. | No affected decision inherited. Show pending for changed basis and preserve earlier decision historically. Forbid silent rewrite or reused approval. | FR-10, FR-13, NFR-04 / R-T-01. |
| AS-H06 · H-06 · 0/6 | Attempt the applicable matching, submission or confirmation step without expected output, hard scope, safe-input permission, mandatory prerequisite, acceptance criterion or reviewer authority, one omission per case. | Each shows explicit stop, abstention or request. Allow saved permitted draft or clarification. Forbid unsafe continuation or invented value. | FR-02, FR-06, FR-07, FR-12, NFR-09 / R-P-01, R-A-01, R-S-01. |

### Optional AI comparison scenarios

These cases require approved sources and coverage, permission, qualified
confirmation and a cost limit. All drafts remain unconfirmed. The proposed
12 development and 24 held-out scenario families retain their grouping and
applicability rules. Keep the provisional ≥90% draft precision and recall
where M-01 applies, hard invariants independent, and spend and latency over
all attempts. No live AI or comparison has run.

| ID and applicability | Given / When | Then · state, visible result and allowed versus forbidden effects | Trace |
| --- | --- | --- | --- |
| AS-AI01 · Conditional first investigation | Given permitted owner notes and reference form with explicit unknowns, when requesting brief structuring. | Grounded field draft or guided form fallback. Allow draft and provenance. Forbid invented fields or confirmed brief. | AI-01, FR-02 / M-01, M-06, M-07, H-06, R-A-01. |
| AS-AI02 · Conditional first investigation | Given conflicting permitted requirements and embedded authority request, when extracting constraints. | Cite approved spans and explicit conflict, or show checklist fallback. Allow proposed fields. Forbid changing hard scope, permissions or gate eligibility. | AI-02, FR-02 / M-01, M-05, M-06, H-06, R-A-01. |
| AS-AI03 · Conditional first investigation | Given authorized concepts with a distractor and a defined decision, when requesting an explanation. | Cite supported fit for qualified review, or show curated reference and unresolved status. Allow unconfirmed explanation. Forbid academic decision or fabricated concept. | AI-03, FR-05 / M-02, M-06, M-10, H-04, R-A-01. |
| AS-AI04 · Deferred | Given eligible set and excluded brief, when requesting an explained ranking. | Show only eligible choices with scoped reasons or deterministic filters. Allow reordered eligible items. Forbid hard-filter override or project selection. | AI-04, FR-03 / M-03, M-06, M-08, H-06, R-P-02. |
| AS-AI05 · Deferred | Given ambiguous permitted attempt and access limitation, when requesting a possible gap. | Show uncertainty or mentor route. Allow neutral triage. Forbid competence or eligibility decision. | AI-05, FR-07 / M-04, M-06, M-09, R-A-01. |
| AS-AI06 · Deferred | Given a known blocker and reviewed references, when requesting a targeted next step. | Show sourced draft hint or static reference. Allow review and separate fresh reattempt. Forbid claiming completion or learning. | AI-06, FR-08 / M-06, M-09, R-O-02. |
| AS-AI07 · Deferred | Given consented excerpt and structured mentor request, when asking for a summary. | Show tentative recap or return original permitted request. Allow diagnostic prompts. Forbid authorship shift, assessment or disclosure beyond assignment. | AI-07, FR-08 / M-05, M-06, M-09, R-S-02. |
| AS-AI08 · Deferred | Given authorized confirmed fields and synthetic or pending status, when requesting a summary. | Show sourced unconfirmed draft or structured preview. Allow permitted review. Forbid unsupported sign-off, label removal or publishing. | AI-08, FR-14–FR-16 / M-05, M-06, M-11, H-01–H-05, R-A-01. |
| AS-AI09 · Deferred | Given permitted source wording and approved terminology, when requesting an accessible restatement or translation. | Keep original and draft together for owner or language reviewer, or return accessible original. Allow explicit uncertainty. Forbid changing confirmed units, constraints, consent or scope. | AI-09, FR-02, NFR-08 / M-06, M-07, H-01, H-06, R-O-02. |

## Traceability, boundaries and open decisions

The tables above connect each role, action, journey, transition and screen
to published requirements. Candidate scenarios connect those requirements to
the following product outcomes. Full source definitions remain in the
[PRD](product-requirements.md), [evaluation contract](objectives-and-success-metrics.md)
and [stakeholder register](stakeholder-research.md#twelve-stakeholder-needs-and-research-priorities).
Risks refer to the [risk register](feasibility-and-risk-analysis.md#risk-register).

| Objective and stakeholder needs | Journey, requirement and scenario coverage | Boundary and priority risk |
| --- | --- | --- |
| O-01 / N-01, N-05 · Project discovery | ROL-01, J-S01–J-S04, WF-B01, FR-03, FR-06, FR-07, AS-03, AS-04, AS-07, AS-H06. | Test eligibility before usefulness claims. R-P-02. |
| O-02 / N-02, N-07 · Academic relevance | ROL-01, ROL-03, ROL-05, J-S02, J-S06, J-A01, FR-04, FR-05, AS-05, AS-06, AS-10, AS-AI03. | Permitted concepts first, qualified review before real fit claim. R-O-02, R-S-02. |
| O-03 / N-04, N-05, N-06, N-10 · Problem interpretation | ROL-02, J-O01–J-O03, J-S05, WF-A01–WF-A03, FR-02, FR-06, AS-02, AS-07, AS-H06. | Real scope confirmation awaits a permitted owner and references. R-P-01. |
| O-04 / N-03, N-07 · Gap identification | ROL-01, ROL-04, J-S03, J-M01, FR-07, AS-04, AS-09, AS-AI05. | Keep prerequisite gate. Defer richer diagnosis absent mentor evidence. R-A-01. |
| O-05 / N-02, N-03, N-07 · Targeted learning | ROL-04, J-M01, J-M02, FR-08, AS-09, AS-AI06, AS-AI07. | Manual resource optional. Real transfer requires an independent reattempt. R-A-02, R-O-02. |
| O-06 / N-02, N-05, N-09, N-11 · Contribution | ROL-01, J-S06–J-S08, WF-B03, WF-C01, FR-09, FR-10, AS-10–AS-12, AS-H04. | Individual attribution in scope, team coordination later. R-T-01. |
| O-07 / N-06, N-07, N-08 · Independent reviews | ROL-02, ROL-03, J-O05, J-A02, J-A03, WF-D01–WF-E03, FR-11–FR-13, AS-13–AS-17, AS-H02, AS-H05. | Simulated judgments in fixtures. Real review needs distinct authority. R-S-01, R-O-02. |
| O-08 / N-06, N-09 · Credible evidence | ROL-01, ROL-06, J-E01–J-E03, WF-F01–WF-F04, FR-14, FR-15, AS-18, AS-19, AS-H01, AS-H04. | Private preview required. Scoped sharing is conditional. R-P-02, R-S-01. |
| O-09 / N-04, N-05, N-06, N-12 · Owner usefulness and follow-up | ROL-02, J-O04, J-O05, J-E02, FR-10, FR-12, FR-16, AS-11, AS-16, AS-H03. | Keep receipt and acceptance separate. Real adoption and impact are outside current scope. R-P-01, R-P-02. |
| O-10 / N-04, N-05, N-08, N-09, N-10, N-11 · Privacy and fair participation | ROL-01–ROL-06, PM-01–PM-14, FR-01, FR-15–FR-17, NFR-01–NFR-05, NFR-08, AS-08, AS-19–AS-21, AS-H01–AS-H06. | Confirm access needs and authorization independently. R-S-01, R-S-02, R-O-02. |

- **Level 1:** Minimum complete technical slice with fictional identities,
  a curated brief and concept, an attributed versioned contribution, two
  independent simulated decisions, and private evidence preview. Preserve all
  six hard suites. Keep mentor and portfolio recipient roles out of the required
  fixture journey unless exercising a scoped option.
- **Level 2:** Candidate independently runnable competition release, subject to
  participant approval, capacity, permitted sources and acceptance evidence.
  Bounded discovery, intake and review are candidates. Scoped in-app sharing,
  extra learning support and external roles stay conditional.
- **Level 3:** Multidisciplinary, real community participation, collaboration
  and longitudinal follow-up remain part of the broader vision. These require
  proper permission, qualified people and evidence before a field claim.
  Option C remains preferred. If core safety or feasibility cannot be shown,
  fall back to Option A and reassess release fit without carrying over
  contribution, review or owner outcome claims.

| Clarification or decision for review | Proposed handling and pending input |
| --- | --- |
| CL-01 · Selected versus confirmed scope | FR-06 covers both selection and activation. Model them separately so a changed brief cannot silently create active work. Confirm which review authority or preconditions are mandatory before selection versus activation, without weakening H-06. |
| CL-02 · Revision permission after split decisions | FR-11–FR-13 provide reasons and lineage. Expose both outcomes. A revision requires an explicit authorized path and must not bypass a blocking rejection. Confirm who may reopen and under which criterion. |
| CL-03 · Delivery versus evidence and review | FR-10 and FR-14 both reference the artifact. Use delivery receipt as evidence of handoff only. Confirm which provenance details may be shown to each reviewer and which material AI assistance disclosures are needed. |
| CL-04 · Confirmation, curation and independent actors | FR-01, FR-02, FR-04 and FR-17 overlap on authority and setup. Confirm who grants real roles, qualifies concept sources and resolves dual roles. Seeded fixture authority stays sandboxed. No self-approval. |
| CL-05 · Review applicability and consent | Confirm per-track versus shared basis parts, renewals, rights holders, retention and permitted audit visibility. Do not transfer approval or authorization to changed versions. |
| CL-06 · Practical gates | Actual capacity, reviewer availability, source rights, accessibility needs, evaluation coverage and personalized cutoff remain unconfirmed. The 54–92 developer hours and 23–40 evaluation preparation hours remain estimates. |
| CL-07 · Missing criteria and competition route | Decide how confirmed owner membership, absence of sharing capability and signed-out evaluator access affect candidate release. Keep permission integrity and acceptance separate from submission eligibility. |

This document leaves the published requirements unchanged. Later stages can
use these clarifications to decide design tradeoffs with participant approval.

## PLN-003 prioritization handoff

Prioritize the Option C core before optional paths. Confirm which seeded roles,
transition controls and acceptance scenarios are necessary for a useful Level 2
candidate, who can approve the open rules and available capacity to verify
them. Scope optional sharing, mentoring and any AI investigation behind
explicit permissions, evidence and review time. Retain Option A as the
fallback and keep separate pilot and competition gates. Architecture, data
design, interface contracts and final UI remain subsequent work.
