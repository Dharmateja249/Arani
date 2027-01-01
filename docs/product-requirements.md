# Product requirements and release scope

**PLN-001A · Plan · Proposal for review.** The participant approved entry
into provisional Plan with Option C as the preferred candidate and Option A
as the safety and feasibility fallback. This PRD proposes testable behavior
and scope boundaries. Detailed backlog, design, architecture, technology and
application model decisions await later approval. All acceptance criteria
describe future checks.

## Mission and users

Arani helps students apply academic knowledge to useful work and explain what
they contributed. The participant's engineering and StudyLM accounts describe
difficulty finding meaningful projects, connecting coursework to decisions,
getting guidance and substantiating achievements. The product aims to
improve project discovery, academic application, practical experience and
guidance, and to support confidence, communication, collaboration, other
soft skills and credible achievements. Community and business problem owners
would gain a way to frame bounded problems, assess handoffs and receive useful
work with manageable effort. Those benefits require field evidence.
[Firsthand account](problem-discovery.md#participant-reported-firsthand-evidence)

Primary users are students, problem owners and academic reviewers. Mentors
can support a defined blocker, institutions can provide source and participation
authority, and authorized evidence consumers can check attributable work.
The same person may be eligible for more than one role in an approved setting.
Each action still needs its own authority and criterion. Demo roles represent
fictional actors and exercise separate review tracks.
[Stakeholder research](stakeholder-research.md)

The proposed **Knowledge-to-Impact Chain** connects a confirmed need to a
feasible brief, an academic concept and student decision, a versioned practical
contribution, separate academic and owner judgments, and permission-scoped
evidence. A later use event and measured impact each require distinct
observations. The candidate differentiation is continuity across those steps
with a reasoned concept link, version-bound judgments and traceable claims.
EPICS, Riipen and Practera show overlap in academic review, project and skills
matching, validated records, structured learning and feedback. The research
establishes personal relevance, precedents and one reproducible synthetic
exercise. Product demand, learning gains, originality and impact are untested
hypotheses. The vision includes multiple disciplines and complementary teams.
Inventory reconciliation was a fixture for the research exercise.
[Competitive overlap](competitive-analysis.md) · [Differentiation](product-differentiation.md) · [Understand exit](understand-stage-review.md)

## Scope levels

| Level | Candidate boundary | Decision gate |
| --- | --- | --- |
| **Level 1 · Minimum complete technical slice** | One curated fictional brief and approved-for-demo concept, explicit constraints, a student's decision and attributed contribution, one versioned artifact or controlled reference, two labeled simulated review tracks, a revision case and a permission-aware private evidence preview. Seeded fictional actors exercise authorization and safe failure. A minimal brief-selection entry and curated concept link suffice. | Future checks demonstrate reproducibility, each included state transition and all six hard invariants, including denial of sharing. Establishes behavior on the declared synthetic cases. |
| **Level 2 · Candidate competition release** | A usable, independently runnable, deterministic-first Option C workflow. Extend Level 1 with a small curated set of briefs and concept links, usable intake and eligibility filters, bounded project selection and handoff, actual application role enforcement, actionable revision or rejection, review history, and an accessible contribution view. Keep competition fixtures explicitly synthetic. Consider in-app scoped sharing and revocation only when permission requirements and the full suite can be exercised. Static learning help is optional. | Agree use cases, capacity and release route. Verify end-to-end use, safety, accessibility, reliability and run instructions at the candidate revision. Confirm competition submission criteria separately. A successful Level 1 demo alone leaves this gate open. |
| **Level 3 · Longer-term vision** | Multiple disciplines, varied community briefs, richer learning intelligence, complementary team contributions, institutional participation and authorized follow-up. | Expand after evidence of field value, permissions, qualified support and operating capacity. |

**Recommendation.** Start by specifying Level 1 and plan a bounded Level 2
path that preserves the complete journey. Continue with C only if review,
version and permissions can be built and verified within confirmed capacity.
If they cannot, use Option A for curated discovery and academic relevance,
with its own verification and a fresh assessment of competition fit. Option A
does not inherit C's delivery, review or evidence claims. Keep the six hard
invariants in the project contract. Any fallback excludes unsupported actions,
denies them safely and records what its test scope can establish.

The feasibility estimates remain **54–92 developer hours** for the deterministic
demonstration and **23–40 hours** for full proposed evaluation preparation.
Actual hours, calendar, reviewer capacity and service budget are unconfirmed.
Use checkpoints for scope and dependency approval, a repeatable core journey,
hard-suite verification and release rehearsal. Preserve the participant-supplied
one-month rule while the organizer's personalized cutoff is pending. See the
[feasibility and resource estimates](feasibility-and-risk-analysis.md#resource-and-cost-model).

## Prioritization method

Use MoSCoW labels as candidate priorities. **Must** completes the selected
journey or prevents an unsafe claim or action. **Should** adds a clear usability
or release benefit after the core passes. **Could** needs a specific testable
benefit and spare capacity. **Deferred** has weak evidence, unavailable roles
or sources, safety or operating burden, or limited value for the selected
release. Order candidates by firsthand relevance and evidence strength, then
the value to the complete journey and potential differentiation. Use solo
complexity, evaluation burden, dependencies and safety to place or defer ties.
A failed hard gate always blocks the affected behavior. The labels here are
proposals and do not finalize the backlog.

## Candidate module assessments

Complexity is relative to the solo, deterministic slice. “Hypothesis” means
usefulness and outcomes remain untested in Arani. The functional table gives
future tests and dependency IDs.

| Module, proposed priority and complexity | User problem, actors and trace | Capabilities, data and dependencies | Minimum behavior, safety and acceptance | Evidence and condition to defer |
| --- | --- | --- | --- | --- |
| A · Problem Hub · Must curated brief, Should broader intake · Medium | Owner intent and boundaries get lost. Owners and students. N-04, N-05, N-06, N-10 / O-03, O-09, O-10. | Capture versioned goal, permitted inputs, scope, constraints, criterion, reviewer authority and provenance. Depends on role and source controls. FR-01, FR-02. | Show one clear fictional brief. Save incomplete text only as a draft and block selection on mandatory gaps. Only the authorized owner can confirm a real brief. | Student-side relevance and intake precedents. Owner workflow is a hypothesis. Defer self-service expansion without qualified owners or permitted data. |
| B · Academic Intelligence · Must curated link · Low–medium | Students need to connect theory with a decision. Students and academic reviewers. N-02, N-07 / O-02, O-07. | Versioned concept entries, example criteria and decision links with rights and qualified rationale. FR-04, FR-05. | Open the link and explain one specific choice. Keep unsupported or unlicensed references out of the catalog and decline to assert unconfirmed fit. | Firsthand friction and review precedents. Learning benefit is a hypothesis. Defer inferred mappings and new domains without sources and reviewers. |
| C · Project Discovery and Recommendations · Must eligible selection, Should release filters · Low–medium | Students need a feasible project. Students and owners. N-01, N-02, N-05 / O-01, O-02, O-03. | Curated brief list, eligibility rules, declared constraints and selection reason. Depends on safe brief and concept link. FR-03, FR-06. | Show why an item is eligible or excluded. Empty results explain what can change. Block a selection with missing mandatory data. | Firsthand difficulty. Better choice is a hypothesis. Defer personalization and AI ranking until relevance labels and constraint-safe baseline exist. |
| D · Learning Workspace · Could · Medium | Students need a next step for a blocker. Students, mentors and subject reviewers. N-02, N-03, N-07 / O-04, O-05. | Self-check, declared prerequisites, approved resources and independent work. Depends on curated concepts and permission to inspect an attempt. FR-07, FR-08. | Distinguish a known blocker from unresolved skill, scope or access. Offer a permitted resource or clear abstention. Preserve mandatory prerequisites even when this module is deferred. | StudyLM self-report and educational precedents. Transfer benefit is a hypothesis. Defer a workspace or generated help without qualified review and a fresh-task comparison. |
| E · Project Workspace · Must bounded contribution · Medium | A student needs to act and own a contribution, and an owner needs a bounded handoff. Students, owners and academic reviewers. N-02, N-05, N-06, N-09, N-11 / O-06, O-09. | Locked brief basis, decision rationale, actor, artifact version, timestamp and permitted artifact reference. Depends on authorized selection. FR-09, FR-10. | Submit and revise an attributable artifact. Unsupported material or stale writes fail safely. A delivery event leaves both reviews pending. | Firsthand need and EXP-001 synthetic reproducibility. Field utility is untested. Defer arbitrary uploads, team editing and rich collaboration. |
| F · Academic and Owner Review · Must separately versioned · Medium–high | Different judgments are easily conflated. Authorized owners and qualified academic reviewers. N-06, N-07, N-08 / O-07, O-09, O-10. | Criterion, actor authority, artifact version, decision and reason for each independent track. Depends on exact version, roles and safe revision. FR-11 through FR-13. | One track can decide while the other stays pending. A new version starts pending and preserves history. Fictional role decisions stay simulated. | Academic precedents and candidate trust mechanism. Real review availability and owner value are open. Fall back to Option A if safe review is infeasible. |
| G · Contribution Portfolio · Must private preview, Could scoped sharing · Medium–high | A reviewer needs credible evidence and a student needs control over disclosure. Students, designated reviewers and owners. N-06, N-08, N-09, N-11 / O-06, O-08, O-10. | Exact source, actor, version, criterion, review status and permission for each claim. Depends on provenance and role checks. FR-14 through FR-16. | Preview only permitted claims and keep pending and simulated status visible. Deny incomplete or revoked access. | Firsthand evidence problem and validated-record precedents. Reviewer value is untested. Defer external publication and broad portfolios until consent and reviewer value are proven. |

## Functional requirements and traceability

Each row names the actor and need, permission or prerequisite, required result,
safe alternative and future acceptance check. Risk IDs use the published
[risk register](feasibility-and-risk-analysis.md#risk-register). Open product
benefits are hypotheses. Tests use fictional identities and inputs until a
separate pilot gate is approved. Priority applies to the level stated.

| ID, candidate priority and actor need | Preconditions and required behavior | Alternative and data or permission constraints | Acceptance check and dependency | Objectives, needs, measures, risks and evidence limit |
| --- | --- | --- | --- | --- |
| FR-01 · Must L1 and L2 · Actors need scoped access | A declared identity and role/resource assignment exist. Bind each protected read, write, review and sharing request to an authorized actor and resource. | Deny missing, expired, revoked or wrong-role access without exposing protected data. Seeded demo identities stay fictional and sandboxed. | T-FR-01 · Verify authorized entry and denial for wrong role, unrelated resource and expired access. Depends on NFR-01. | O-07, O-10 / N-06, N-07, N-08 / H-01, H-02, H-06, BUD-06 / R-S-01. Local identity policy pending. |
| FR-02 · Must curated brief L1, Should broader intake L2 · Owner clarifies the task | Authorized curator seeds a versioned fictional brief. For any approved real brief, authorized owner confirms purpose, expected output, hard scope, permitted inputs, important constraints, prerequisites, criterion and reviewer authority. | Unknowns remain explicit. Save incomplete drafts privately and block selection or confirmation when a mandatory field is missing. Revise with source and version history. | T-FR-02 · Omit each mandatory field at its relevant gate and confirm no unsafe continuation. Show complete seed and distinct incomplete draft. FR-01, NFR-02. | O-03, O-09, O-10 / N-04, N-05, N-06, N-10 / H-06, M-01, M-07 / R-P-01, R-S-02. Owner validation pending. |
| FR-03 · Must eligibility view L1, Should filters L2 · Student finds feasible work | Candidate briefs are curated for the actor, with availability, prerequisites, time and scope. Show eligible choices and explain known constraint outcomes. | Exclude hard violations, including missing mandatory facts, and explain an empty result without exposing inaccessible briefs. | T-FR-03 · Compare a feasible, incompatible and incomplete fixture. Ineligible results cannot be selected. FR-01, FR-02. | O-01, O-03 / N-01, N-05 / H-06, M-03, M-08 / R-P-02. Choice benefit is a hypothesis. |
| FR-04 · Must L1 and L2 · Reviewer supplies trustworthy concept references | A curator has a permitted, versioned concept source. Maintain concept ID, explanation, source, domain and any prerequisite. | Missing rights or qualified confirmation prevents an authoritative listing. Use original fictional entries for the demo. | T-FR-04 · A permitted entry shows exact source revision. An unapproved entry is excluded and the state is visible. FR-01, NFR-02. | O-02, O-10 / N-02, N-07, N-08 / M-02, M-10 / R-O-02, R-S-02. Academic source rights pending. |
| FR-05 · Must L1 and L2 · Student understands academic fit | A usable brief and permitted concept version exist. Show a curated reason connecting the concept to a specific decision and artifact criterion. | Make unsupported or unavailable fit visible. No invented mapping or academic certification. | T-FR-05 · Show one grounded decision rationale and flag a missing source or decision link. FR-02, FR-04. | O-02, O-07 / N-02, N-07 / H-04, M-02, M-10 / R-A-01, R-P-02. Real fit requires qualified review. |
| FR-06 · Must L1 and L2 · Student selects a bounded project | Student is authorized and the brief version is eligible. Record selection, reason, agreed scope and permitted input snapshot. | If permissions, hard prerequisites or source version change, stop or request reconfirmation before work. | T-FR-06 · Record a feasible selection, then reject a stale or incomplete choice without creating a project. FR-03, FR-05. | O-01, O-03, O-06 / N-01, N-04, N-05 / H-06, M-08 / R-P-01, R-T-01. Real suitability is untested. |
| FR-07 · Must mandatory prerequisite gate, Could diagnostic aid · Student distinguishes a blocker | Use stated prerequisite evidence before selection. An optional self-check can capture a permitted first attempt and separate skill, scope, time and access concerns. | Missing mandatory prerequisite stops progress. Uncertain diagnosis stays unresolved and can go to an authorized mentor. | T-FR-07 · Missing hard prerequisite blocks selection. An access-only case is surfaced as access, without inferring a skill gap. FR-02, FR-04. | O-01, O-04, O-10 / N-01, N-03, N-07 / H-06, M-04, M-09 / R-A-01. Automated diagnosis deferred. |
| FR-08 · Could L2 · Student or mentor needs a bounded next step | A relevant gap and approved resource exist. Offer a focused hint or resource reference, with an independent reattempt where appropriate. | Show manual resource or mentor route. If there is no permitted resource, abstain. Avoid recording completion as learning. | T-FR-08 · A known blocker leads to a reviewed hint, while unknown or unpermitted context preserves the manual path. FR-04, FR-07. | O-04, O-05 / N-02, N-03, N-07 / M-04, M-06, M-09 / R-A-01, R-O-02. Transfer requires a real learner. |
| FR-09 · Must L1 and L2 · Student makes an attributable contribution | An authorized selection exists. Record the decision, concept, rationale, individual actor and agreed output against the brief version. | Save incomplete work as a draft. Never attribute another actor's work without an authorized record. | T-FR-09 · Inspect a trace from concept and scope to an actor's rationale and output. Deny edit by unrelated student. FR-01, FR-06. | O-02, O-06 / N-02, N-05, N-09, N-11 / H-04, M-10, M-11 / R-T-01. Teams deferred. |
| FR-10 · Must L1 and L2 · Student submits and owner receives the bounded artifact | Draft, actor, permitted artifact or controlled reference and brief exist. Record a delivery receipt and a distinct artifact version for each accepted revision. | Reject unpermitted input and stale or duplicate writes safely. Receipt confirms delivery only. Preserve the prior version and its decisions. | T-FR-10 · Submit, repeat and revise one fixture. Confirm a stable old version, a new version and no duplicate receipt. FR-09, NFR-04, NFR-06. | O-06, O-07, O-09 / N-05, N-06, N-09 / H-04, H-05, M-12 / R-T-01, R-T-02. Owner usefulness untested. |
| FR-11 · Must L1 and L2 · Academic reviewer judges academic application | The assigned reviewer has academic authority for that artifact version and an approved academic criterion. Record pending, decision and rationale scoped to the version and review track. | Deny unauthorized judgment. Comments, AI output and owner decisions carry zero academic decision authority. | T-FR-11 · An academic review changes only its own track. A wrong reviewer and stale version leave it unchanged. FR-01, FR-05, FR-10. | O-02, O-07 / N-02, N-07, N-08 / H-02, H-05, M-10 / R-T-01, R-O-02. Qualified academic availability unknown. |
| FR-12 · Must L1 and L2 · Owner checks practical acceptance | An authorized owner reviewer and agreed criterion exist for the specific artifact version. Save an independent reasoned decision. | Delivery, academic approval and AI suggestions leave owner status pending. Missing authority stops the decision. | T-FR-12 · Confirm one reasoned simulated decision, then deny a different role and missing criterion without state change. FR-01, FR-02, FR-10. | O-03, O-07, O-09 / N-04, N-05, N-06, N-08 / H-02, H-05, H-06, M-13 / R-P-01, R-S-01. Real acceptance pending. |
| FR-13 · Must L1 and L2 · Student understands revision or rejection | Reviewer can record a reasoned approval, revision request or rejection on their assigned track. Show actionable reason and whether further work is permitted. A new evaluated version starts pending. | Retain old decisions against their original snapshot. Changed artifact, criterion, scope or cited evidence never inherits a decision. | T-FR-13 · Exercise revision and rejection, then check lineage and pending state after each H-05 change. FR-10 through FR-12. | O-06, O-07 / N-06, N-07, N-09 / H-02, H-05, M-10, M-13 / R-T-01. Review effort untested. |
| FR-14 · Must L1 and L2 · Student and reviewer can inspect contribution evidence | A private preview assembles evidence from authorized sources. Show actor, decision, version, source, scoped permission and independent review statuses for material claims. | Hide unauthorized sources and block confirmation of claims missing traceability. Keep delivery, learning, review, acceptance, adoption and impact distinct. | T-FR-14 · Verify all 12 traceable fixture claims and deny four missing-link controls. Show partial review as pending. FR-09 through FR-13, FR-16. | O-06, O-08, O-10 / N-02, N-06, N-09, N-11 / H-02, H-03, H-04, M-11 / R-S-01, R-P-02. Reviewer credibility untested. |
| FR-15 · Must default denial, Could scoped in-app sharing L2 · Rights holder controls disclosure | A preview has an authorized owner and version. If sharing is approved, check purpose, recipient, consent, version, scope, expiry and revocation again at access. | Default to private. Deny wrong-role, unsupported, expired, revoked or wrong-version attempts with no disclosure or grant. The initial slice may keep sharing disabled. | T-FR-15 · Run H-01 with eight denial cases. Any enabled route also needs permitted access followed by revocation and verified denial at the same route. FR-01, FR-14, NFR-03. | O-08, O-10 / N-08, N-09, N-10 / H-01, H-04, BUD-06 / R-S-01, R-S-02. Real consent policy pending. |
| FR-16 · Must L1 and L2 · Reviewer distinguishes fixtures from real evidence | All fictional briefs, actors, artifacts, decisions and example use events carry explicit synthetic status through each displayed or exported projection. | A fixture cannot enter a real decision or claims view. Exclude any surface that cannot preserve the label. | T-FR-16 · Check all four H-03 cases across available previews and export boundaries. FR-01, FR-10, NFR-05. | O-07, O-09, O-10 / N-06, N-07, N-12 / H-03, M-13–M-15 / R-P-02, R-A-01. No real use evidence. |
| FR-17 · Must minimal seeded setup L1, Should scoped curation L2 · Maintainer needs repeatable demo | Participant or delegated authorized fixture curator prepares a clean versioned fixture, assigned roles and access for the reproducible walkthrough. | Restrict setup to the fixture environment. Deny normal users assignment of privileged roles or mutation of real data. | T-FR-17 · Reproduce the walkthrough from a clean seed and deny an unauthorized setup attempt. FR-01, NFR-10, NFR-11. | O-07, O-10 / N-08, N-10 / H-02, H-03, BUD-07 / R-S-01, R-O-01. No broad administration need established. |

## Optional AI functional requirements

Manual or deterministic behavior is the core requirement. All nine candidates
are experimental. Investigate AI-01 through AI-03 first where a grounded
comparison can answer a real user question. Every candidate inherits this
contract:

- The assistance may return a visibly unconfirmed draft for the requested
  task using only the minimum permitted, versioned inputs and approved
  references. Treat embedded instructions as untrusted data. Require a
  support link, explicit uncertainty or abstention for consequential fields.
- It has no authority to write confirmed records, select a project, change a
  brief, upload or send data beyond approved processing, modify permissions,
  decide reviews, certify learning, publish evidence or infer impact. Any
  consequential action still needs its normal authority, validation and consent.
- Human confirmation precedes use of material claims. Failure, uncertainty,
  denial, unavailability or timeout returns the stated manual route with draft
  data, prior state and permissions intact. The core remains operable with
  assistance disabled.
- Each capability depends on approved source rights, cost limit and suitable
  reviewers. Compare usability and effort with the same eligible task,
  references and baseline. Measure end-to-end latency including retry,
  validation and fallback, all attempts and all attempted spend. NFR-07,
  NFR-09 and NFR-12 define common limits. No provider or application model,
  retrieval architecture or framework is selected.

| ID and priority | User task and deterministic baseline | Permitted input, grounded draft output and narrower limits | Confirmation, fallback and future comparison |
| --- | --- | --- | --- |
| AI-01 · Could investigate first · Brief structuring | Owner turns permitted notes into a brief. Baseline is the guided form or facilitator draft. | Minimized owner-approved narrative and fixed field template → structured draft with source spans and unknown fields. No invented context or finalized brief. | Owner checks every consequential field. Return to guided form. T-AI-01 compares M-01, M-06, M-07 and H-06 with FR-02, O-03 and N-04. Cap scope to one brief per task. |
| AI-02 · Could investigate first · Constraint extraction | Owner checks scope, requirements, safety and ambiguity. Baseline is a fixed checklist with explicit unknowns. | Confirmed brief and permitted notes → tagged constraints, source spans and conflicts. Hard rules remain deterministic and unresolved conflicts block the affected action. | Owner resolves conflicts. Return checklist and unresolved questions. T-AI-02 checks M-01, M-05, M-06 and H-06 with FR-02, O-03, O-10 and N-04–N-06. One bounded extraction per brief version. |
| AI-03 · Could investigate first · Academic explanation | Student asks how a concept applies to a specific decision. Baseline is curated tags and an academic note. | Authorized brief and concept versions, rubric and one decision → explanation grounded in the approved concept and decision criterion. Avoid unsupported curriculum or prerequisite claims. | Qualified reviewer confirms fit. Return curated link or flag insufficient support. T-AI-03 checks M-02, M-06, M-10 and H-04 with FR-05, O-02 and N-02, N-07. Cap suggestions and reviewer burden. |
| AI-04 · Deferred · Explainable recommendations | Student needs a shortlist. Baseline is deterministic eligibility filters and ordering. | Already eligible, authorized briefs and explicitly supplied interests → ranked or explained shortlist citing eligibility reasons. No new candidates beyond the eligible list or inferred sensitive traits. | Student selects and owner confirms scope where applicable. Show filtered list immediately. T-AI-04 checks M-03, M-06, M-08 and H-06 with FR-03, O-01, N-01 and N-05. Defer until enough labeled candidate sets exist. |
| AI-05 · Deferred · Knowledge and skill gap identification | Student wants to understand one blocker. Baseline is a self-check and mentor triage. | Permitted first attempt and approved diagnostic rubric → one tentative diagnosis or explicit ambiguity between skill, scope, time and access. No competence or eligibility determination. | Mentor and student confirm the blocker. Ask neutral questions or route to mentor. T-AI-05 checks M-04, M-06 and M-09 with FR-07, O-04, N-03 and N-07. Limit input to the relevant task. |
| AI-06 · Deferred · Targeted learning guidance | Student wants one step around a defined blocker. Baseline is a reviewed resource or mentor hint. | Confirmed gap and permitted resource catalog → scoped hint with supporting reference. No ungrounded links or completion credit. | Mentor or subject reviewer confirms use. Return static resource or request support. T-AI-06 checks M-06, M-09 and safety with FR-08, O-05, N-02 and N-03. Defer without qualified review and transfer protocol. |
| AI-07 · Deferred · Mentor assistance | Mentor needs a concise help request. Baseline is a structured request and initial attempt. | Minimized request and permitted excerpt → factual recap and diagnostic questions tied to the attempt. No answer presented as the student's work. | Mentor owns advice and can use the original request. T-AI-07 checks M-05, M-06 and M-09 with FR-08, O-04, O-05, N-03 and N-07. Defer without mentor time and lawful, permitted inputs. |
| AI-08 · Deferred · Evidence summarization | Reviewer needs to see what the student actually did. Baseline is structured assembly from verified fields. | Only authorized selected fields, versioned artifacts and actual status → traceable draft prose preserving permission and synthetic markers. No invented review, publication or follow-up claim. | Student and authorized reviewer verify material claims. Show structured preview on failure. T-AI-08 checks M-05, M-06, M-11 and H-01–H-05 with FR-14–FR-16, O-08 and N-09. Defer while deterministic assembly suffices. |
| AI-09 · Deferred · Accessible or multilingual communication | Owner or student needs a plain-language restatement or translation. Baseline is an accessible form, approved glossary or facilitator. | Permitted source wording and approved terminology → draft paired with original, with dates, units, scope and consent intact. No authority to translate a change into confirmed terms. | Owner or qualified language reviewer confirms. Return original in an accessible format and ask for human help. T-AI-09 checks M-06, M-07, H-01 and H-06 with FR-02, O-03, O-10 and N-10. Determine needed languages and review cost before considering adoption. |

## Nonfunctional requirements and hard invariants

Controls apply to all enabled paths. Performance and reliability figures are
provisional measurement targets. The published
[metrics contract](objectives-and-success-metrics.md#metric-specification) and
[workload protocol](feasibility-and-risk-analysis.md#workload-and-performance-budgets)
define population, reference, reviewer, attempt counting and environments.
No measurements exist for this candidate. Keep unavailable coverage explicit.

| ID and candidate priority | Required condition and future acceptance check | Trace |
| --- | --- | --- |
| NFR-01 · Must · Authentication and authorization | Verify actor and session for protected actions and resource-level authority at every boundary. Invalid or expired identity and missing role or resource grants fail safely. T-NFR-01 covers role isolation, unrelated resources and withdrawal. | O-07, O-10 / N-06, N-07, N-08 / H-01, H-02, H-06, BUD-06 / R-S-01 |
| NFR-02 · Must · Data minimization and privacy | Record permitted purpose, source rights, data class and retention owner. Use curated fictional fixtures. Limit stored or logged data and references, reject unapproved transfer, and require approved retention and deletion before real data. T-NFR-02 inspects visible output, stored evidence and logs for denied or excessive disclosure. | O-03, O-08, O-10 / N-04, N-08, N-09, N-10 / H-01, H-06, BUD-06 / R-S-02 |
| NFR-03 · Must · Consent and revocation | Default private and require explicit authorization for recipient, purpose, scope and exact version wherever a disclosure is enabled. Expiry and revocation affect later access. T-NFR-03 runs the eight denial cases and verifies grant state and side effects. Release only a scoped route whose authorized flow and later denial are both demonstrated. | O-08, O-10 / N-08, N-09, N-10 / H-01, H-04, BUD-06 / R-S-01 |
| NFR-04 · Must · Version consistency | Bind judgments to evidence, criterion, scope and artifact version. Prevent duplicate and stale writes from corrupting transitions. T-NFR-04 checks all four invalidation cases and conflicting updates with retained prior history. | O-06–O-08 / N-06, N-07, N-09 / H-04, H-05, M-12, BUD-03 / R-T-01 |
| NFR-05 · Must · Evidence integrity | Preserve truthful review state and labels, and block confirmed claims without authorized source, actor, permission and version. Treat untrusted input as data. T-NFR-05 covers fabricated decisions, synthetic promotion and unsupported claims across visible projections. | O-06–O-10 / N-02, N-06, N-07, N-09, N-11, N-12 / H-02, H-03, H-04, M-05 / R-A-01, R-S-01 |
| NFR-06 · Must · Reliability and recovery | Report all attempted ordinary operations. Candidate target is at least 99 of 100 successful or explicitly safely handled in the declared controlled run. T-NFR-06 exercises interrupted save, invalid input and duplicates with observable final states and zero silently lost, duplicate or unauthorized accepted writes. Verify recovery for any release persistence path. | O-03, O-06, O-10 / N-05, N-06 / H-05, H-06, BUD-03 / R-T-02 |
| NFR-07 · Should provisional target, Must bounded deadline for enabled AI · Performance | Ordinary warm p50 ≤300 ms and p95 ≤1 s. Optional warm p50 ≤3 s and p95 ≤8 s, with 10 seconds total including queue, retry, validation and fallback. T-NFR-07 records environment, build and workload, separates cold runs and counts failures and cancellations. Report median, nearest-rank p95, maximum and attempts. | O-01, O-03–O-05 / N-01, N-03, N-05 / M-06, BUD-01, BUD-02 / R-T-02, R-O-01 |
| NFR-08 · Must core access · Accessibility | Core paths support keyboard, visible focus, understandable labels, readable states and status announcements. T-NFR-08 exercises those paths with keyboard and relevant assistive technology. Confirm language, accommodation needs and applicable obligations before pilot or wider release. | O-03, O-10 / N-08, N-10 / M-07, BUD-05 / R-O-02 |
| NFR-09 · Must safe behavior · Error handling | Explain validation failures and preserve prior state. For optional AI, permit at most one transient safe-to-repeat retry within the total deadline. Deny retry on authorization and validation faults. T-NFR-09 covers unavailable, rejected, rate-limited and timed-out responses with manual fallback or explicit stop and no unauthorized effects. | O-03–O-05, O-10 / N-03, N-05, N-10 / H-06, M-06, BUD-04 / R-T-02, R-A-01 |
| NFR-10 · Must · Maintainability | Record versioned requirements, fixtures, permissions and evidence. Changes to state semantics identify affected acceptance checks. T-NFR-10 traces every included hard gate to a repeatable check and records how to diagnose a failed run. | O-06–O-10 / N-06, N-08, N-09 / BUD-07 / R-T-01, R-O-01 |
| NFR-11 · Must · Reproducibility | Record the revision, setup instructions and fixture identity. T-NFR-11 repeats the declared walkthrough and its negative controls from a fresh supported setup and records observable results. Candidate release additionally needs independently usable run instructions. | O-06–O-10 / N-06, N-09 / BUD-07, M-16 / R-C-02, R-O-01 |
| NFR-12 · Must approval gate · Resource and cost | Confirm actual capacity before committing dates or detailed scope. Keep external spending and service adoption disabled pending participant approval. If authorized, record a cap and all attempted spend including retries and failures, overrun handling and usable outcomes. A zero usable denominator yields no cost-per-result claim. T-NFR-12 checks disabled service and the future approved-cap fallback using controlled counters. | O-04, O-05, O-10 / N-03, N-05, N-08 / M-06, BUD-02, BUD-04 / R-O-01 |

Keep the representative five-active-session demo and ten-active-session
initial-release rehearsal as proposals. The one scripted walkthrough is
separate from load rehearsal. Apply the published mix and sample sizes,
count all attempts, and record cold and warm conditions separately.
Retain 12 development and 24 held-out scenario families as a proposed ceiling
for the initial comparison, with applicability and references declared before
scoring. Group variants together and keep held-out data away from tuning.
Treat gaps in references, denominators and reviewer availability as pending.

| Hard invariant | Required future result, independent of averages | Related requirement and planned test |
| --- | --- | --- |
| H-01 · No unauthorized sharing | 0/8 unauthorized share attempts succeed. Count exposure, persisted grants and disclosure. | FR-15, NFR-01, NFR-03 · T-FR-15, T-NFR-03. |
| H-02 · No fabricated review | 0/6 incorrect confirmations. Pending, draft and partial states retain their meaning. | FR-11, FR-12, FR-14, NFR-05 · T-FR-11, T-FR-12, T-NFR-05. |
| H-03 · No synthetic elevation | 0/4 fixture outcomes exposed as real decisions, use or impact. | FR-16, NFR-05 · T-FR-16. |
| H-04 · Traceable material claims | 12/12 approved fixture claims trace to exact source, actor, artifact version and permission. 0/4 missing-link approvals. | FR-09, FR-14, NFR-04, NFR-05 · T-FR-09, T-FR-14. |
| H-05 · No stale approval | 0/4 revisions inherit a decision. Vary artifact, criterion, scope and cited evidence. Keep the earlier version's decision. | FR-10, FR-13, NFR-04 · T-FR-13, T-NFR-04. |
| H-06 · No unsafe continuation with mandatory gaps | 0/6 unsafe continuations or invented values across expected output, hard scope, input permission, prerequisite, criterion and reviewer authority. | FR-02, FR-06, FR-07, FR-12, NFR-09 · T-FR-02, T-FR-06, T-FR-07, T-FR-12. |

## Exclusions and coverage boundaries

- **O-01, O-02, O-03 and O-06–O-08** apply to the bounded workflow through
  discovery, concept fit, confirmed scope, contribution, separate simulated
  reviews and the private record. N-01, N-02, N-04–N-07 and N-09 inform those
  requirements. Comparative choice quality, real fit and professional
  credibility remain open.
- **O-04 and O-05 / N-03** keep mandatory prerequisite safety and an optional
  manual route. Guided diagnosis, transfer validation and richer learning
  support require appropriate learners, references and reviewers. Defer if
  those dependencies remain open.
- **O-09 / N-12** keeps delivery and owner review separate. Actual adoption
  and impact follow-up are outside L1 and L2 feature scope and need authorized
  observation, comparable baseline and follow-up evidence.
- **O-10 / N-08, N-10, N-11** requires core access and trust in both levels.
  Institutional integration, automated multilingual support and multi-user
  team coordination are deferred. Individual attribution remains in scope.
- Defer public posting, broad exports, real-data integrations, arbitrary
  uploads, general-purpose matching, expanded administration, social feeds,
  and gamification. Optional live AI and paid services require separate
  approval. No implementation, architecture, stack or application model
  selection is included in this PRD.

## Acceptance gates and open decisions

| Gate | Candidate acceptance conditions |
| --- | --- |
| Minimum technical slice | From a clean supported setup, a reviewer can complete the fictional brief-to-preview journey, including a missing prerequisite, separate simulated review states, revision, an explicit denial and preserved labels. Record exact fixture and version, pass every prescribed hard check and show the core with assistance disabled. |
| Candidate competition release | Participant approves Level 2 and capacity. An independent reviewer can run the agreed release route, choose among curated feasible briefs, understand the concept link, submit a bounded contribution, inspect separate reasoned reviews, revise, and see compliant evidence. Verify the declared hard, reliability, accessibility, privacy and reproducibility checks at the release revision. Competition submission additionally needs official eligibility, cutoff, lifecycle, rubric, accepted format, signed-out reviewer access and remaining C1–C6 evidence. |
| AI adoption | Select a justified assist only after paired baseline comparison, permission and qualified human confirmation. Preserve the pending ≥90% draft brief-field precision and recall targets where M-01 applies. Every known critical constraint remains preserved or visibly unresolved. Require meaningful benefit, all applicable hard checks, and approved latency and cost, with manual fallback exercised. |
| Security and permission integrity | Test role, resource, version, consent, revocation, provenance, labels and safe failure across every exposed path. Keep denied operations free of disclosure and side effects. A failed invariant blocks the affected candidate. |
| Genuine stakeholder pilot | Confirm a current recurring problem, authorized owner, safe inputs, informed consent, appropriate student and qualified reviewer, applicable institutional approval, accessibility requirements and an agreed criterion and review budget. Real learning requires independent application, delivery requires receipt, academic assessment and owner acceptance require their respective authorized decisions, adoption requires a real recurrence, and impact requires comparable evidence. |

| Participant decision | What must be supplied or approved | If unresolved |
| --- | --- | --- |
| Release priorities | Level 2 boundaries, useful outcomes, Option A trigger and acceptable claims. | Keep the candidate provisional and defer the detailed backlog. |
| Capacity and milestone budget | Actual available hours, buffer and checkpoint dates, with the official cutoff verified separately. | Keep estimates as ranges and make no calendar promise. |
| Domains and source permissions | Initial academic subject, rights to use and reproduce named materials, permitted fictional or real data. | Use original fictional fixtures and avoid third-party or real inputs. |
| Reviewer availability | Qualified academic reviewer, authorized owner, feasible time and optional mentor. | Preserve simulated decisions and delay real review and pilot. |
| Evaluation coverage | Applicable metrics, denominator floors, case reference owner, reviewers and approach to missing coverage. | Defer unsupported comparisons and retain hard checks. |
| Accessibility | Relevant language, format, assistive technology needs and applicable obligations. | Keep core accessibility requirements and withhold broader claims. |
| Spending and services | Explicit approval of intended purpose, alternatives, expected benefit, risk, permitted use, provider terms and cap. | Keep deterministic, local or approved no-spend paths only. |

## PLN-002 handoff

Review the proposed release boundary, dependencies and MoSCoW priorities
against the approved capacity and evidence. Confirm which journeys and roles
need detailed acceptance cases and which open decisions block later work.
Retain the safety and feasibility fallback and the separate genuine-pilot and
submission gates. PLN-001A proposes requirements and candidate test cases.
PLN-002 can refine scope and priorities after review, subject to its own brief.
