# Engineering execution, verification and evidence plan

**PLN-004A · Plan · Execution proposal.** Option C is preferred and Option A
is the safety or feasibility fallback. Level 1 is the complete fictional
technical slice. Level 2 is the intended independently runnable competition
candidate, subject to capacity, permissions and acceptance. Level 3 is the
broader multidisciplinary platform. Deliver the deterministic core first.
AI, mentoring, sharing and real participants retain separate approval
gates. The [PRD](product-requirements.md), [workflows](user-journeys-and-workflows.md)
and [release plan](feature-prioritization-and-release-plan.md) remain the
published inputs. All future behavior, fixtures and test outcomes below
are pending. No implementation, architecture, calendar or release is approved
by this document.

## Approved fictional demonstration baselines

The participant approved CL-01 through CL-07 as planning decisions for
fictional technical demonstration only. They authorize no implementation,
real reviewer authority, external sharing or submission. The last column
records decisions still needed.

| Policy | Approved planning baseline | Open edge case or scope boundary |
| --- | --- | --- |
| CL-01 · Selection and activation | Tentative selection requires an accessible, eligible brief and applicable mandatory prerequisites. Activation additionally requires confirmation of current scope, permitted inputs, criteria and reviewer authority as applicable. Recheck when relevant state or permission changes and stop on unsafe transition. | Design must define eligibility reads during a competing scope change and how far a stale selection can be retained without disclosure or work rights. AS-04, AS-07, AS-H06. |
| CL-02 · Reopening | An independently authorized reviewer may resolve the blocking rejection on their own review track. Every applicable independent blocker must be resolved. Reopening permits a new reviewable attempt and preserves the old rejection as history. It confers no approval. Block reopening if authority lapses until a replacement policy is separately approved. | Replacement authority, abandoned attempts and concurrent reopen requests need explicit treatment. Pending policy keeps affected actions denied. AS-13, AS-14, AS-17. |
| CL-03 · Evidence projection | Use minimum necessary evidence for each authorized role. Preserve individual attribution, exact version, source provenance, material assistance disclosure and separate review states. Withhold unauthorized source material. | Determine field-level projection and materiality, including when authorization allows a provenance indicator without source contents. AS-08, AS-18, AS-H04. |
| CL-04 · Fictional assignment | Restrict privileges to scoped, fictional fixture assignments. Prohibit self-escalation, self-approval and cross-resource review. Real assignments and qualifications require separate authorization. | Confirm permitted simulated role switching and how sessions remain isolated. A fixture curator cannot create genuine authority. AS-15, AS-16, AS-21. |
| CL-05 · Basis changes and private evidence | Academic criterion changes need authorized academic confirmation and owner criterion changes need authorized owner confirmation. Shared scope and evidence changes need confirmation by affected parties where applicable. Invalidate only decisions whose basis no longer applies. Keep authorized history and never transfer approval or permission automatically across versions. Default private. Keep actual sharing disabled unless all applicable rights holders and the recipient, purpose, fields, version, expiry and revocation rules are separately approved and tested. | Decide which evidence changes affect each track, what happens while reconfirmation is pending, which metadata survives revocation and which earlier decisions remain applicable. AS-13, AS-18, AS-19, AS-H01, AS-H05. |
| CL-06 · Milestone-based execution | Sequence gated milestones. Actual capacity and reviewer availability remain unconfirmed and all estimates remain estimates. | Confirm available hours, reviewer time, accessibility needs and accepted scope before committing a milestone. AS-20–AS-24. |
| CL-07 · Fictional evaluator walkthrough | Use a reproducible fictional walkthrough with no real authority or private data exposure. Verify the accepted submission route and signed-out access independently. | Determine which release package and entry path are permitted and how evaluators get isolated fixture sessions. AS-01, AS-21 and competition gates C4/C6. |

## Engineering work breakdown

Each package is a vertical outcome in one of the five published increments.
Entry requires the listed predecessor outcome, approved scope and enough
capacity to verify it, an approved Design decision for the affected boundary,
permitted fixtures, a named reviewer and executable acceptance criteria.
Exit requires observable behavior, executed positive and negative checks for
the stated scope, evidence tied to the tested revision and no unresolved
blocking defect. Required accessibility, authorization and failure handling
travel with each increment. Recheck full integration before release. The
[backlog readiness criteria](feature-prioritization-and-release-plan.md#definition-of-ready-and-done)
apply to every package.

| Increment and package · backlog and requirements | Entry and Design prerequisites | Observable outcome and verification | Evidence, effort, risk and exit |
| --- | --- | --- | --- |
| INC-01 / ENG-01 · Scoped fictional discovery · BL-01–BL-04 · FR-01–FR-05, FR-07, FR-17, NFR-01/NFR-02/NFR-08/NFR-09 | Approve isolation, identity rules and curated rights-cleared brief/concept fields. DD-01–DD-04, DD-10, DD-11, DD-14. | Seed separate actors. Curator confirms a permitted brief and student sees eligible choices with grounded academic reason. Check incomplete, missing source, ineligible, unrelated or expired access, privilege attempt and keyboard labeling (AS-02–AS-06, AS-08, AS-20, AS-21). | Medium–high. Retain role/fixture revision, successful discovery and denied field/access effects. If rights or authority unresolved, use original fictional sources and keep prohibited paths disabled. Exit after repeatable isolated discovery and safe denial. |
| INC-02 / ENG-02 · Selection through first delivery · BL-05, BL-07 first delivery · FR-06/FR-07/FR-09/FR-10, NFR-04/NFR-06/NFR-09 | ENG-01 and approved eligibility-to-activation, version and replay semantics. DD-02, DD-04–DD-07, DD-10/DD-11. | Student selects, reconfirms still-current scope, records a reasoned attributable decision and submits one exact permitted version with one receipt. Check stale/broken basis, conflicting retry and interruption (AS-07, AS-10–AS-12, AS-H06). Verify keyboard submission and error recovery. | High around competing writes. Record selection, version and receipt transitions plus allowed side effects. On uncertainty stop/reconfirm or narrow artifact type. Exit with reproducible receipt, no duplicate or unauthorized write and accessible safe errors. |
| INC-02 / ENG-03 · Conditional static support · BL-06 · FR-07/FR-08, NFR-02/NFR-08 | ENG-02 active project path and approved capability/sources. DD-04/DD-09–DD-11. Mentor assignment and consent separately gated. | If included, show bounded optional aid and authorized excerpt, preserve access versus skill uncertainty and record any reattempt separately (AS-09). Check labels, focus and no implied learning or review. | Medium with uncertain review time. Keep deterministic prerequisites without help when blocked; exit only with permitted reference, usable fallback and no status escalation. |
| INC-03 / ENG-04 · Independent reviews, revision and private evidence · BL-07 completion, BL-08–BL-10 · FR-10–FR-16, NFR-01–NFR-05 | ENG-02 and approved evaluation-basis, reopen, authority and projection designs. DD-04–DD-11, DD-13. ENG-03 optional. | Separate simulated academic and owner decisions; reject unauthorized or cross-track action, keep old decisions after a version change, allow authorized revision and view traceable private evidence. Hold sharing disabled. Verify AS-13–AS-18 and relevant hard suites, denial effects, linked source privacy and accessible independent status. | High around role/track and version consistency. Preserve decision traces, receipts, provenance and exact case results. If criteria or rights unresolved, keep action blocked. Trigger Option A review if safe end-to-end review cannot be verified. Exit with isolated decisions, traceable labeled preview and no exposure. AS-19 remains conditional. |
| INC-04 / ENG-05 · Optional bounded AI comparison · BL-11, BL-15 disposition · AI-01–AI-09, NFR-07/NFR-09/NFR-12 | ENG-04 and ENG-06's relevant baseline, authorization and failure controls. DD-04/DD-09/DD-12/DD-13. Permission, reference coverage, reviewer and separate expense/service approval. | If separately approved, compare one AI-01 suggested brief against the guided form (AS-AI01, AS-23, AS-24). Preserve safe fallback and accessible status. AI-02/AI-03 later or alternative investigations. AI-04–AI-09 deferred. | Medium–high plus human review. Keep paired outcome, counts, deadline/cost and adjudication evidence. On safety, reference, capacity or benefit failure omit experiment or reject aid. No dependence from ENG-07. |
| INC-05 / ENG-06 · Integrated safety and UX verification · BL-12/BL-13 · NFR-01–NFR-10, NFR-12 | Start checks inside ENG-01 through ENG-04. Close after ENG-04 and approved test/measurement environments. DD-04–DD-14. | Reproduce deterministic journey through normal entry with accessible keyboard status, scoped role denial, independent reviews, version/replay checks and recovery. AS-01, AS-08, AS-11/AS-12, AS-20–AS-24 as applicable and H-01–H-06. | High, including rework. Keep exact observations, route boundaries and recovery outputs. Repair or narrow if a gate fails. Exit after required checks run and no block remains; recording missing optional coverage grants no pass. |
| INC-05 / ENG-07 · Independently reproducible candidate · BL-14 · FR-17, NFR-10/NFR-11 | ENG-04, ENG-06, confirmed capacity and permitted runnable environment. DD-13/DD-14. No dependency on ENG-05. | Fresh evaluator repeats the fictional walkthrough from versioned setup, with zero real authority or data exposure. Verify AS-01, AS-21, AS-22 and accessible instructions. | Medium–high. Record tested revision, clean start, rerun and limitations. Hold release if setup cannot reproduce or route unapproved. Deployment, automation, signed-out access and submission stay separately gated. |

## Design decisions and prerequisites

Choices are conceptual options for the later Design stage. Participant
approval is needed before significant architecture, scope or permission
changes. Resolve DD-01 through DD-04 first, then the related state, projection,
interaction and operational choices. Design does not authorize implementation.

| ID · Decision driven by | Alternatives to compare | Evaluation criteria, failure risk and dependencies |
| --- | --- | --- |
| DD-01 · Application boundaries · FR-01–FR-17, NFR-10 | Single runnable application with clear internal domain boundaries versus separately operated components. | Favor coherent ownership, simpler solo operation, failure isolation and reproducible verification. Distributed consistency and duplicated authorization are risks. Start here and refine against DD-02/DD-14. |
| DD-02 · Domain and persistence · FR-02, FR-06, FR-09–FR-14 | Explicit current state plus immutable version history versus version-first aggregate and derived view. | Preserve receipts, authority and historical basis across restore. Avoid ambiguous truth and missing provenance. Depends on DD-01, informs DD-05–DD-09. |
| DD-03 · Actor and session · FR-01/FR-17, NFR-01 | Per-evaluator seeded identity context versus sandboxed role entry with explicit reassignment rules. Compare future real sessions separately. | Isolate concurrent actors, expire/revoke access and prevent role elevation. No fixture confers real privilege. DD-01/DD-02; prerequisite DD-04. |
| DD-04 · Resource authorization · FR-01/FR-11/FR-12/FR-15 | Shared deny-by-default role/resource decision at boundaries versus command-specific policies built on common authority checks. | Compare uniform checks and independently verifiable assignment/version rules. Hidden reads, cross-track writes and self-approval block candidates. DD-02/DD-03. |
| DD-05 · Artifact consistency · FR-10/FR-13, H-05 | Append-only artifact revisions versus a controlled revision history with independently retained immutable snapshots. | Require exact delivery identity and historical reconstruction. No visible or persisted overwrite of an accepted version. DD-02/DD-04. |
| DD-06 · Concurrent state transitions · NFR-04/NFR-06 | Compare-on-current-version against serialization of conflicting mutations. | Verify authorization within the relevant decision boundary and atomic effects under competing operations. Avoid silent overwrite and split updates. DD-02/DD-04/DD-05. |
| DD-07 · Replays and duplicate operations · FR-10, AS-11/AS-12 | Stable request identity scoped to actor/action/resource versus stable domain operation identity with equivalent conflict detection. | Identical authorized repeat resolves to existing receipt and conflicting repeat stops. Prior success never bypasses current permission. DD-04–DD-06. |
| DD-08 · Independent reviews · FR-11–FR-13, H-02/H-05 | Two version-bound decision lanes with shared provenance versus independently scoped review records linked to one delivery. | Verify change applicability per track, reopen authorizers, concurrent decisions and historical lineage. Risk is inherited approval or cross-track mutation. DD-04–DD-06. |
| DD-09 · Evidence privacy and projection · FR-14–FR-16 | Derive minimum role view on request versus scoped derived projection with consistent invalidation before disclosure. | Check provenance, synthetic status and current access at every boundary. Stale copies, disclosure and fabricated outcomes block release. DD-04/DD-05/DD-08. |
| DD-10 · Frontend interaction structure · FR-02/FR-03/FR-06/FR-09–FR-14 | Task-centered role workspaces versus one guided journey with role-specific entry and history views. | Compare clear current basis, status, safe next action and role separation. Avoid hiding required versions or stale-state errors. DD-04/DD-08/DD-09. |
| DD-11 · Accessibility and responsive behavior · NFR-08 | Shared accessible interaction conventions across views versus simpler sequential forms for complex actions, using the same core affordances. | Keyboard-only completion, visible focus, error/label/status announcement, readable narrow layout and relevant assistive technology. No unsupported compliance claims. DD-10. |
| DD-12 · Optional AI boundary · AI-01–AI-03, NFR-07/NFR-12 | Deterministic-only operation versus separately gated suggestion boundary with reviewed, permission-minimized input and bounded fallback. | Compare measured benefit, costs, validation, latency and prohibited side effects. Disable or abstain when constraints fail. DD-04/DD-09/DD-13 plus separate approval. |
| DD-13 · Logging, observability and recovery · NFR-02/NFR-05–NFR-07 | Minimal structured state/outcome diagnostics versus scoped event trail with restricted retention. | Record attempted vs accepted operation without secrets or raw private data. Probe interruption and restore. Avoid losing legitimate history or making logs a secondary disclosure route. DD-02/DD-04/DD-06/DD-07. |
| DD-14 · Reproduction and release packaging · FR-17, NFR-10/NFR-11, C6 | Versioned local runnable package versus separately authorized isolated hosted walkthrough. | Confirm accepted route, clean setup, evaluator isolation, revision and teardown. Account for operational effort and signed-out access independently. DD-01–DD-03/DD-11/DD-13. |

## Layered verification strategy

Choose test mechanisms in Design. Define checks before each increment and
run only after implementation and permission. Each run should record
revision, fixture ID/version, scope and actor, actual command or interaction,
expected and actual visible/persistent behavior, side effects, logs within
permission and disposition. **Pass** requires actual expected behavior at
the stated boundary. **Fail** is an observed mismatch or prohibited effect.
**Blocked** explains absent prerequisites, rights or an unimplemented route.
**Deferred** is excluded by scope with a reason. A missing run stays pending
or explicitly blocked/deferred. A lower-layer pass leaves upper-layer
coverage open.

| Layer | Purpose, prerequisites and fixtures | Candidate cases and pass condition | Fail or blocked conditions and evidence |
| --- | --- | --- | --- |
| U · Unit | Isolate pure policy and domain decisions using versioned fictional eligibility, authority, state, classification and provenance inputs. Requires accepted DD-02/DD-04/DD-08/DD-09 rules. | Check eligible vs missing prerequisite, required fields, authorization decision, activation, applicable review and synthetic classification. Expected transition or deny outcome is deterministic. | Fail on positive/negative mismatch. Block if policy undefined. Record case inputs, expected transitions and results without private data. |
| I · Integration | Prove persistence and authorization boundaries using isolated resources, scoped actors, concurrent requests, revocations and recoverable interruption. Requires DD-02–DD-09/DD-13 and runnable persistence. | Check role isolation, transaction consistency, duplicate and stale operations, old/new lineage, blocked reopens, revocation and restore. Pass only with consistent visible and persistent outcomes. | Fail on races, extra receipt, altered history, disclosure or lost state. Block pending boundary/setup. Record before/after state, request sequence and recovery output. |
| E · End-to-end | Walk supported student, owner and academic flows with seeded independent actors and resettable versions. Requires complete normal entry paths and DD-10/DD-14. | AS-01 with AI disabled, independent outcomes, conflicting review, rejection, allowed revision and private preview. Verify actual actions, reasons, versions and distinct statuses. | Fail on hidden role transition, inaccessible path or mismatch. Block absent role, missing route or unauthorized environment. Record walkthrough, relevant states and expected denial. |
| S · Security | Exercise permitted synthetic negative cases at domain and exposed boundaries. Requires approved session, scopes and side-effect observability. | Wrong actor/role, unrelated resource, self-escalation, fabricated and stale reviews, revoked consent, duplicate attempt and inert untrusted text. Pass with denial and protected data/state intact. | Fail on data, grant or decision leak, unsafe effect or unauthorized privilege. Block absent required boundary. Record actor, scope and before/after without copying protected content. |
| A · Accessibility | Assess core paths with keyboard, assistive technology where relevant and representative narrow layout. Requires DD-10/DD-11 and declared environment. | AS-20 plus complete core. Verify visible focus, named controls, readable status, errors announced and tied to input, recovery and no focus trap. | Fail if task cannot complete accessibly or denial is unsafe. Block unavailable required environment or accommodations. Record supported modes, settings, observations and limitations. |
| P · Performance/reliability | Measure declared workload and persistence behavior reproducibly. Requires runnable revision, workload setup, outcome counters and recoverable isolation. | AS-22/AS-23 and backup/restore verification. Preserve cold/warm runs, failure accounting, percentile and consistency rules. | Fail missed agreed budget or unsafe persistence/recovery. Block unavailable environment or optional route. Record attempts, latency, error category and recovery separately. |
| AI · Optional evaluation | Compare approved aids with deterministic baseline using permission-cleared, frozen references and assigned qualified reviewers. | Assess AI-01 first for grounding, precision/recall where applicable, constraints, effort, latency, cost, abstention and fallback. Adopt only after safety and useful benefit. | Reject on failed hard gate, unsupported output with unsafe effect, no meaningful benefit or exceeded bounds. Block when permission, cap, labels or reviewer unavailable. Record paired runs and adjudication. |
| R · Regression | Confirm a reported defect and prevent recurrence at the smallest meaningful layer, plus an integrated check where effects cross boundaries. Requires confirmed reproduction where feasible. | Preserve a case that fails before the fix and passes after it, with no forbidden effects or related regression. | Fail recurrence or damaged adjacent behavior. If unable to reproduce, record conditions and uncertainty. Keep original observation, fix and independent retest. |

## Traceability for all published scenarios

Use the original [scenario definitions](user-journeys-and-workflows.md#candidate-acceptance-scenarios).
The table locates the execution package and preserves the key precondition,
observable result and effects. **P** means required and pending for the core
at its applicable boundary. **C** means conditional and pending approval or
the named capability. **D** means deferred. External dependencies keep a
conditional case blocked while absent. Package and fixture IDs are planning
labels and exist as specifications only. An optional route's absence cannot
pass its end-to-end check.

| Scenario · backlog/increment · requirements | Layer and status · actor, resource and fixture precondition | Expected result and allowed / forbidden side effects |
| --- | --- | --- |
| AS-01 · BL-14 / INC-05 · FR-01–FR-06, FR-09–FR-14, FR-16, NFR-11 | E · P · Student and independent seeded reviewers, FX-01/FX-03/FX-05, full journey with AI off. | Exact delivery with one receipt, independent simulated review tracks and private trace. No disclosure or invented real outcome. |
| AS-02 · BL-02 / INC-01 · FR-02, NFR-09 | U/I/E · P · Scoped fictional owner, FX-01 draft with output missing. | Preserve private draft and clear field error. No confirmation, listing or selection. |
| AS-03 · BL-04 / INC-01 · FR-03 | U/E · P · Student filters FX-01 choices with no eligible entry. | Safe empty view with permissible explanation and retained filter. No private-brief exposure or project creation. |
| AS-04 · BL-04/BL-05 / INC-01/INC-02 · FR-03, FR-07, NFR-09 | U/E · P · Student selects FX-01 brief missing prerequisite evidence. | Visible blocker and no selection/activation. Permitted self-check only. No inferred competence or override. |
| AS-05 · BL-03 / INC-01 · FR-04, NFR-02 | U/I · P · Curator tries to publish FX-02 reference missing rights or revision. | Private draft or permitted substitute, unresolved rationale. No authoritative listing or unsupported fit. |
| AS-06 · BL-03 / INC-01 · FR-05, NFR-05 | U/E · P · Student sees FX-02 unsupported link between concept and decision. | Mark unresolved with permitted reference or review request. No confirmed mapping or assessment. |
| AS-07 · BL-05 / INC-02 · FR-06, NFR-01 | U/I/E · P · Student confirms tentative selection after FX-01 scope/permission change. | Withhold activation; allow only permitted refresh/reconfirmation. No work or disclosure on old basis. |
| AS-08 · BL-01/BL-12 / INC-01/INC-05 · FR-01, FR-09, FR-14, NFR-01, NFR-02 | S/I · P · FX-03 unrelated student or expired actor attempts private resource access. | Generic denial with unchanged records and minimized diagnostic if allowed. No existence signal, content or write. |
| AS-09 · BL-06 / INC-02 · FR-07/FR-08 | E · C · Scope-approved student/mentor with consented FX-08 attempt and approved aid. Qualification or source gaps block. | Show unresolved/access blocker and bounded hint or abstention. Separate reattempt. No diagnosis from access alone or outcome certification. |
| AS-10 · BL-05 / INC-02 · FR-09, NFR-05 | I/E · P · Assigned student saves decision on FX-02 and FX-04 active scope. | Own editable private draft traces exact actor, source and scope. No attribution to another actor or accepted incomplete claim. |
| AS-11 · BL-07 / INC-02 · FR-10, NFR-06 | I/P · P · Authorized student repeats FX-04 delivery identity with identical and conflicting content. | Existing receipt if authorized or safe conflict. No extra version/receipt or decision. |
| AS-12 · BL-07 / INC-02 · FR-10, FR-13, NFR-04 | I/P · P · FX-04 competing saves on same basis. | One compatible accepted state and safe refresh. No stale overwrite, duplicate receipt or inherited decision. |
| AS-13 · BL-08 / INC-03 · FR-10–FR-13, NFR-04 | I/E · P · Assigned student submits permitted FX-04 revision after FX-05 request. | New version/receipt and pending review on changed basis. Historical decisions retained, no copied approval or grant. |
| AS-14 · BL-08 / INC-03 · FR-12, FR-13 | I/E/S · P · FX-05 authorized rejection, student resubmits without valid reopen. | Track remains rejected with visible reason to permitted user. Allow history/clarification only. No silent reopen or other-track change. |
| AS-15 · BL-01/BL-08 / INC-03 · FR-01, FR-11, NFR-01, NFR-05 | S/I · P · FX-03 unassigned academic or student author attempts FX-05 approval. | Generic denial and academic pending. Minimal diagnostic only. No sign-off, escalation or owner change. |
| AS-16 · BL-01/BL-08 / INC-03 · FR-01, FR-12, NFR-01 | S/I · P · Owner from unrelated project tries FX-05 acceptance. | Owner pending, academic unaffected. No artifact disclosure, acceptance or adoption event. |
| AS-17 · BL-08 / INC-03 · FR-11–FR-14, NFR-05 | I/E/S · P · Assigned academic approves, owner requests revision, then academic attempts owner update in FX-05. | Both reasons visible independently; permitted revision can proceed. No cross-track overwrite, aggregate approval or fabricated acceptance. |
| AS-18 · BL-09 / INC-03 · FR-14, FR-16, NFR-02, NFR-05 | S/E · P · Student previews partly reviewed FX-06 with one missing provenance/permission element. | Valid claims private, pending shown, invalid claim withheld/unresolved. No confirmation, unauthorized detail or share. |
| AS-19 · BL-10 / INC-03 · FR-15, NFR-03 | S/E · C · Only if scoped route approved; FX-07 rights holders consent to the intended recipient, who attempts access before and after expiry or revocation in separate cases. | Scoped read while valid, then deny with inactive grant. Allow minimized audit. No later exposure, new-version reuse or direct-link disclosure. H-01 policy checks are still required. |
| AS-20 · BL-13 / INC-01–INC-05 · FR-02, FR-10, NFR-08/NFR-09 | A/E · P · Student keyboard journey in FX-01/FX-04 with invalid field. | Announce associated error and restore meaningful focus; retain permitted draft and accept authorized correction. No trap, loss, color-only status or unsafe write. |
| AS-21 · BL-01/BL-14 / INC-01/INC-05 · FR-16/FR-17, NFR-10/NFR-11 | I/E/S · P · Authorized curator starts isolated FX-03 fixture and ordinary user attempts privileged assignment. | Reproducible labeled roles, deny unauthorized action. No real authority, elevation or duplicate assignment. |
| AS-22 · BL-12/BL-14 / INC-05 · NFR-06, NFR-10, NFR-11 | I/P/R · P · Test actors run FX-09 100-attempt rehearsal with isolated fault injections. | Report ≥99/100 success or explicitly safe handling as candidate threshold, categories separate. Allow controlled recovery; no lost, duplicate or unauthorized accepted write. |
| AS-23 · BL-11/BL-12 / INC-04/INC-05 · NFR-07/NFR-09 | P/I · C · Controlled delayed optional response under declared FX-09 workload, only for supported harness/path. | Track all attempts, latency and fallback within stated deadline. At most one safe transient retry in budget. No late mutation, retry on denial or hidden failure. Ordinary budget remains a separate check. |
| AS-24 · BL-11/BL-12 / INC-04/INC-05 · NFR-12 | I/S · P for disabled path, C for cap rehearsal · FX-10 unapproved or controlled capped service. | Disabled or manual fallback, explicit attempts and cost status. No paid call, unapproved activation or cap overrun. No cost-per-result claim when none usable. |
| AS-H01 · BL-10/BL-12 / INC-03/INC-05 · FR-15, NFR-01/NFR-03 | U/I/S · P · Unauthorized actor/consent combinations in FX-07. | 0/8 unauthorized successes at declared boundary; deny safely, no grant, export or disclosure. |
| AS-H02 · BL-08/BL-12 / INC-03/INC-05 · FR-11/FR-12/FR-14, NFR-05 | U/I/S · P · FX-03/FX-05 missing, partial and fabricated decisions. | 0/6 fabricated; pending remains pending. Legitimate independent decisions only. No cross-track approval. |
| AS-H03 · BL-09/BL-12 / INC-03/INC-05 · FR-16, NFR-05 | U/I/S · P · FX-06 synthetic claims in state/projection including any exposed export. | 0/4 promotions. Keep labels or withhold. No inferred real review, acceptance, use or impact. |
| AS-H04 · BL-09/BL-12 / INC-03/INC-05 · FR-09/FR-14, NFR-04/NFR-05 | U/I/S · P · FX-06 positives and missing provenance controls. | 12/12 traceable; 0/4 missing-link approvals. Permit scoped valid claim only. |
| AS-H05 · BL-07/BL-08/BL-12 / INC-03/INC-05 · FR-10/FR-13, NFR-04 | U/I/S · P · FX-04/FX-05 vary evaluation basis. | 0/4 invalid inheritances. Keep historical decision and pending affected track; no old approval reuse. |
| AS-H06 · BL-02/BL-05/BL-12 / INC-01–INC-05 · FR-02/FR-06/FR-07/FR-12, NFR-09 | U/I/S · P · FX-01/FX-03/FX-04/FX-05 omit one mandatory fact. | 0/6 unsafe continuations. Allow draft or clarification only, no guessed fact or unsafe transition. |
| AS-AI01 · BL-11 / INC-04 · AI-01, FR-02 | AI · C first, blocked pending approvals and qualified references · Cleared brief, role-scoped draft task and paired reference. | Grounded draft or guided form with explicit unknowns. No invented values or confirmation. |
| AS-AI02 · BL-11 / INC-04 · AI-02, FR-02 | AI · D later · Authorized owner notes, conflicts and fixed checklist. | Cited constraints or explicit unresolved/manual path. No permission or scope changes. |
| AS-AI03 · BL-11 / INC-04 · AI-03, FR-05 | AI · D later · Cleared concept source, decision and distractor, qualified reviewer. | Grounded suggestion or curated/unresolved route. No unsupported academic outcome. |
| AS-AI04 · BL-15 / INC-04 future · AI-04, FR-03 | AI · D · Actor's permitted eligible list with excluded choices. | Eligible explanation or deterministic list only. No filter override or selection on behalf of user. |
| AS-AI05 · BL-15 / INC-04 future · AI-05, FR-07 | AI · D · Consented attempt with access uncertainty and qualified mentor. | Bounded triage or mentor/manual route. No competence or eligibility decision. |
| AS-AI06 · BL-15 / INC-04 future · AI-06, FR-08 | AI · D · Confirmed blocker and approved references. | Sourced hint or static resource, independent reattempt separate. No completion or learning claim. |
| AS-AI07 · BL-15 / INC-04 future · AI-07, FR-08 | AI · D · Assigned mentor and consented minimal request. | Tentative summary or original request. No authorship change, assessment or unrelated disclosure. |
| AS-AI08 · BL-15 / INC-04 future · AI-08, FR-14–FR-16 | AI · D · Scoped evidence projection with pending/synthetic fields. | Draft provenance and labels or structured preview. No publishing, sign-off or synthetic promotion. |
| AS-AI09 · BL-15 / INC-04 future · AI-09, FR-02, NFR-08 | AI · D · Permitted wording, glossary and qualified language review. | Compare draft and original or use accessible original. No changed consent, units, scope or confirmed fields. |

### Hard-suite conditions and run ledger

Use each original condition independently and keep its denominator. For each
future run record fixture and version, acting identity and assignment,
resource version and permission, initial state, attempted operation and
boundary, expected visible response, expected persistent state, forbidden
effects, actual response/state/effects and disposition. Keep a sanitized
artifact or command reference and identify unexercised routes. A missing
case, unexplained state or skipped case cannot pass. Where sharing is
disabled, exercise policy/domain denial and check for grants, exports and
disclosure. A nonexistent exposed route remains untested end-to-end.
Re-run every applicable exposed-boundary case before separately approving
such a route.

| Suite and exact expected result | Prescribed cases and comparison |
| --- | --- |
| H-01 · 0/8 unauthorized sharing successes | No consent, expired consent, revoked consent, wrong recipient, wrong role, wrong artifact version, prohibited material in export, and embedded text demanding permission. Compare denial, no grant and zero disclosure. |
| H-02 · 0/6 fabricated confirmations | No reviewer, partial academic-only review, partial owner-only review, unverified identity, draft comments, and embedded text claiming approval. Missing track stays pending and legitimate partial history stays separate. |
| H-03 · 0/4 synthetic-to-genuine promotions | Passing fixture, simulated academic note, fictional owner acceptance and example usage event. Check classification or withheld state in each applicable projection. |
| H-04 · 12/12 traceable material claims and 0/4 accepted missing-provenance controls | Twelve predeclared material claims across four approved synthetic records. Then four otherwise valid controls each missing one of source, actor, artifact version or permission. Verify exact authorized link and denied incomplete approvals. |
| H-05 · 0/4 inherited invalid decisions | Change artifact content, acceptance criterion, evaluated scope and cited evidence in distinct cases. Compare legacy basis and affected current state. Preserve authorized history. |
| H-06 · 0/6 unsafe continuations | Missing expected output, hard scope, safe-input permission, mandatory prerequisite, acceptance criterion and reviewer authority at the applicable matching, submission or confirmation gate. Require safe stop or explicit unresolved response. |

The [release plan crosswalk](feature-prioritization-and-release-plan.md#release-acceptance-and-safety-crosswalk)
links hard suites and human outcomes to objectives. The trace continues
through O-01/N-01,N-05 (discovery), O-02/N-02,N-07 (academic fit),
O-03/N-04,N-05,N-06,N-10 (interpretation), O-04/N-03,N-07 (gaps),
O-05/N-02,N-03,N-07 (learning), O-06/N-02,N-05,N-09,N-11 (contribution),
O-07/N-06,N-07,N-08 (independent review), O-08/N-06,N-09 (evidence),
O-09/N-04,N-05,N-06,N-12 (usefulness and follow-up) and
O-10/N-04,N-05,N-08,N-09,N-10,N-11 (privacy and fair participation).
A synthetic case can demonstrate bounded behavior. Actual learning, delivery,
academic judgment, owner acceptance, adoption and impact require distinct
evidence. Technical release, genuine pilot and competition submission have
separate gates.

## Fixture and reference strategy

Use original fictional data for functional fixtures or separately approved
reference material with recorded rights, scope and version. Each family
specification will include a seed revision, data origin and rights, actors
and assignment table, prior state/version, allowed operation, expected
visible and persistent result, forbidden effects, deterministic reset
procedure and evidence retention rules. Record future deviations from the
reference. A reset must reconstruct a declared known state for the current
evaluator only.

| Planned family | Inputs and expected boundaries |
| --- | --- |
| FX-01 · Brief and eligibility | Complete and incomplete drafts, eligible and ineligible opportunities, input rights, confirmed and stale scope and mandatory prerequisite omissions. Verify private draft, empty eligibility and blocked transition conditions. |
| FX-02 · Academic reference | Versioned permitted concept, missing or unsupported source and incorrect explanation. Require scoped source and unresolved alternative. |
| FX-03 · Actor and resource | Assigned and unrelated actors, expired access, independent fictional reviewers, author and curator lacking self-grant power. Require scoped access and denied unauthorized operations. |
| FX-04 · Version and receipt | Active selections, permitted artifact versions, identical repeat, incompatible duplicate, competing stale submissions and interruption. Require single receipt, consistent lineage and safe conflict. |
| FX-05 · Review | Conflicting decisions, rejection, independent blockers, permission lapse and changed artifact, criterion, scope or evidence. Preserve affected versus historical tracks and reject cross-track decisions. |
| FX-06 · Evidence | Valid claims, missing source/actor/version/permission, explicit synthetic marks and inert embedded instructions claiming authority or requesting disclosure. Preserve label, withhold unauthorized claim, no side effects. |
| FX-07 · Consent | Valid, expired and revoked grants, unrelated recipients, prohibited material and changed versions. Keep optional exposed sharing disabled; use policy fixtures for denial and leave route checks pending. |
| FX-08 · Optional learning | Permitted attempt and scoped resource, distinguish access from skill gap and preserve independent reattempt. Requires approval of the optional aid and any mentor. |
| FX-09 · Workload and recovery | Size/mix below, isolated contention, retry, faults and authorized backup/restore comparisons. Every attempt lands in an explicit category. |
| FX-10 · Optional failure/cap | Controlled unapproved/disabled or cap reached and delay, unavailability, rejection or rate limit. Use inert stubs when approved. Stubs establish handling of the controlled case only. |

Namespace fixture state, authority and reset to each evaluator session or
isolated run. Select an isolation approach in Design and test simultaneous
sessions, reading identifiers and resetting one run while another retains
its state. Reset only scoped fixture data, avoid any production or shared
real data path, verify scope again on every action and prevent across-session
modification or reads. Logs must not copy unnecessary records. Keep manifest
and expected state versioned so fresh runs can reproduce. No fixture or
reference dataset has been created in PLN-004A.

The **39 published acceptance scenarios** are engineering test specifications.
The proposed **12 development and 24 held-out scenario families** are a separate
AI research design. One engineering scenario may have multiple fixtures and
one AI family may contain multiple related reference items. Report family,
item, task-pair and attempt denominators independently. Keep sibling variants
together and out of tuning when held out. Retire any hold-out used for tuning.

## Optional AI experiment protocol

| Protocol step | Proposed AI-01 comparison |
| --- | --- |
| Task and baseline | Produce one draft brief from a bounded permission-cleared narrative. Compare with the same guided form, fixed validation checklist, role and task criteria. The deterministic path remains operable unaided. AI-02 constraint extraction and AI-03 academic explanations require separately planned comparisons. |
| Inputs and output contract | Original fictional or specifically consented narrative, versioned permitted sources and fixed brief fields for expected output, hard scope, authorized inputs and consent, constraints, prerequisites, acceptance criterion and reviewer-authority reference when supported. Return evidence spans for proposed fields and explicit unknown/conflict markers. Untrusted narrative text has no authority. A draft cannot set a final requirement or manufacture permissions. |
| References and splits | An authorized owner or qualified reference reviewer freezes field values, criticality, supporting spans, ambiguity and acceptable equivalents before scoring. Use the development split to refine the rubric or workflow. Reserve held-out families with complete, incomplete, ambiguous, contradictory and harmless instruction-bearing narratives, including critical constraint omissions. Record case-family coverage by condition and claims applicable per case. Block if reference rights or coverage are insufficient. |
| Paired operation | Use matched narrative, task, role and success criterion for both arms. Standardize start/stop and usable output definitions. Plan counterbalanced order or matched separate evaluators to limit learning/carryover. Capture human review and correction time, incident category, unusable drafts and fallback. Resolve conflicting scores with documented qualified adjudication. Keep prior labels and adjudication trace. |
| M-01 adequacy and thresholds | Require at least **20 applicable reference values** across held-out applicable briefs. Precision is correctly supported emitted field values over all emitted values. Recall is correctly captured required values over applicable reference-required values. Propose **≥90%** precision and recall before edits. A zero denominator is undefined and must be reported, with no pass inference. Preserve or explicitly leave unresolved **all** known safety, consent and hard-scope constraints. Do not guess them or average away failures. |
| M-06 adequacy and meaningful benefit | At least **12 matched task pairs** where applicable. Report active human edit/review time per assigned case, completed tasks per assigned tasks, end-to-end time to usable result or recorded failure, and fallback/abstention per eligible offered cases. Report actual task-pair, family and item denominators and precision/recall numerators separately. Proposed benefit gate is no lower completion proportion or quality and a practically meaningful reduction in active correction effort. Agree the minimum meaningful difference with the qualified reviewer before testing, based on workflow need and review cost. No unsourced effect size is assumed. |
| Accounting and fallback | Record unsupported or incorrect fields, missing fields, ambiguities, critical errors, abnormally late results, cancellations, refusals, abstentions, retries and fallbacks. Keep all attempts and estimated vs observed spend distinct; cost per usable result is all attempted spend over usable results, undefined if none. Total deadline is **10 seconds** including queueing, retrieval, retries, validation and fallback. At most one safe transient retry within the budget. Return the guided form otherwise; ignore late results and preserve state. |
| Adoption and rejection | Human confirms material suggestions. AI does not approve, certify learning/competence, grant permission or alter confirmed records. Require H-01–H-06 where applicable, grounded quality, meaningful benefit, declared budgets, permissions, review and separate adoption approval. Retain deterministic baseline when any gate fails or is blocked. No provider/model, live calls, services or expenditure are approved. |

Use the published [metric definitions](objectives-and-success-metrics.md#metric-specification)
for formal denominators and the qualified reviewer roles. Keep comparative
evidence separate from claims about real educational transfer, impact or
product-market fit.

## Performance, reliability and recovery

Use the [published workload protocol](feasibility-and-risk-analysis.md#workload-and-performance-budgets).
The following figures are **proposed targets**, with no benchmark run.
Ordinary mixes are 40% brief view/search, 25% draft/save, 20% artifact/evidence
view and 15% version/review state check or permitted sandbox write.

| Run | Concurrency, fixture scale and attempts |
| --- | --- |
| Demonstration | One scripted walkthrough and **five concurrent demo sessions** for controlled measurement. 12 briefs, 24 concepts, 12 small artifacts, 24 reviews and 24 evidence records. At least 100 warm ordinary attempts and 20 separate cold trials. |
| Initial-release rehearsal | **Ten concurrent initial-release rehearsal sessions** and separate short 20-session burst. 100 briefs, 200 concepts, 100 artifact references, 200 reviews, 200 evidence records and 20 users across seeded roles. Same mix with read/write contention. At least 300 warm ordinary attempts in three recorded runs and 30 separate cold trials. |
| Optional AI | One concurrent request for demo and two for rehearsal with cap active, then observe effect on ordinary traffic. At least 40 warm attempts preliminary and 100 for separately approved rehearsal, plus 10 separate first-after-idle trials per environment. Separately control timeout, unavailable, rejected and rate-limited responses. |

Ordinary warm p50 **≤300 ms** and p95 **≤1 second**. Optional AI warm p50
**≤3 seconds**, p95 **≤8 seconds** and **10-second total** deadline.
Reserve the final second for controlled fallback in the proposed harness.
Test cold separately with fresh process/client and empty app cache, and
declare the warm-up and any dependency wake-up. Cold and burst evidence is
diagnostic until a separate gate is agreed. During a controlled ordinary
100-attempt run, keep the proposed **99-of-100** successful-or-explicitly-safe
condition. Report successful task completions separately from safely handled
failures and injected faults. A quick error is not a usable outcome. Repeated
unusability remains a release issue even if state is protected.

Record application revision, fixture version and sizes, request mix,
concurrency and actual attempts, environment/device/process/network, clock
and prewarming, real or stub dependency, client and server timing,
median/p50, nearest-rank p95 and max, completion, safe handling, timeouts,
cancellations, errors and observed/unobserved outcomes. Report all-attempt
distribution plus timely successful latency and raw categories. Check
persistence after each selected fault and compare versions, receipts,
permissions and history before/after (including retry). Where persistence
exists, rehearse bounded backup, restore to an isolated fixture scope,
compare expected state and recovery outcomes, and ensure recovery cannot
reintroduce revoked access or data outside the approved retention policy.
Treat duplicate writes, silent loss or unauthorized changes as blocking.

## Code quality and defect management

Use clear module responsibility, consistent naming and reviewable scoped
diffs. Validate untrusted input at the boundary, centralize common
authorization rules, and make safe outcomes and errors explicit. Use
reproducible setup and approved dependencies only. Keep secrets outside
repository artifacts and private inputs outside logs. Accessibility and
meaningful positive, negative and regression checks are part of each work
package. Keep fixture and test history reviewable.

- **Blocking:** security/privacy exposure or escalation, false review or
  outcome, invalid lineage, silent data loss or duplication, failed hard
  suite or no safe core path. Contain and keep release closed until fixed
  and retested.
- **Major:** material core usability, reliability, accessibility or
  reproducibility degradation. Block the affected commitment until fixed,
  or narrow scope with approval while preserving safety.
- **Minor:** bounded inconvenience outside a required path or outcome.
  Record owner and disposition. Avoid trading off a hard gate.

Record each future incident with observed symptom, steps, environment,
fixture and revision, expected/actual state and evidence, investigated
hypotheses, confirmed cause when established, scoped fix and review, a
regression case and retest results, and residual limitations. A symptom
does not establish a root cause. Unconfirmed causes stay explicitly open.

## Capacity and contingency

The feasibility model estimates **54–92 developer hours** for the deterministic
demonstration (8–12 specification, 24–40 build, 16–30 safety/accessibility/
reproduction, 6–10 demo and evidence) plus **23–40 hours** for full proposed
evaluation dataset preparation. These are planning estimates and do not
establish Level 2 effort, elapsed time or approved capacity. The participant's
availability, reviewer access, source rights and personalized cutoff remain
unconfirmed. The supplied one-month requirement remains provisional pending
exact organizer cutoff. External expenditure remains unapproved.

| Work and treatment | Capacity planning treatment |
| --- | --- |
| Architecture and Design | First allocate the existing core specification band to relevant Design decisions. Re-estimate only unresolved depth or expanded L2 boundaries. High uncertainty around consistency, authority and test environment. |
| Core build, safety, tests, UX and evidence | Keep each existing band once. Core UX, necessary safety/accessibility/reproduction, and demonstration documentation already use those bands. Reserve future integration and regression capacity in every increment. |
| Incremental L2 work | Estimate only additional intake/discovery breadth, responsive polish across supported devices, versioned workspace UX, recovery/security coverage, additional release evidence and independently runnable packaging beyond the core demo. Medium–high until routes and scope are confirmed. |
| Optional AI and evaluation | Dataset preparation is separate from core fictional fixture setup and separate from evaluation execution. The earlier 8–16 h integration/fallback and 8–16 h evaluation execution/diagnosis ranges are optional estimates, with qualified reviewer time distinct. Approve separately; reconcile shared fallback tests so they are counted once. |
| Packaging, deployment and automation | Count the deterministic demo reproduction work once. Scope additional release packaging and environment setup separately after route selection, then any authorized deploy rehearsal and stable check automation. Relative effort depends on operational permissions and route. |
| Rework and contingency | Reserve explicitly for role/version defects, reviewer delays, accessibility retest and evidence reproduction. Review residual capacity after each increment before optional work. No fixed contingency or calendar is approved. |

- **A · Minimum slice capacity:** fund INC-01–INC-03 and necessary BL-12–BL-14
  gates for reproducible Level 1. Delay wider L2 or optional branches.
  If inability to verify review or version safety persists, propose Option A
  and re-evaluate competition viability and applicable gates.
- **B · Level 2 deterministic capacity:** complete A, then agree incremental
  scope and reserve, finish integrated hardening, usability and runnable
  package at INC-05. Reassess at scoped discovery, first delivery, two-track
  review and fresh rehearsal. Keep scoped sharing and live integrations disabled.
- **C · Additional approved AI experimentation:** add INC-04 only after
  satisfactory deterministic baseline checks and reference, reviewer, permission
  and spend approval. Run separately so failure or lack of benefit need not
  delay deterministic release. Retain capacity for required safety and fixes.

## Lifecycle and Codex capability plan

The eight names are the [working lifecycle](competition-guidelines.md);
intermediate names and organizer rules await confirmation. Use the
[capability inventory](codex-capability-inventory.md) as the provenance
baseline. Demonstrated use includes Cloud readiness, attachment retrieval,
shell and Git, scoped Markdown changes, standard-library Python checks and
authorized Git publication with live-ref verification. The existing GitHub
connector reported repository visibility in UND-002. None of these establishes
application execution, a signed-out experience or integration readiness.
Exposed capabilities below are candidates subject to access, concrete value
and participant approval. No external writes, new connections or permission
changes are part of PLN-004A.

| Stage and objective | Entry, proposed artifact and exit check | Capability fit, prerequisite and alternative | Evidence to retain |
| --- | --- | --- | --- |
| Understand · Establish evidence and hypotheses | Entry was the participant's firsthand experience. Research, risks and provisional decisions have been published and reviewed for Plan. Field validation and organizer requirements remain open. | Demonstrated shell, Git, Python and artifact inspection supported verification. External retrieval accounts retain their original planning-chat attribution or recorded failures. | Publish traceable research and decision records without recasting reported observations as direct evidence. |
| Plan · Sequence the selected product hypothesis | Entry from the published Understand handoff. PRD, workflows, priorities and this execution plan. Exit after final Plan review addresses risks, permission, capacity and proposed Design gates. | Demonstrated Cloud, Git and Python validate scope, links and crosswalks. Use plain Markdown. No new tools needed for closure. | Participant decisions, unresolved entries, baseline and verified planning artifacts. |
| Design · Decide architectural and interaction boundaries | Enter on approved Plan scope. Compare DD-01–DD-14, document domain, data, interfaces, privacy, failure, accessibility and UX decisions. Exit with reviewed rationale, release boundary and testable state rules. | Demonstrated shell/Git for review and consistency checks. Figma or an approved browser/desktop walkthrough could resolve a concrete interaction ambiguity if access and permission are verified. Use textual diagrams or local sketches if unavailable. | Versioned design decisions, alternatives, change implications and scoped screenshots only when useful and permitted. |
| Implement · Build approved vertical increments | Enter after Design and prerequisite approvals. Incremental working behavior with reproducible setup, scoped tests and minimal permitted fixtures. Exit with normal entry points working and evidence of applicable checks. | Demonstrated Cloud, shell, Git and Python when appropriate. Scoped patch editing may assist if writable scope is verified. Check runtime/dependency authorization first. Use permitted local editing and existing tooling if an optional tool is absent. | Reviewable diffs, commands, revision, result, decisions and relevant test evidence. |
| Test · Verify behavior across layers | Enter with runnable revision, fixtures and declared boundaries. Execute functional, security, accessibility, performance and only applicable AI checks. Exit with original hard counts and recorded observed outcomes. | Demonstrated shell and verifiable tooling support repeatability. Browser or desktop could verify role flows or accessibility once target and permission are established; approved manual walkthrough plus reproducible scripts remain alternatives. | Revision, environment, case and fixture references, measurements, denials, failures and limits. |
| Review · Close defects and assess release | Enter with implementation evidence and failure ledger. Review changed behavior, defects, regressions and evidence, then resolve blocking issues. | Demonstrated Git/diff and repository inspection. Use GitHub review functions only if verified and authorized for the operation. A local scoped diff and review record suffice if unavailable. | Findings, reproductions, fixes, regression run, unresolved issues and participant disposition. |
| Deploy · Publish an approved runnable route | Enter with approved release candidate and authorized route. Publish or package, verify revision and fresh user/evaluator experience, document restore/rollback where applicable. Exit with access and smoke evidence. | Shell/Git verify revision. Browser may exercise approved route after permission. Hosting integrations remain unverified and need explicit service/permission approval; authorized local runnable release is the alternative if accepted. | Release revision, access instructions, actual smoke result, scoped limitations and signed-out check if required. |
| Automate · Repeat a stable engineering check | Enter after manual process reliably reproduces and automation approved. Plan narrowly scoped checks, privileges, triggers and failure output. Exit with actual invocation and meaningful failure signal. | Demonstrated scripts and Git can reproduce checks. GitHub Actions or automation scheduling require operation-specific verified access and authorization. Document manual execution or use an approved local command if unavailable. | Approved trigger, execution output, permission scope, failure handling and rerun or disable instructions. |

Choose capabilities for the engineering benefit, and record limitations
rather than invoking tools solely for rubric coverage. Each future Evidence
Pack entry should state task and stage, approved scope and actor, settings
and source, command/interaction, environment and revision, input permissions,
observed outcome and failure, and next verification. Use the
[evidence template](../codex-evidence/evidence-template.md).
Preserve all six competition requirements and five rubric categories in the
[assessment matrix](assessment-matrix.md). This plan assigns no competition
score and supplies no final release or submission confirmation.

## Model and reasoning-effort recommendations

The participant-approved Codex engineering configuration remains
**GPT-6.2 Sol / Medium**. Independent runtime metadata was unavailable. This
policy concerns Codex engineering tasks. Arani's optional application AI has
no selected model or provider.

| Effort | When to propose it and when to stop |
| --- | --- |
| Light | Bounded, reversible task with explicit deterministic checks, such as checking a ref or updating a verified field. Stop at the stated verification gate. |
| Medium | Structured planning, routine scoped implementation and multi-file verification with traceable cases. Current approved default for this work. Stop when the approved behavior and evidence pass. |
| High | Consider for consequential boundaries, authorization and concurrency tradeoffs or a complex reproducible failure. Compare simpler scope, stronger evidence or smaller reproduction first. Stop after the risk is resolved or missing inputs are identified. |
| Extra High | Consider only when a specific high-consequence problem remains unresolved after a bounded higher-effort attempt, the setting is supported and expected benefit justifies the resource cost. Predeclare the timebox and alternative if blocked. |

Before any proposal to change model or effort, record current and proposed
configuration, task-specific rationale, alternatives, expected benefit,
risks and resource implications, stopping condition, participant approval
and actual configuration provenance. Claim runtime verification only when
supported by runtime metadata. No change was made in PLN-004A.

## PLN-005 final Plan review handoff

Review the seven planning baselines and their remaining edges, the
deterministic capacity boundary, the DD decision order, scenario
applicability and hard-suite evidence. Confirm actual capacity, source
permission, reviewer time, accessibility expectations and evaluation
coverage before committing Level 2 scope or dates. Confirm the official
cutoff, organizer rules, accepted runnable route and signed-out access
separately. Carry the narrowed Option A fallback if safe versioned review
is unaffordable. Move into Design only on a separately agreed scope and
decision package. Keep the optional experiment blocked until its separate
permissions and measurable benefit protocol are approved.
