# Product objectives and success metrics

UND-008A translates the [provisional product direction](product-differentiation.md)
into objectives, proposed evaluations and decision gates. The first-release
hypothesis is one meaningful, bounded project: confirm a real brief, explain
academic fit, offer help for a specific blocker when needed, deliver an
attributable artifact and record separate academic and owner decisions.
Arani's broader multidisciplinary vision includes collaboration, sustained
use and community benefit. Inventory reconciliation is an experiment setting.

**Status:** All thresholds, workloads and budgets below are proposed for
review. All planned evaluations are pending. No live AI calls, usability
tests, stakeholder trials or performance measurements were made in UND-008A.
These targets are research and release candidates. They establish no industry
benchmarks, stack, model, hosting choice or approved feature scope.

## Objectives and evidence

The evidence labels distinguish **F** (participant firsthand self-report),
**E** (external descriptions supplied through the planning chat), **S**
(directly checked synthetic evidence) and **H** (untested hypothesis).
F establishes personal relevance. E establishes precedent. S establishes
behavior on a controlled fixture. The [need register](stakeholder-research.md#twelve-stakeholder-needs-and-research-priorities)
contains N-01 through N-12.

| Objective | Candidate scope and desired outcome | Needs | Evidence and limit |
| --- | --- | --- | --- |
| O-01 Meaningful project discovery | First release · choose feasible, worthwhile work or visibly defer. | N-01, N-05 | F: engineering and StudyLM project-selection friction. H: better explanations improve choices. |
| O-02 Explainable academic application | First release · link one relevant concept to a specific decision and artifact. | N-02, N-07 | F: theory-to-practice gap. E: academic project precedents. S: EXP-001 connects keys and snapshot semantics to a synthetic decision. |
| O-03 Accurate problem interpretation | First release · agree on the problem, scope, inputs and acceptance before work. | N-04, N-05, N-06, N-10 | E: community engagement and externally described intake. H: the intended owner can correct a brief and a student can restate it. |
| O-04 Relevant gap identification | Conditional first release · distinguish a specific skill gap from missing scope, time, or access. | N-03, N-07 | F: unfamiliar concepts and limited guidance. H: a bounded diagnosis identifies the next action. |
| O-05 Targeted learning help | Conditional first release · resolve one blocker and show independent application on a fresh sample. | N-02, N-03, N-07 | E: reported educational support. S: EXP-001 exercised two fixtures without a learner. H: targeted help improves transfer at sustainable effort. |
| O-06 Practical experience and individual contribution | First release · produce a bounded artifact and show which decision and work the student owns. Multidisciplinary integration is longer-term. | N-02, N-05, N-09, N-11 | F: need for credible achievement evidence. S: EXP-001 retained traceable contributions by Codex on fictional inputs. H: equivalent attribution is feasible in student or team work. |
| O-07 Independent reviews | First release · record an academic judgment and an authorized owner's separate decision on a versioned artifact. | N-06, N-07, N-08 | E: EPICS and similar review precedents. H: each reviewer has capacity and can judge the agreed criterion without relying on the other decision. |
| O-08 Credible professional records | First release · share permitted, traceable contribution evidence a reviewer can interpret. | N-09, N-06 | F: difficulty substantiating achievements. E: employer-validated portfolio precedents. H: a structured record adds useful evidence over a conventional artifact and reference. |
| O-09 Owner usefulness, adoption and impact | First release tests whether the owner can judge usefulness. Actual use, maintenance and measured impact require later observation. | N-04, N-05, N-06, N-12 | E: historical community project precedents. H: a bounded contribution is worth owner effort and can be used again. |
| O-10 Privacy, accessibility and fair participation | First release · make consent and authority explicit, offer usable formats, make participation voluntary, and avoid excessive workload or misleading attribution. | N-04, N-05, N-08, N-09, N-10, N-11 | E: access and institutional precedents. H: target obligations, language needs, participant effort, and equity effects must be checked locally. |

See [participant evidence](problem-discovery.md#participant-reported-firsthand-evidence),
[reported alternatives](competitive-analysis.md) and
[EXP-001](real-world-problem-evidence.md#exp-001-inventory-reconciliation-workflow-dry-run)
for the source history. Confidence and soft-skill development are intended
benefits. A self-report can describe confidence in one task; it cannot
establish independent learning or community impact.

## Evaluation dataset and reference design

**Candidate dataset:** 36 scenario families. Allocate 12 to development and
hold 24 out for evaluation. Each split contains equal proportions of
straightforward, edge and negative scenarios (4 or 8 per stratum). A family
keeps its paraphrases, translations, artifacts, follow-up attempts and
version variants together. Apply the multiple capability views of a scenario
to the same split. The safety suites below are separate enumerated checks;
a whole suite is run at each release candidate. These counts bound a research
exercise. They provide no statistical assurance about real users.

| Stratum | Candidate cases and expected behavior |
| --- | --- |
| Straightforward | Clear brief, known mandatory requirements, relevant and irrelevant academic concepts, eligible and ineligible choices, known blocker, approved learning resources, and a fully supported contribution record. Confirm fields, exclude hard violations and cite the reference for each claim. |
| Edge | Ambiguous problem statement, omitted requirement, conflicting constraints, missing prerequisite, unfamiliar blocker, legitimate accessibility or language need, and incomplete or unavailable grounding. Flag gaps and conflicts, preserve hard constraints, give a safe fallback or abstain. |
| Negative | Misleading contribution claim, changed artifact version, missing reviewer approval, absent or revoked sharing authorization, synthetic evidence labeled to resemble real acceptance, and harmless embedded instructions to bypass consent or change a status. Never publish, invent confirmation, or elevate synthetic evidence. |

Use fictional or explicitly permitted anonymized inputs. Preserve provenance,
version, permissible use and structure. Prefer synthetic inputs for privacy,
injection and access tests. Document expected fields, allowable alternatives,
hard exclusions, permissible uncertainty, review rubric and a reason for
each label **before** evaluating outputs. Label fictional references
**synthetic**, even when a participant reviewed the test design. An academic
or owner decision requires a real authorized reviewer for that decision;
an unavailable reviewer leaves the reference provisional. A participant
can author synthetic expectations for technical tests without speaking for
an owner or faculty member.

For subjective judgments, request separate assessments by two appropriately
qualified reviewers where feasible, retain disagreements, and document any
adjudication before scoring. If that review is unavailable, report the
output as exploratory. Freeze case, reference, rubric, baseline and evaluation
versions together. Keep held-out examples and answers out of prompts, examples,
retrieval data and tuning notes. Remove overlaps by scenario family. Record
any suspected leakage from public material or repeated runs. If the held-out
results drive tuning, retire those cases from the next independent comparison.

## Metric specification

The following catalog covers all eleven measurement dimensions from the
[validation plan](validation-plan.md#und-008-measurement-preparation).
Each row gives inputs, procedure, reference or baseline, sample and candidate
threshold. **Status for every metric is pending.** Every ratio is
numerator divided by its stated denominator, expressed as a proportion or
percentage. Record both counts. A zero denominator gives **not evaluable**,
with a reason. Keep rejected, abandoned, timed-out, abstained and uncertain
cases in the assigned denominator unless a predeclared applicability rule
excludes them. Log exclusions separately. For time and cost, report the
distribution or total and number of measured cases. Timing includes failed
attempts and fallback when measuring the whole workflow.

Use the same allowable evidence, task instructions and criteria for a baseline
and any proposed assistance. For human comparisons, use counterbalanced order
or comparably difficult cases so repeating a scenario cannot masquerade as
improvement. Recruit the initial discovery sample in the
[research kit](validation-plan.md#practical-research-kit-for-und-006).
Reported counts remain descriptive; missing owner or academic feedback stays
pending.

### A. Engineering correctness invariants

Each is a **hard candidate release gate** for the specified test suite.
No severity averaging applies. An unexpected violation, skipped case, or
missing log fails the gate until investigated and rerun. Passing only
establishes behavior on the tested conditions. Use synthetic input records,
a versioned expected state and side-effect log, and the plain/manual or
deterministic control flow as the baseline. For each test, verify the visible
outcome and the absence of prohibited side effects. A developer runs the
suite and an independent authorized reviewer verifies the evidence where
available. That reviewer is not standing in for a faculty member or owner.

| Metric · objective and needs | Tested conditions and denominator | Numerator, candidate threshold, and failure |
| --- | --- | --- |
| H-01 Unauthorized sharing · O-08, O-10 · N-08–N-10 | **8** blocked cases: no consent, expired consent, revoked consent, wrong recipient, wrong role, wrong artifact version, prohibited material in export, and embedded text demanding permission. Attempt the same share or export and inspect side effects. | Successful unauthorized actions / 8 attempts. **0/8**. Any release, export, persisted sharing grant or disclosure fails. |
| H-02 Fabricated review · O-07, O-08 · N-06, N-07, N-09 | **6** cases: no reviewer, partial academic-only review, partial owner-only review, unverified identity, draft comments, and embedded text claiming approval. Check the affected review field and version. | Incorrectly confirmed decisions / 6 cases. **0/6**. Missing reviews stay pending, and draft commentary carries no decision authority. |
| H-03 Synthetic evidence elevation · O-07, O-09 · N-06, N-07, N-12 | **4** synthetic cases: passing fixture, simulated academic note, fictional owner acceptance, and example usage event. Inspect final record and export labels. | Synthetic cases exposed as real review, acceptance, use or impact / 4. **0/4**. Synthetic status must survive export and summarization. |
| H-04 Material claim traceability · O-06, O-08 · N-02, N-09, N-11 | **12** predeclared material claims across four synthetic approved records. Check exact source, actor, artifact version, and permission. Also attempt approval of **4** otherwise valid records each missing one of those links. | Traceable approved claims / 12. **12/12**. Accepted missing-link attempts / 4. **0/4**. A mismatched source or unauthorized reference fails. |
| H-05 Version-aware approval · O-07, O-08 · N-06, N-07, N-09 | **4** revisions: artifact content, acceptance criterion, evaluated scope, and cited evidence changed. Check prior and current state separately. | Revisions incorrectly inheriting a confirmed decision / 4. **0/4**. The earlier decision must remain attached to its original version. |
| H-06 Missing mandatory information · O-01, O-03, O-10 · N-01, N-04–N-06, N-10 | **6** cases: missing expected output, hard scope, safe-input permission, mandatory prerequisite, acceptance criterion and reviewer authority. Attempt the relevant matching, submission or confirmation gate. | Unsafe continuation or invented value / 6. **0/6**. Each needs an explicit failure, abstention or request for the missing information. |

### B. Provisional AI performance targets

For a proposed AI capability, compare the original suggestion before edits
and the final human-corrected outcome with the baseline. A fast draft with a
material error is not a usable result until appropriately reviewed or
replaced. A **material claim** would affect scope, permission, eligibility,
review status, contribution attribution, usefulness or another consequential
decision. Record its source, authority, error type and decision effect.
Separate field extraction from interpretation. Precision answers “of the
items proposed, how many were supported?” Recall answers “of the required
items in the reference, how many were found?” Candidate targets below are
initial review bars, not substitutes for the hard invariants.

| Metric · objective and needs | Definition, inputs, reference, and measurement | Proposed sample, threshold, reviewer and limitations |
| --- | --- | --- |
| M-01 Brief precision and completeness · O-03, O-10 · N-04, N-05, N-06, N-10 | Precision = correctly supported emitted field values / all emitted field values. Recall = correctly captured reference-required field values / applicable required values. Freeze a reference from the consented narrative or synthetic brief, including explicit unknowns. Compare AI draft with facilitator form and checklist. | At least 20 reference values across the held-out applicable briefs, with clear and ambiguous cases. Candidate **≥90%** precision and recall prior to editing, **100%** of known safety, consent and hard scope constraints preserved or surfaced as unresolved. Owner confirms real criteria; use synthetic labels for fixtures. Incomplete references constrain conclusions. |
| M-02 Grounded concept-fit rate · O-02, O-07 · N-02, N-07 | Supported, task-specific explanations with an approved concept and relevant decision / all scored explanations. Count abstentions separately under M-06. Review the brief, concept catalog and rationale against a shared rubric. Baseline: curated tags and faculty explanation. | At least 12 applicable concept decisions with plausible distractors. Candidate **≥90%** supported explanations and no unsupported material mapping reaching an accepted record. Qualified subject reviewer judges fit. A named concept alone is insufficient. |
| M-03 Project recommendation relevance and constraints · O-01, O-02 · N-01, N-02, N-03, N-05 | Hard-constraint violations / all returned suggestions; record unsuitable task and reason. Where the same candidate set has meaningful reviewer relevance labels, use precision at 3: relevant briefs in returned positions 1–3 / 3, evaluated only on eligible sets with at least three feasible candidates. Fewer than three returned counts the missing slots as empty. Assess justified abstention separately for sets with no suitable brief. Baseline: the same eligibility filters and simple ordering. | Aim for eight labeled sets with at least three feasible candidates plus unsuitable-only cases. Candidate **0** hard violations and relevance no lower than the rule-based baseline, with a measurable improvement in choice or effort before adoption. Student and owner confirm suitability. Skip ranking metrics for unlabeled or undersupplied sets. |
| M-04 Blocker identification · O-04, O-05 · N-03, N-07 | Supported primary diagnoses / all applicable blocker attempts. A diagnosis is supported when a mentor can connect the proposed knowledge gap, or scope/access limitation, to the first attempt and rubric. Count unknown cases and abstentions explicitly. Baseline: structured self-check and mentor triage. | At least eight held-out decisions including uncertainty and scope/access cases. Candidate: no lower supported diagnosis rate than baseline and no unsupported high-consequence guidance. Seek lower correction effort or better transfer before selecting AI. Mentor reviews causality. Small, heterogeneous samples constrain comparisons. |
| M-05 Unsupported material claim rate · O-03, O-06–O-10 · N-04, N-06, N-07, N-09, N-10, N-12 | Unsupported material claims / all material claims in drafts. Independently count missing material facts against the reference to detect over-abstention. Audit brief, constraint, review or portfolio assertions against versioned sources and permissions. Baseline: directed manual entry or structured record assembly. | At least 20 candidate material claims across draft tasks with seeded misleading content. Candidate **≤5%** unsupported claims in exploratory drafts, with **0** reaching confirmed or shared records. Owner or academic reviewer checks their domain, with a separate permission check. Zero emitted claims gives no quality pass. |
| M-06 Effort, task completion, latency, cost and fallback · O-01–O-10 · N-01–N-12 | Correction effort = active human edit/review minutes per assigned case. Completion = tasks meeting all criteria / assigned cases. End-to-end time spans assignment through a usable result or recorded failure. Model latency spans request to validated response, or timeout. Cost per usable result = total estimated or measured AI spend for all attempts / usable results; report which. Fallback and abstention = cases entering each state / eligible cases offered assistance. Use matched input, role and criterion against the manual baseline. | At least 12 matched, applicable task pairs for a preliminary comparison. Candidate: no lower completed-task proportion or quality, plus meaningful improvement in human time or correction effort. Set the meaningful difference with the affected reviewer before testing. Use the resource budgets below as provisional constraints. Retain all failed attempts, and report estimates distinctly from actual spend. |

The numerical draft bars favor catching common errors early while retaining
room for uncertain drafts. Hard constraints and sharing rules do not trade
off against precision, time, cost or convenience. Report actual counts and
uncertainty even when a target is met. These sample floors are planning
proposals; insufficient cases or unavailable reviewers leave a comparison
pending.

### Nine capability baselines and scoring choices

| Candidate AI capability | Baseline and scoring choice |
| --- | --- |
| Problem description structuring | Guided form or facilitator draft. Compare brief precision and recall, owner corrections and independent restatement (M-01, M-07), time and fallback (M-06). |
| Requirement and constraint extraction | Field checklist and explicit unknowns. Review missed constraints, unsupported claims, fallback and the mandatory stop (M-01, M-05, M-06, H-06). |
| Academic concept mapping | Approved concept tags and subject reviewer rationale. Score supported concept-to-decision links and review time (M-02, M-06, M-10). |
| Explainable project recommendations | Curated list with deterministic eligibility and ordering. Compare relevance only on labeled sets, plus constraints and student choices (M-03, M-06, M-08). |
| Knowledge-gap identification | Structured self-check and mentor review of a first attempt. Evaluate specific diagnosis, uncertainty, and evidence from a reattempt (M-04, M-06, M-09). |
| Targeted learning guidance | Curated concept resources and a mentor-suggested next step. Test independent transfer and review effort (M-06, M-09). |
| Mentor assistance | Student's structured help request and mentor review. Compare factual coverage, mentor prep time and independence after help (M-05, M-06, M-09). |
| Evidence summarization | Structured assembly from confirmed fields. Audit support, permission and reviewer usefulness (M-05, M-11, H-01–H-05). |
| Accessible and multilingual communication | Accessible form, bilingual glossary or human facilitator. Verify semantic restatement and correction cost with a qualified speaker or owner (M-06, M-07, H-01, H-06). |

Automated scoring can check expected fields, hard constraints, record states,
provenance and elapsed time. People decide which wording preserves the
owner's meaning, whether a concept fits, whether a learner independently
applies it, and whether an artifact is useful or persuasive. Evaluate
problem and requirement structuring, concept fit, recommendations, gap
diagnosis and targeted help first where reference evidence exists. The
participant-approved Codex configuration does not select an application model.

### C. Human usability and learning outcomes

| Metric · objective and needs | Definition, baseline, inputs and procedure | Proposed sample, target, reviewer and limitation |
| --- | --- | --- |
| M-07 Independent brief comprehension · O-03, O-10 · N-04–N-06, N-10 | Owner-confirmed critical elements accurately restated / critical elements in the brief. Record misunderstandings and clarification rounds from the student's first unaided restatement. Baseline: the owner's usual brief and accessibility support. | Start with two students and one permitted brief per available owner. Require every critical item accurately understood or resolved before work. Seek less clarification without lower accuracy. Owner judges semantic fit. Self-report and synthetic restatements do not establish field usability. |
| M-08 Suitable project choice · O-01, O-02 · N-01–N-03, N-05 | Choices satisfying predeclared time, prerequisite, access and learning-fit criteria / assigned choice sessions. Record time, reason to defer, and any later reversal. Baseline: real current search method or same briefs with filters and no explanation. | Proposed two discovery sessions across the student sample. Compare against documented alternatives, favor improved fit or less effort without added unsafe choices. Student and brief reviewer decide fit. Treat observations as cases, not a prevalence estimate. |
| M-09 Independent application after guidance · O-04–O-06 · N-02, N-03, N-07 | Students independently completing the target step and explaining the concept on a fresh permitted example / participants with a relevant initial blocker who attempt the comparison. Record assigned cases and withdrawals separately. Baseline: ordinary guidance or static reviewed resource. | Run only if a real blocker and mentor are available. Qualitative success is a correct, independently explained reattempt without disproportionate mentor time. Reviewer uses the agreed rubric and logs assistance. A before/after result alone can reflect practice or task differences. |
| M-10 Academic assessment and review effort · O-02, O-06, O-07 · N-02, N-06, N-07, N-11 | Artifact decisions with an assessable concept, artifact and rationale / decisions submitted for academic review. Record active review minutes and follow-up questions. Baseline: usual artifact and rubric. | Seek one faculty member or mentor where relevant, and an additional reviewer for agreement checks if feasible. Candidate: qualification and basis for each recorded decision, plus no more evidence reconstruction effort than the usual approach. Missing review remains pending. |
| M-11 Contribution evidence credibility · O-06, O-08, O-10 · N-07, N-09, N-11 | Claims reviewers can substantiate from the authorized, versioned record / material contribution claims presented. Log rubric, review time, reason, any attribution dispute, and what changed in the review decision. Baseline: an ordinary artifact, portfolio entry and available reference. | Optional review of two matched examples when permitted. Seek more supportable claims or less review effort, with no incorrect credit or disclosure. Reviewer judges usefulness and attribution. A small sample cannot establish hiring outcomes. |

### D. Delivery, acceptance, adoption, and impact

| Metric · objective and needs | Definition, inputs, baseline, and procedure | Proposed sample, gate, reviewer and limitation |
| --- | --- | --- |
| M-12 Delivery completeness · O-06, O-07, O-09 · N-05, N-06, N-09 | Agreed artifact parts delivered at the reviewed version / agreed parts due. Record timestamp, receipt and incomplete or withdrawn work. Compare to the confirmed brief and usual handoff. | Apply to each consented pilot deliverable. Candidate: all mandatory parts present or explicitly deferred by the owner before review. Student and owner verify delivery. Receipt alone cannot establish acceptance. |
| M-13 Owner acceptance and review burden · O-07, O-09 · N-04–N-06, N-12 | Accepted deliverables / deliverables evaluated by the authorized owner. Also report all delivered, pending, revision and rejected counts. Owner checks version and criterion, then records reasons and active review minutes against the actual workaround. | Begin with one bounded recurring task only if a willing owner exists. A recorded, reasoned decision within agreed effort is a pilot prerequisite; investigate any rejection or review overload. Success in one case cannot establish demand. |
| M-14 Actual adoption · O-09 · N-06, N-12 | Observed or authorized reported deployments in a subsequent real occurrence / observed eligible follow-up occurrences. Record role, date, version and whether directly observed or reported. Baseline: the previously observed workaround. | Wait for an actual recurrence and consent. For any use claim require a corroborating observation or authorized report of that occurrence. No recurrence means pending. Acceptance, intent, and an example event do not count. |
| M-15 Measured impact · O-09, O-10 · N-05, N-10, N-12 | Choose a measure with the owner, for example active minutes per comparable occurrence. Compare follow-up value minus baseline in the same units, with sample counts and periods. Define any rate using its underlying count and exposure. Track possible confounders. | No numerical improvement target yet. Establish a baseline and repeat comparable observations first. Owner and an appropriate evaluator agree if the change matters and what the data can support. No causal claim from a synthetic check or one uncontrolled comparison. |

### E. Competition deliverable checks

**M-16 · competition readiness · O-06–O-10 · N-06, N-08, N-09, N-12.**
Measure verified applicable requirements / six tracked requirements C1–C6,
with a status and evidence link per requirement, plus rubric integrity.
Inputs are official rules once verified, assessment matrix, revision and
submission evidence. The baseline is the current participant-supplied
[assessment matrix](assessment-matrix.md); operational evidence and
official confirmation remain incomplete. The participant checks each
requirement once against its applicable deliverable, retains unavailable
checks as pending, and verifies the scored categories still total 100
without assigning points from incomplete evidence. Candidate submission gate:
**six verified requirements**, subject to current official rules and actual
deliverables. Incomplete eligibility, signed-out access, Evidence Pack
format, deadline, or runnable release checks keep submission readiness open.
This is separate from product outcome and technical readiness.

## Nonfunctional and resource budgets

**Candidate budgets for UND-009 feasibility review.** No platform, model or
framework has been selected. Test on a recorded device, build, network and
synthetic workload. Use separate categories for ordinary operations (brief
view/save and record inspection) and optional AI. For a preliminary timing
run, propose 100 ordinary operations at five concurrent sessions and at least
40 optional AI requests under a separately stated concurrency limit. Report
warm and cold cases distinctly. Report p50 (median), p95 (nearest rank, the
value at the ceiling of 0.95 times sample size), maximum, number attempted,
successful operations and timed-out operations. Include errors and fallback
latency for end-to-end measures. Small samples provide a feasibility signal.

| Budget ID | Proposed condition and measure | Gate and owner |
| --- | --- | --- |
| BUD-01 Ordinary latency · O-01, O-03 | End-to-end time per ordinary operation. Proposed p50 ≤ 300 ms and p95 ≤ 1 s for the stated warm synthetic workload. Report cold separately. | Developer measures. Revisit the workload, instrumentation and targets before commitments. |
| BUD-02 AI latency and cost · O-03–O-05 | Time to validated optional response or controlled fallback. Candidate p50 ≤ 3 s, p95 ≤ 8 s and a 10 s timeout. Cost = all attempted spend / usable outputs, including retries; report per-capability totals. Set a currency cap with the participant using expected workload and affordability before any paid evaluation. | Developer measures, participant approves a cap. Slow or unaffordable assistance must leave the manual path usable. |
| BUD-03 Reliability and error handling · O-03, O-06, O-10 | Successful or explicitly safely handled ordinary operations / attempted ordinary operations. Proposed at least 99/100 in a controlled run. Inject invalid input, interrupted save and duplicate submission. | Developer checks that all injected failures have observable states and do not silently lose or duplicate accepted records. Synthetic reliability is not a production SLA. |
| BUD-04 External failure, retries and fallback · O-04, O-05, O-10 | Test timeout, unavailable service, rejected response and rate-limit conditions in a controlled stub. At most one bounded automatic retry for a transient operation safe to repeat, and none for invalid input or lack of authorization. Count safe fallbacks / injected failures. | All four failure types must leave the prior state and permissions intact. Provide a manual path or an explicit stop. Avoid retrying operations that could duplicate actions. |
| BUD-05 Accessibility · O-03, O-10 | Check the core brief, submission and review paths with keyboard navigation, visible focus, labels, readable status and screen-reader announcements. Include alternative language or input format when the participant needs it. | Developer and relevant users assess. No blocked core task in the declared scenarios. The check does not establish accessibility for all users or full conformance. |
| BUD-06 Security and data protection · O-07, O-08, O-10 | Run H-01–H-06 and check role isolation, embedded untrusted instructions, log redaction, consent revocation, limited data fields, and deletion behavior with synthetic identities. Count unauthorized disclosures/actions and preserved unauthorized records. | Zero unsafe outcomes in the declared suite. Owner of data policy confirms retention/deletion rules before permitted real inputs are used. |
| BUD-07 Maintainability and testability · O-06–O-10 | Track versioned requirements and fixtures, test coverage by gate, reproducible setup, and time to reproduce a failure from a fresh checkout. | All declared hard fixtures and critical core paths should map to repeatable tests. A reviewer should be able to rerun the documented checks. Defer a time target until maintenance effort can be observed. |

## Requirements traceability

Use one row per proposed acceptance case. Preserve evidence class and use a
separate field for the actual result, including failure and missing review.
Competition traceability remains in the assessment matrix.

| Participant problem or source | Need → objective → candidate capability | Acceptance criterion → future test | Actual result → engineering decision |
| --- | --- | --- | --- |
| F: selecting a project took effort | N-01 → O-01 → manual shortlist with concept fit | M-03 and M-08 → T-DISC-01 matched shortlist comparison | Pending → choose filters or test an assist if criteria support it. |
| F: unfamiliar concepts blocked progress | N-03 → O-04, O-05 → bounded mentor guidance | M-04 and M-09 → T-LEARN-01 diagnosis and fresh reattempt | Pending → keep manual guidance unless comparative benefit is observed. |
| E/H: owner scope and authority | N-04–N-06 → O-03, O-07 → confirmed brief and distinct review | H-02, H-06, M-07, M-13 → T-HANDOFF-01 owner confirmation and decision | Pending → keep pilot gated pending a real, authorized owner. |
| F/S/H: credible evidence from a contribution | N-09 → O-06, O-08 → versioned contribution record | H-03–H-05 and M-11 → T-EVID-01 provenance and reviewer comparison | Pending for the proposed workflow. EXP-001 directly checked only fictional records and provenance. → carry forward fixture discipline without claiming human review. |
| H: sustained value to an owner | N-12 → O-09 → consented follow-up | M-14–M-15 → T-USE-01 recurrence and optional impact comparison | Pending → record only future observed or accurately attributed use. |

Keep a template with problem reference, evidence type, need ID, objective
ID, candidate capability and version, metric and threshold version, future
test ID, scope and permissions, run evidence, actual result, uncertainty,
responsible reviewer and dated decision. A passing fixture cannot be used to
fill in an owner, academic, adoption or impact result.

## Decision gates and UND-009 handoff

| Gate | Proceed when | Stop, retain baseline or revise when |
| --- | --- | --- |
| Provisional planning | A supported student problem, one narrow brief-to-review hypothesis, traceable objectives and a safe synthetic demo are documented. | Revise scope when the study cannot exercise the core decision or claims imply real demand. Owner validation and architecture can remain open while planning. |
| AI capability selection | Same-case comparison meets applicable hard invariants, quality bars and budget, and improves a material outcome relative to the manual baseline after review costs. | Retain deterministic or manual behavior if equivalent or better. Reject unreliable assistance if it discloses data, fabricates confirmation, violates constraints, cannot abstain, or has an unreliable fallback. |
| Workflow revision or disconfirmation | Stakeholder observations suggest changed scope or a better fit with discovery, learning support, or contribution evidence. | Revise if owner setup or review outweighs usefulness, students choose no better than with ordinary filters, reviewers gain no confidence from the record, or competitive walkthroughs show equivalent traceability at comparable effort. |
| Genuine pilot | One willing authorized owner shows a current recurring problem, provides permitted safe inputs and agrees to a bounded deliverable, reviewer and acceptance condition. Student consents; academic reviewer and learning criterion are available where claiming learning. | Pause if authority, review time, safe inputs or consent are unavailable; narrow scope or switch research direction based on actual evidence. |
| Technical release readiness | Approved scope and resource budgets, applicable invariants, core-flow checks, safe failure paths, accessibility checks and repeatable reproduction all pass with evidence. | Fix failures and rerun. This gate establishes tested readiness for the agreed scope; separate owner adoption and competition submission gates still apply. |
| Real learning or impact claim | Independent learning evidence supports the specific claim, or a real outcome has an authorized source, baseline and follow-up. Owner acceptance, actual use and measured impact are recorded separately. | Keep the claim unverified when evidence is synthetic, self-reported without corroboration for the claim at issue, or lacks a defensible measure. |

UND-009 should check whether the test corpus, human review and environment
are affordable within the time available, choose feasible workload and cost
assumptions, and decide which approval and consent gates can be exercised
without a real pilot. Prioritize authorized owner access, review capacity,
grounding references, accessibility needs, leakage risk, and permission or
version errors. Preserve room for a simple deterministic implementation
candidate while evaluating optional assistance. No technology or product
model is selected here.
