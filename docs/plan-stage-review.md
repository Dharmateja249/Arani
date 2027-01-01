# Final Plan review and Design readiness

**PLN-005A · Ready for Design with explicit conditions.** The four Plan
workstreams provide a traceable basis for provisional Design after participant
approval. Fictional-demo planning policies are approved. The release scope is
proposed, Design choices are open, and capacity and external requirements are
unverified. Application behavior, fixtures and test results remain pending.
Implementation is blocked until the necessary Design decisions, authority
rules, permissions, testability and scope approvals are in place.

## Completed Plan workstreams

| Workstream and objective | Published artifact and revision | Principal decision, verification and Design use | Remaining limitation |
| --- | --- | --- | --- |
| PLN-001 · Requirements and candidate release scope | [PRD](product-requirements.md) · [8d5b73d](https://github.com/Dharmateja249/Arani/commit/8d5b73d14f55efc35f473879db37852d6c5e401c) | Provisional Option C, Option A fallback, three release levels and traced MoSCoW requirements. Publication checked document scope, requirement coverage, links and live ref. Use as the Design scope and acceptance input. | Capacity, real reviewer authority, data rights and pilot outcomes are unverified. |
| PLN-002 · Roles, permissions and workflows | [Workflow specification](user-journeys-and-workflows.md) · [714a49c](https://github.com/Dharmateja249/Arani/commit/714a49c8e84133a4cd717912a20a1ddf8501941d) | Scoped role/resource access, separate delivery and review, and a private evidence preview. Publication verified traceability, scenario membership, unchanged PRD and live ref. Use the state transitions and denied effects as Design constraints. | Concurrent actions, retention and real assignments need decisions. Scenarios are unexecuted. |
| PLN-003 · Prioritization and release plan | [Backlog](feature-prioritization-and-release-plan.md) · [eb041bb](https://github.com/Dharmateja249/Arani/commit/eb041bb5cd0eb098754165de3abcaea2e2c5684f) | Prioritize deterministic core and hard gates, with separate optional AI and sharing decisions. Publication checked exact scenario coverage, protected PRD/workflows and live ref. Use dependencies to sequence Design. | Priorities, Level 2 capacity and release readiness are unconfirmed. |
| PLN-004 · Engineering and verification strategy | [Execution plan](engineering-execution-plan.md) · [5290619](https://github.com/Dharmateja249/Arani/commit/529061940adc9fa3755ecc3f06b738bfe95c68af) | CL-01–CL-07 approved for fictional-demo planning. Work packages, Design alternatives, test layers and evidence strategy are proposed. Publication verified exact backlog membership, hard suites, protected inputs and live ref. Use as the Design decision queue. | No application work, fixtures, tests, benchmarks or live AI. Retain the separate gates for real participation and external services. |

See the [Evidence Pack](../codex-evidence/evidence-index.md) for reported
commands and publication outcomes. The scoped Plan review reconciles the
published artifacts. It continues the [Understand handoff](understand-stage-review.md)
without repeating research or reclassifying its findings.

## Release and consistency baseline

**Option C remains preferred.** Level 1 is a complete deterministic fictional
brief-to-reviewed-contribution checkpoint. Level 2 is the intended runnable
competition candidate, conditional on capacity and acceptance. Level 3 retains
the broader multidisciplinary education and community-impact vision. If
the independent review and evidence workflow cannot meet its safety or
feasibility gates, propose Option A, then reassess competition fit and
applicable tests. A fictional walkthrough provides limited engineering
evidence. The competition release additionally needs useful, accessible,
reproducible behavior on the approved route.

Keep scoped identity and authority, curated problem intake and discovery,
academic fit and mandatory prerequisite checks, tentative selection and
activation, attributable contribution, exact versioned delivery,
independent academic and owner reviews, reasoned revision/rejection,
private traceable evidence, explicit synthetic classification and accessible
operation. Optional sharing, mentoring, live AI, real participation and
integrations retain independent gates. The [published exclusions](feature-prioritization-and-release-plan.md#deferred-and-excluded-capabilities)
stay in force, including public portfolios, arbitrary uploads, broad
administration, autonomous execution and AI certification in the candidate
scope. Team work remains a broader vision.

| Reviewed baseline | Consistency check and source |
| --- | --- |
| 17 FR, 9 AI, 12 NFR, 10 objectives, 12 needs and 7 modules | Requirement IDs and numbered objective/need sets agree with the [PRD](product-requirements.md), [objectives](objectives-and-success-metrics.md) and [stakeholder register](stakeholder-research.md). Safety requirements remain mandatory at the applicable boundary. |
| 6 roles, 14 permissions, 25 journey steps, 22 transitions across 6 models, 11 interactions and 39 scenarios | [Workflows](user-journeys-and-workflows.md) provide actor, version, side-effect and permission checks. Identity, delivery and review remain distinct. |
| 9 epics, 15 backlog items and 5 increments | [Backlog](feature-prioritization-and-release-plan.md) covers the exact scenario set and keeps optional work outside the release critical path. |
| 7 work packages, 8 test layers, 14 DD decisions and 12 risks | [Execution traceability](engineering-execution-plan.md#traceability-for-all-published-scenarios) covers the same 39 IDs. [Risk register](feasibility-and-risk-analysis.md#risk-register) remains open as detailed below. |

| Review finding | Disposition, impact and approval status |
| --- | --- |
| Material dependency clarification · ENG-05 refers to ENG-06 controls even though integrated closure is in INC-05. | Apply the relevant authorization, baseline and failure checks before any optional experiment. ENG-06's integrated closure remains required for release and independent of ENG-05. This follows the published incremental verification instruction and avoids serializing optional AI with release. Confirm boundary at Design review. No requirement change proposed. |
| Material acceptance clarification · AS-H01 and AS-19 apply at different boundaries when sharing is disabled. | Keep prescribed H-01 cases and separate observed policy denial from exposed-route coverage. AS-19 requires the actual approved scoped route; no end-to-end pass by absence. Confirm the test boundary before implementation. Enabling sharing would need a separate scope and permission decision. |
| Material state clarification · A revision request can coexist with a blocking rejection. | Preserve both records and block reopening until every applicable rejection is resolved by its independently authorized reviewer. DD-06/DD-08 must define concurrent side effects and stale handling. Approved fictional policy stands; no implementation authority granted. |
| Editorial progression · The release plan marks CL policies proposed. The later execution plan records participant approval for fictional-demo planning only. | Treat the earlier language as historical, retaining its alternatives. The seven later policy decisions govern this limited baseline. No protected file requires rewriting. |

No missing overarching requirement or duplicate work package was found in
this cross-check. The identified boundaries need Design confirmation.
Any proposed change to scope, permission or acceptance requires an explicit
record of rationale, alternatives, impact and participant approval before
altering protected specifications.

## Approved fictional policies and unresolved edges

The [approved CL-01–CL-07 baselines](engineering-execution-plan.md#approved-fictional-demonstration-baselines)
carry into provisional Design. CL-01 separates tentative selection from
activation and requires current scope, actor authority, permissions,
criteria and applicable prerequisites. CL-02 resolves each independent
blocking rejection on its own track; reopening permits a new reviewable
attempt and confers no approval. CL-03 limits evidence to necessary permitted
fields. CL-04 restricts fixture assignments and prohibits self-escalation,
self-approval and cross-resource review. CL-05 preserves authorized
historical decisions, invalidates only affected determinations, rechecks
shared scope and version, keeps evidence private and prevents transferring
approval or permission to a new basis. CL-06 gates milestones on capacity.
CL-07 requires a reproducible, isolated fictional evaluator walkthrough.
Academic and owner decisions remain independent. Real roles, data and
sharing are outside this approval.

All entries below are open. Provisional Design can analyze them. Each
blocked operation stays disabled until its rule and permission are clear.

| Edge and affected requirement/risk | Gate and interim behavior | Design decision and participant approval |
| --- | --- | --- |
| Reviewer authority lapse and replacement · FR-11–FR-13, R-S-01 | Blocks affected reopen/real reviewer assignment, with sealed history retained. | DD-04/DD-08 define expiry and reassignment. Participant must separately approve a replacement policy and any real qualification authority. |
| Conflicting or concurrent reopen requests · FR-13/NFR-04, R-T-01 | Blocks reopening transition until ordering and authorization are defined. Do not reuse a stale decision or accept one track as consent for both. | DD-06/DD-08 decide conflict resolution, response and atomic state. Participant approves any change in reopen authority or permitted actions. |
| Abandoned contribution · FR-09/FR-13/NFR-02, R-T-02 | Blocks automated resume or purge. Keep authorized state private and preserve applicable history. | DD-02/DD-08/DD-13 define abandoned status, resumption authority, retention and replay. Participant approves lifecycle or retention changes. |
| Scope reconfirmation · FR-02/FR-06, R-T-01 | Blocks activation/action on a stale basis. Reuse a permitted selection only after eligibility and affected confirmations are current. | DD-02/DD-04/DD-06 specify qualifying scope changes and affected parties. Approve any new approval authority. |
| Review-basis applicability · FR-10–FR-13/NFR-04, R-T-01 | Blocks updating a decision if its current criterion, evidence or authorization is uncertain. Keep other track independent. | DD-05/DD-08 define applicable basis and per-track confirmation. Participant approves gray-area invalidation and any broader policy. |
| Field visibility · FR-14/FR-15/NFR-05, R-S-01 | Blocks uncertain projection fields. Keep source content private and disclose only already allowed indicators. | DD-04/DD-09 define role-field projections and permissible reference signals. Participant approves any broader disclosure. |
| Material AI assistance disclosure · FR-14/FR-16/AI-01, R-A-01 | Blocks claims about undocumented assistance and any unapproved live aid. | DD-09/DD-12 define a permission-scoped disclosure rule and who confirms it. Participant approves materiality or optional integration. |
| Consent revocation and retained metadata · FR-15/NFR-02/NFR-03, R-S-01/R-S-02 | Blocks any affected view or action immediately. Preserve only already authorized historical access. Sharing remains off. | DD-04/DD-09/DD-13 specify invalidation, audit metadata and what is retained. Participant approves rights-holder and retention rules before any sharing route. |
| Retention and deletion · NFR-02/NFR-06, R-S-02 | Blocks real-data processing or destructive deletion without an approved policy. Use resettable isolated originals. | DD-02/DD-13/DD-14 decide lifecycle, backup expiry, restore scope and deletion proof. Participant approves retention and actual processing/deletion. |
| Simulated role switching and session isolation · FR-01/FR-17/NFR-01, R-S-01 | Blocks shared-session handoff and any unauthorized switch. Use separate scoped fictional identities. | DD-03/DD-04/DD-14 define reset/expiry, evaluator isolation and switching boundary. Participant approves any expanded authority or shared route. |

## Design decision order and workstreams

Follow [DD-01–DD-14](engineering-execution-plan.md#design-decisions-and-prerequisites).
Resolve DD-01 application boundaries, DD-02 domain/persistence, DD-03
actor/session and DD-04 authorization before committing downstream details.
Then cover DD-05 artifact consistency, DD-06 concurrency, DD-07 replay,
DD-08 independent reviews and DD-09 private projections. DD-10/DD-11 can
start exploratory flow and accessibility comparisons while those constraints
are clarified and must use their approved decisions on exit. Establish the
DD-13 observability and recovery boundary before closing DD-12 optional AI
or DD-14 packaging. Packaging can run as a constraints input earlier.
Security, accessibility, reliability and testability remain criteria
throughout, including in DES-001.

| Proposed workstream · decisions | Entry, alternatives and dependencies | Artifacts, approval and acceptance/handoff | Capability choice |
| --- | --- | --- | --- |
| DES-001 · System architecture and technology stack · DD-01, DD-14 constraints only | After Plan approval, compare coherent application versus separately operated components, and local runnable versus hosted route assumptions. Use core journey, trust model, solo capacity and reproduction requirements. Flag decisions needing DD-02–DD-04 evidence. | A short options record, system boundary sketch, major constraints, security/accessibility/reliability tradeoffs and dependency implications. Obtain participant approval before selecting architecture, scope or dependencies. Exit when a decision or explicit viable narrowing can feed DES-002; no code. | Demonstrated shell/Git to inspect baseline, Markdown and standard-library Python for traceability. Optional visual tool only if a boundary ambiguity warrants it and access is approved. |
| DES-002 · Domain, data and security · DD-02–DD-06, DD-08/DD-09 and DD-13 foundations | Requires DD-01. Compare state plus immutable history vs version-first records; seeded identity contexts, common scoped policy vs policy at command boundaries; conflict prevention, version lanes and projection alternatives. Resolve actor/session and authorization before state and evidence choices. | Domain concepts and state/evaluation-basis, resource policy, history and privacy decisions with planned denial and concurrency checks. Obtain participant approval for new authority, retention or architecture changes. Exit with each affected actor and effect traceable and authority questions resolved or affected operations blocked. Feeds DES-003/004. | Demonstrated repository reads and text/Python consistency checks. Manual decision walkthrough with published cases is sufficient unless an approved visualization resolves a real need. |
| DES-003 · Interfaces and optional AI boundary · DD-07, DD-12, DD-13 completion | Requires DD-02–DD-06/DD-08/DD-09 and observability/recovery boundary before optional AI. Compare request versus domain replay identity, deterministic-only versus gated suggestions, minimum diagnostics versus restricted evidence event trail. | Interface decision dossier, normal/error outcome and stale/retry rules, privacy and operational limits, and optional disabled-state/adoption gate. Approve any service, spending or scope change separately. Exit with predictable errors and side effects, no unsafe retries, and deterministic use preserved. | Demonstrated Git, Markdown and Python for scenario cross-reference. No external integration or live call needed to compare boundaries. |
| DES-004 · UX and interaction · DD-10/DD-11 | Uses authorized role, state and projection decisions from DES-002 and failure behavior from DES-003. Compare guided flow versus role workspaces and accessible sequential versus shared interaction conventions. | Proposed journey flows, responsive/accessibility behavior, loading/empty/denied states and acceptance links. Participant approves significant scope or tool change. Exit after a review of clear version, pending/rejected and recoverable error states, keyboard paths, labels and focus expectations. | Text flows or sketches first. Browser/desktop or Figma is exposed but useful only for a concrete authorized walkthrough or interaction ambiguity. Verify ability and permissions before use. |
| DES-005 · Integrated design and implementation readiness · DD-14 and reconcile DD-01–DD-13 | Requires prior decisions, policy approvals, confirmed capacity for selected scope and DD-13 recovery. Compare clean local package versus separately approved isolated hosted walkthrough. Rerun traceability across all layers. | Integrated design, run route recommendation, readiness gates and unresolved work. Obtain approval for route, significant architecture/dependencies and implementation scope. Exit only with testable boundaries, fallback, verified permissions, clear release limitations and approval for the selected increment. | Demonstrated shell/Git and Python for consistency and evidence. Use an authorized local proof during the appropriate later phase if hosted prerequisites are absent. |

## Acceptance, optional AI and capacity

The 39 published IDs and required, conditional, deferred and externally
blocked case dispositions are retained through the
[execution crosswalk](engineering-execution-plan.md#traceability-for-all-published-scenarios).
Use the [original case conditions](engineering-execution-plan.md#hard-suite-conditions-and-run-ledger),
including all variants of missing authority, changed criteria and scope,
forbidden disclosure and provenance gaps. Required expectations remain
**H-01 0/8, H-02 0/6, H-03 0/4, H-04 12/12 and 0/4, H-05 0/4, H-06 0/6**.
Count each prescribed condition and record the actual tested boundary.
A denied domain action and a passing exposed-route check are separate
observations. Skipped, deferred and unimplemented routes cannot pass.
Learning, academic assessment, delivery, owner acceptance, adoption and
impact remain separate evidence categories. No application checks ran.

[AI-01](engineering-execution-plan.md#optional-ai-experiment-protocol)
remains the first proposed comparison against the guided form and fixed
validation. AI-02 and AI-03 remain later candidates. Use permitted,
versioned evidence spans, explicit unknowns, qualified human confirmation
and draft-only authority. Preserve **12 development and 24 held-out
families**, **at least 20 applicable M-01 reference values** and **at least
12 matched M-06 task pairs** where applicable. Keep provisional **≥90%**
brief-field precision and recall and require preservation or explicit
unresolved state for every critical constraint. Keep the **10-second total
deadline**, including queueing, retry, validation and fallback. Abstention
returns to the deterministic path. Dataset preparation, performance
evaluation, live AI, a provider/model choice and spending await their own
scope and approvals. Reference rights, coverage, reviewer availability,
services and budget must be confirmed independently.

The **54–92 developer hours** estimate already includes 8–12 specification,
24–40 build, 16–30 safety/accessibility/reproduction and 6–10 demonstration
and evidence. Do not add these components twice. The **23–40 hours** for
full evaluation dataset preparation are separate. Incremental Level 2 work,
optional AI integration and evaluation, deployment, automation and rework
require separate scope and estimates after removing overlap. Actual hours
and calendar are unconfirmed. Keep the participant-supplied one-month
requirement visible while exact cutoff and time zone are unresolved.

- **A · Minimum slice:** approve capacity for core milestones, mandatory
  verification and defect reserve before optional work. Use Option A only
  if Option C cannot meet safety or feasibility, then reassess competition fit.
- **B · Deterministic Level 2:** require the successful checkpoint,
  additional agreed capacity for usefulness and polish, a repeatable,
  approved runnable route and the declared acceptance gates.
- **C · Optional AI:** require A or B's applicable deterministic baseline
  checks, protected capacity, cleared references, suitable reviewers and
  separate service and spending approvals. Keep deterministic delivery
  independent of experiment results.

## Capability and model recommendation

Current participant-approved engineering configuration is
**GPT-6.2 Sol / Medium**. Independent runtime metadata is unavailable.
Demonstrated capabilities include environment readiness, attachment
retrieval, shell/Git, scoped Markdown editing, SHA-256 and Python checks,
and authorized Git publication. Use only approved operations for a concrete
Design benefit. Per the [capability inventory](codex-capability-inventory.md),
Figma, browser/desktop, GitHub Actions and deployment integrations remain
operation-specific candidates. Do not use them merely for coverage. New
connections, external writes and permission expansion require separate
approval. Codex configuration and a future application AI model are
distinct.

Consider **High** for a separately scoped DES-001 architecture tradeoff or
DES-002 authorization/version-consistency decision if a Medium comparison
leaves a consequential risk unresolved. The alternative is to keep Medium
and narrow the decision, isolate the conflict or add explicit counterexamples.
Expected benefit is clearer tradeoffs and detection of inconsistent states;
risks include extra time or cost with no additional evidence. Stop after
one bounded decision review produces a traceable recommendation or a
concrete missing dependency. Any proposed change must record current and
proposed configuration, rationale, alternatives, expected benefit, risks,
resource implications, stopping condition, participant approval and actual
provenance. No model or effort was changed.

## Competition evidence and risk gates

The [assessment matrix](assessment-matrix.md) preserves C1 firsthand solo
problem and ownership evidence, C2 lifecycle artifacts, C3 the one-month
cutoff, C4 public repository and root AGENTS.md, C5 Evidence Pack, and C6
a runnable result. The participant's firsthand account supports C1, and
published Understand and Plan artifacts support C2. The public GitHub
metadata, root instructions and commit history are recorded for C4, with
signed-out access still unverified. The Evidence Pack and model log
support C5. C3 and C6 still need personalized time and runnable evidence.

The participant-supplied weights remain Lifecycle Coverage and Depth 30,
Codex Capability Use and Fit 25, Model and Reasoning-Effort Discipline 20,
Working Result and Engineering Craft 15, and Problem Worth Solving and
Originality 10. No earned score is assigned. Outstanding organizer
questions include individual eligibility, personalized cutoff and time
zone, official lifecycle definitions, rubric verification, final
submission format, accepted runnable route, signed-out reviewer access
and actual runnable result. Prior campaign, guide and source findings
remain [attributed to the planning chat](understand-stage-review.md#planning-chat-source-checks).
Historical proxy and form retrieval limitations remain recorded. No new
external source verification or experiment occurred.

| Existing risk | Design gate | Implementation gate | Pilot gate | Release gate | Submission gate and closure owner/evidence |
| --- | --- | --- | --- | --- | --- |
| R-C-01 · Eligibility/cutoff | Explore with explicit date assumptions. | No date promise without confirmation. | Separate from fictional planning. | Candidate can be evaluated independently of deadline. | Block until participant obtains organizer eligibility, cutoff and zone confirmation and submission receipt where applicable. |
| R-C-02 · Evidence, runnable format, signed-out access | Compare packaging options with route unresolved. | No unapproved integration. | Use only authorized access. | Verify independently reproducible supported route. | Block until participant confirms accepted format/route and checks signed-out access at the actual revision. |
| R-P-01 · Owner need and availability | Use fictional brief assumptions. | Real-data or owner path stays gated. | Block without authorized owner, consent, bounded problem and criterion. | Limit claims to demonstrated scope. | Participant/facilitator retains permitted owner observation and role evidence or explicitly limits submission claims. |
| R-P-02 · Value and competitive overlap | Record hypotheses and alternatives. | Deterministic hypothesis test may proceed after normal approval. | Require matched, permitted comparison for outcome claims. | No unsupported usefulness or originality claim. | Participant records comparison or contrary evidence and limits field claims to observed data. |
| R-T-01 · Stale versions and role confusion | Specify DD-05–DD-09 before committing review paths. | Block affected paths until invariants clear. | Block unsafe review/lineage. | Require correct concurrent update, version and evidence checks. | Developer supplies actual H-02/H-04/H-05 and version/receipt results for runnable evidence; unsafe result blocks. |
| R-T-02 · Interruption and capacity | Compare duplicate, recovery and bounded operation approaches. | Require safe transition and recovery design. | No unsafe real workflow. | Block loss, duplication or unhandled failure. | Developer records representative workload, retry and restore tests and closure of blocking defects. |
| R-A-01 · Unsupported guidance or claims | Keep deterministic default; explore optional boundary only. | Block live AI without approval and grounded fallback. | No unreviewed AI with participants. | Conditional only for enabled AI and claim scope. | Developer and qualified reviewer retain H-02/H-06, M-01/M-06, benefit and fallback evidence or leave AI and its claims absent. |
| R-A-02 · Thin or leaked references | Specify splits and contamination controls. | Block optional evaluation lacking rights/coverage. | Qualified references for evaluative claims. | No unsupported benchmark or AI claim. | Evaluation lead retains frozen labels, denominator coverage, separate review and contamination audit before reporting comparisons. |
| R-S-01 · Unauthorized access or review | Resolve DD-03/DD-04/DD-08/DD-09 scoped authority and consent. | Block affected route without clear policy. | No use without authority and consent. | Zero unsafe effects in applicable hard suites. | Developer and data steward supply actor, version, revocation and boundary results; unsafe runnable result blocks. |
| R-S-02 · Untrusted content/third-party exposure | Specify minimization, handling and log boundaries. | Block unapproved processing or transfer. | Require permitted inputs and safeguards. | Exclude unsafe uploads/services; verify safe projections. | Developer/data steward records rights, synthetic isolation and no unauthorized exposure or private evidence leakage. |
| R-O-01 · Solo capacity and cost | Compare narrow alternatives with estimate only. | Block commitments beyond approved capacity/scope or spend. | Confirm supported workload. | Verify ownership, readiness and reserve for defects. | Participant approves available hours and caps and developer records checkpoint evidence before committing dates or paid services. |
| R-O-02 · Reviewer time, approvals and accessibility | Design core access and document unknown accommodations. | Confirm needs for selected formats or keep affected features gated. | Block without required reviewer, approval and access. | Verify accessibility of the claimed route. | Participant/facilitator documents qualifications, consent and applicable obligations; developer provides core accessibility outcomes. |

These gates follow the [earlier risk review](understand-stage-review.md#risk-and-open-decision-register)
and do not turn all external unknowns into Design blockers. Unknown authority
still blocks the affected real operation. Organizer and pilot closure evidence
is separate from an engineering demonstration.

## First Design task and exit conditions

Recommend **DES-001 · System Architecture and Technology Stack Evaluation**
after participant approval of its scope. Start with the deterministic Option C
Level 1 path and list the additional Level 2 constraints separately. Compare
coherent application boundaries and candidate technology combinations against
solo effort, authority/version integrity, accessibility, reproducibility,
dependency and operating burden, and fallback to Option A. Bring DD-01 and
DD-14 constraints to review with assumptions about DD-02–DD-04 clearly marked.
Deliver a decision record with rationale, alternatives, expected benefit,
risks and actual prerequisites. A recommendation would require participant
approval before selecting a stack or making significant scope changes.

Design entry requires a scoped decision task, permission limits and agreement
that unresolved required evidence stays visible. Design completion for the
selected slice requires approved boundaries, domain state and authority rules,
interface and interaction decisions, failure and acceptance cases, scoped
fixture inputs, and confirmed capacity for the planned increment. Keep
affected implementation blocked pending those decisions and approvals.
Release requires actual execution evidence and competition submission has
additional organizer gates.
