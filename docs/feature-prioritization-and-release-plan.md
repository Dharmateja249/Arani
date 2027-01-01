# Feature prioritization, backlog and release plan

**PLN-003A · Proposed for participant approval.** Option C remains the
preferred planning candidate. This document prioritizes the published
[PRD](product-requirements.md) and [workflow specification](user-journeys-and-workflows.md).
It leaves both source documents, architecture, implementation and final
release approval open. All tests, outcomes and milestone gates are pending.

## Release boundaries and priority method

| Level | Candidate capability boundary | Exit condition |
| --- | --- | --- |
| **Level 1 · Minimum complete technical slice** | Seeded fictional curator, student, owner and academic reviewer with scoped roles. One curated brief, permitted concept reference and explainable fit. Mandatory prerequisites, tentative selection and confirmed active scope. Attributed decision, bounded versioned contribution, one receipt per delivery, separate simulated owner and academic decisions, reasoned revision and rejection, and a private evidence preview. Default denial, version consistency, provenance, synthetic labels and safe errors apply throughout. | A reproducible brief-to-preview walkthrough and prescribed hard suites against their actual boundaries. Verify the slice with AI disabled. A fixture walkthrough is an engineering checkpoint. |
| **Level 2 · Target competition release** | Retain the complete Level 1 journey and add a usable bounded intake flow, a curated set of meaningful choices, eligibility filters and reasons, permitted concepts with curated academic explanations, contribution and review workspaces, accessible review history and credible private evidence. Provide a responsive, clear product experience and independently runnable fictional walkthrough with repeatable checks. Keep authorization and synthetic classification in the runnable release. | Participant approves scope and capacity. Fresh evaluator can run the core journey and see evidence and safe failures. Acceptance, reliability, reproducibility, accessibility and authorized release-route evidence are recorded. Competition submission has its own eligibility, deadline, format and signed-out access checks. |
| **Level 3 · Longer-term platform** | Multiple disciplines, complementary teams with attributable work, richer learning support, institutional participation, genuine community projects and permitted follow-up. | Require verified need, permitted sources, qualified reviewers, accessible participation and sustainable capacity. Keep community and student outcomes separately evidenced. |

**Recommended additions for Level 2:** guided intake, comparative curated
discovery, readable decision history and a polished accessible walkthrough
add direct value to the same journey. Use curated academic explanations
as the baseline. Evaluate one bounded AI draft separately as a potential
differentiator only if reference quality, permission, safety and benefit
justify it. Live AI, expanded administration, mentoring and scoped in-app
sharing are outside the required release boundary.

**Fallback:** if confirmed capacity or ability to verify the role, review,
version and evidence slice is insufficient, propose Option A with curated
discovery and academic relevance, explainable eligibility and a safe
stop before contribution. Reassess competition fit with the participant.
Keep the six hard suites as project gates. Exercise applicable policy
boundaries and record which absent end-to-end routes were unexercised.
A failed safety check blocks the affected release candidate.

Use **Must** for a complete selected journey or safety gate, **Should**
for meaningful Level 2 usability once the core is stable, **Could** for
an independently gated benefit with spare capacity, and **Deferred** for
known exclusions or dependencies without evidence. Compare firsthand
relevance, precedent, user value and differentiation potential against
functional dependencies, solo effort, evaluation burden and security risk.
Safety is a prerequisite across levels. Relative effort is Low, Medium or
High for the proposed scope. It estimates complexity only and excludes
unconfirmed reviewer calendars. Evidence labels below distinguish firsthand
reports, external precedent, the synthetic exercise and untested benefits.
See the [Understand review](understand-stage-review.md).

## Module priorities

| Module | Priority and slices | Evidence, dependencies and deferral |
| --- | --- | --- |
| A · Problem Hub | Must curated brief L1, Should guided owner intake L2. E-B. | Bounded, legible scope supports academic project selection. Owner workflow remains unvalidated. Needs permission, mandatory fields and confirmed authority. Defer broad intake without owners or safe inputs. |
| B · Academic Intelligence | Must curated concepts and explanation L1/L2. E-C. | Firsthand learning friction and academic precedents support a specific explanation. Needs versioned permitted sources and qualified review for field claims. Defer automated breadth and new disciplines. |
| C · Discovery and Recommendations | Must bounded eligibility L1, Should filters and multiple curated choices L2. E-B. | Firsthand difficulty choosing projects. Choice benefit is untested. Depends on brief and prerequisite rules. Defer personalization and AI ranking. |
| D · Learning Workspace | Must mandatory prerequisite gate in E-D. Could static resource L2. Mentor workflow deferred. | StudyLM self-report supports the blocker hypothesis. Needs reviewed resources and separate independent transfer protocol before a learning claim. |
| E · Project Workspace | Must attributable contribution and versioned delivery L1/L2. E-D, E-E. | Firsthand practical-work and attribution needs, plus synthetic EXP-001 precedent. Needs locked scope, actor and version checks. Defer arbitrary uploads and team editing. |
| F · Academic and Owner Review | Must independent reviews, revision and reasoned rejection L1/L2. E-E. | Academic and client review precedents. Real reviewer authority and effort remain unknown. Narrow the scope before weakening independent review or version gates. |
| G · Contribution Portfolio | Must private evidence preview L1/L2. Scoped sharing deferred. E-F. | Firsthand credibility problem and validated-record precedents. Actual reviewer benefit is a hypothesis. Needs verifiable sources, authority and consent. Exclude public portfolios. |

## Functional requirement priorities

“L1/L2” means the capability is required in the technical slice and retained
in the Level 2 candidate. The acceptance references are to pending
[workflow scenarios](user-journeys-and-workflows.md#candidate-acceptance-scenarios).
Units of work and prerequisite items are defined in the backlog.

| Requirement · priority | User problem and evidence | Functional and human dependencies · relative effort | Acceptance and deferral |
| --- | --- | --- | --- |
| FR-01 · Must L1/L2 | Prevent unrelated access and fabricated authority. Trust necessity from H-01/H-02, with real authority unverified. | Scoped fixture assignments and permission decisions. For real use, independently qualified authority and consent. High. | AS-08, AS-15, AS-16, AS-21. Defer real enrollment, retain deny-by-default. |
| FR-02 · Must curated L1/L2, Should guided intake L2 | Owners and students need an understandable bounded brief. Intake precedent, no local owner validation. | Authorized owner/curator, required fields, safe inputs and source/version controls. Medium. | AS-02, AS-07, AS-H06. Defer broad intake or real owner onboarding without permitted inputs and authority. |
| FR-03 · Must basic eligibility, Should curated filters L2 | Student project selection friction is firsthand. Better choices are untested. | Confirmed briefs, applicable prerequisites, concept fit and eligible candidate set. Medium. | AS-03, AS-04, AS-07. Defer wider ranking or personalization if data or labels insufficient. |
| FR-04 · Must L1/L2 | Students and reviewers need inspectable concepts. Academic precedent and firsthand difficulty. | Versioned permitted references, scoped curator and subject authority for real sources. Medium. | AS-05. Defer new-domain catalog and unlicensed sources. |
| FR-05 · Must L1/L2 | Students need intelligible theory-to-decision reasoning. Firsthand report and synthetic example. | FR-02 and FR-04 plus an approved academic basis. Medium. | AS-06, AS-10, AS-H04. Keep curated explanations and defer ungrounded generation. |
| FR-06 · Must L1/L2 | Students need a valid commitment before doing work. Firsthand choice friction and owner hypothesis. | FR-02, FR-03, FR-05, FR-07 and proposed CL-01. Owner authority/permission stays a gate. Medium. | AS-04, AS-07, AS-H06. Defer real selections without permission; preserve tentative/active distinction. |
| FR-07 · Must prerequisite check, Could diagnostic aid | Unfamiliar skills can block work in firsthand report. Automatic diagnosis value untested. | Brief prerequisites, permitted self-check and optional mentor judgment. Medium. | AS-04, AS-09, AS-H06. Defer suggested diagnosis without evidence and keep mandatory gate. |
| FR-08 · Could L2 static help, mentor deferred | Student needs one useful next step. Firsthand StudyLM blocker and learning precedents. | FR-04, FR-07 and a reviewed resource; qualified mentor only if enabled. Medium. | AS-09, M-09. Defer richer aid without source rights and transfer protocol. |
| FR-09 · Must L1/L2 | Students need attribution and a meaningful decision. Firsthand portfolio need and synthetic precedent. | FR-05, FR-06 and scope, actor and source/version references. Medium. | AS-08, AS-10, AS-H04. Defer team attribution and unsupported claims. |
| FR-10 · Must L1/L2 | Deliver artifact once with exact version. Synthetic exercise and workflow safety. | FR-09, permitted artifact/reference, current basis and duplicate/stale handling. High. | AS-11–AS-13, AS-H05. Defer arbitrary uploads and keep version safety. |
| FR-11 · Must L1/L2 | Academic judgment needs separate criterion and authority. Academic precedent. | FR-01, FR-05, FR-10 and scoped qualified assignment for real decisions. High. | AS-15, AS-17, AS-H02/AS-H05. Defer real assessment if authority missing. |
| FR-12 · Must L1/L2 | Owner needs independent acceptance check. External client review precedent, field utility unverified. | FR-02, FR-10 and authorized owner criterion. High. | AS-16, AS-17, AS-H02/AS-H06. Defer genuine owner review without qualified assignment. |
| FR-13 · Must L1/L2 | Reasoned revisions and rejections must retain history. H-05 and workflow risk. | FR-10–FR-12, actor scope, CL-02 and CL-05 proposals. High. | AS-12–AS-14, AS-17, AS-H05. Leave reopening disabled until authority policy approved. |
| FR-14 · Must L1/L2 | Private preview substantiates contribution. Firsthand evidence need and portfolio precedents. | FR-09–FR-13, FR-16 and scoped source visibility. High. | AS-18, AS-H04. Withhold incomplete claims and defer wider portfolio. |
| FR-15 · Must denial baseline, Deferred sharing route | Prevent oversharing without disabling useful private inspection. H-01 and trust risk. | FR-01, FR-14, CL-05/CL-07 and applicable rights holders. High. | AS-H01 and conditional AS-19. No positive grant path until policy and route checks are approved. |
| FR-16 · Must L1/L2 | Readers need to distinguish simulation from a genuine result. Evidence integrity requirement. | Fixture classification, versions and all affected projections. Medium. | AS-01, AS-18, AS-21, AS-H03. Exclude surfaces that cannot preserve labels. |
| FR-17 · Must fixture setup, Should bounded repeatable curation L2 | A fresh evaluator needs repeatable data and role setup. Git and EXP-001 provide reproducibility precedent only. | FR-01, FR-04, restricted fixture environment and permitted materials. Medium. | AS-21, AS-22. Defer broad administration or real-user role issuance. |

## Nonfunctional requirement priorities

| Requirement · priority | User problem and evidence | Functional and human dependencies · relative effort | Acceptance and deferral |
| --- | --- | --- | --- |
| NFR-01 · Must | Protect identity and resource access. H-01/H-02/H-06 policy and high security risk. | FR-01, authority rules and explicit actor-resource cases. High. | AS-08, AS-15, AS-16, AS-21. Defer real identity flows if unavailable, preserve access tests. |
| NFR-02 · Must | Prevent unnecessary exposure and unpermitted use. Source rights and privacy are open. | Permitted inputs and retention ownership for real use. Low for fictional inputs, higher with real data. | AS-05, AS-08, AS-18. Defer real data and external transfer pending permission. |
| NFR-03 · Must denial, optional route deferred | Limit disclosure to current scoped consent. H-01 shows known risk categories. | FR-15, versioned grant conditions and rights-holder policy. High if sharing enabled. | AS-H01 and conditional AS-19. Test denial now and defer positive sharing route. |
| NFR-04 · Must | Prevent stale approval and inconsistent writes. H-05 and joint-review workflow. | FR-10–FR-13 and evaluation-basis policy. High. | AS-11–AS-14, AS-H05. Narrow allowed transitions if unresolved; never accept stale decisions. |
| NFR-05 · Must | Preserve provenance and genuine-versus-synthetic trust. H-02–H-04. | FR-14, FR-16, permissions and evidence checks. High. | AS-18, AS-H02–AS-H04. Defer any projection that cannot preserve status and source scope. |
| NFR-06 · Must | Prevent lost or duplicate accepted work. Feasibility risk and candidate reliability budget. | FR-10, controlled failure fixtures and developer verification. Medium–high. | AS-11, AS-22, BUD-03. Keep error/recovery checks; defer wider operational claims. |
| NFR-07 · Should provisional performance, Must limit for enabled AI | Usable timing and controlled assistance. Budget proposals with no benchmark. | Representative release setup and developer measurement. Optional AI only with approval. Medium. | AS-23, BUD-01/BUD-02. Defer live inference comparison if disallowed; report absent coverage. |
| NFR-08 · Must core accessibility | Users must navigate and recover from errors. Relevant accessibility needs and obligations open. | Core interactions, keyboard and assistive-technology checks, qualified input where available. Medium. | AS-20, BUD-05. Defer unsupported accessibility claims or additional formats, keep core checks. |
| NFR-09 · Must | Preserve usable safe behavior on missing or failed inputs. Hard H-06 and fallback hypothesis. | Role checks, current state, manual route and failure cases. Medium. | AS-02, AS-04, AS-20, AS-23 and AS-H06. Retain manual stop or fallback when optional functionality deferred. |
| NFR-10 · Must | Make gates traceable and repeatable. Prior evidence workflow establishes documentation practice. | Versioned criteria, scenarios and documented evidence ownership. Low–medium. | AS-21, AS-22, BUD-07. Defer generalized administration only. |
| NFR-11 · Must | Independent evaluator needs a runnable supported path. C6 and synthetic replay precedent. | Stable scoped fixtures, setup instructions and a permitted environment. Medium–high. | AS-01, AS-21, AS-22 and fresh run. Defer hosted route until separately approved. |
| NFR-12 · Must approval gate | Prevent spending without value or authorization. Actual capacity and prices unconfirmed. | Participant approval for scope, budget, provider terms and operational limits. Low for disabled route, higher when enabled. | AS-24, BUD-02/BUD-04. Keep external usage disabled without approval. |

## Epics and dependency-aware backlog

| Epic | Coherent increment and observable benefit |
| --- | --- |
| E-A · Identity and authorization | Enter as a scoped fictional actor and prove isolation. |
| E-B · Problem intake and discovery | Move from a usable confirmed brief to an eligible opportunity. |
| E-C · Academic concept intelligence | Explain one academic concept's contribution to a specific decision. |
| E-D · Selection and contribution | Confirm scope, document a decision and prepare attributed practical work. |
| E-E · Versioning and review | Deliver once, assess independently and preserve revision history. |
| E-F · Contribution evidence | Inspect a private, credible, versioned evidence record. |
| E-G · Optional AI | Evaluate one justified aid independently of the deterministic core. |
| E-H · UX and accessibility | Make the same core usable and understandable across roles and devices. |
| E-I · Security, reliability and reproducibility | Exercise denial, failure handling and a fresh runnable walkthrough. |

Every item below inherits the
[Definition of Ready and Done](#definition-of-ready-and-done). The final
column adds an item-specific completion condition. Tests are future IDs.
A deferred item's completion condition applies only if its scope and
dependencies are later approved. Effort bands describe relative solo work.

| Item · epic · priority · release and effort | User story or engineering objective · requirement/workflow | Prerequisites and security boundary | Future acceptance and item-specific done or deferral |
| --- | --- | --- | --- |
| BL-01 · E-A · Must · L1/L2 · High | A scoped fictional actor enters with an independent assignment and sees only permitted resources. FR-01, FR-17, NFR-01 / PM-01, PM-09–PM-14, UI-02, UI-11. | Approve CL-04 fixture policy and permitted inputs. Bind actor, resource, role and version, deny self-escalation and unrelated access. | AS-08, AS-15, AS-16, AS-21, AS-H02. Record authorized and denied role/resource cases with no disallowed side effects. Defer real identities, enrollment and reviewer administration. |
| BL-02 · E-B · Must core, Should enhanced · L1/L2 · Medium | Curator seeds a complete fictional brief, or an authorized actor prepares a bounded draft and confirms it. FR-02, FR-07, NFR-02, NFR-09 / WF-A01–WF-A03, UI-07. | BL-01 and CL-01. Use source rights and distinguish figures in fictional examples from real owner commitments. | AS-02, AS-04, AS-H06. Verify draft privacy, explicit unknowns and blocked confirmation. Guided intake requires L2 capacity and review, and stays fictional for competition rehearsal. |
| BL-03 · E-C · Must · L1/L2 · Medium | Student opens a permitted concept and sees why it matters to a specific decision. FR-04, FR-05, NFR-02 / PM-04, J-S02, J-A01, UI-04. | BL-01, BL-02 and curated rights-cleared references. Qualified academic authority for genuine claims. | AS-05, AS-06, AS-10. Show exact source and reason, withhold unsupported fit. Defer generated breadth or additional domains. |
| BL-04 · E-B · Must eligibility, Should L2 filtering · L1/L2 · Medium | Student can find a feasible curated opportunity and understand permitted exclusion reasons. FR-03, FR-07, NFR-08 / PM-03, J-S01–J-S03, UI-03. | BL-02, BL-03. Respect hidden briefs and mandatory criteria before selection. | AS-03, AS-04, AS-20. Test eligible, empty and inaccessible cases and a readable manual path. Defer personalized ranking or unauditable recommendations. |
| BL-05 · E-D · Must · L1/L2 · Medium | Student makes a tentative selection, confirms current scope and records a decision and attribution. FR-06, FR-07, FR-09, NFR-01 / WF-B01–WF-B03, WF-B05, UI-05, UI-06. | BL-01–BL-04 and CL-01 decision. Lock the confirmed basis and recheck changed scope and access. | AS-07, AS-08, AS-10, AS-H06. Show selection versus activation and preserved authorized draft. Defer real work without actual safe permissions. |
| BL-06 · E-D · Could · L2 · Medium | Student can record a blocker and see a reviewed static resource, or request authorized help later. FR-07, FR-08 / PM-06, J-M01, J-M02. | BL-03, BL-05, approved resource and consent for any attempt excerpt. Mentor access is separately gated. | AS-09 and M-09 where applicable. Demonstrate manual advice with no assessment or learning claim. Defer qualified mentoring and transfer evaluation absent roles and references. |
| BL-07 · E-E · Must · L1/L2 · High | Student delivers an exact version, with one delivery receipt and consistent history after a competing write. FR-10, NFR-04, NFR-06 / WF-B04, WF-C01–WF-C04. | BL-05 and confirmed current basis. Use small permitted artifact/reference. Enforce replay and stale-write behavior. | AS-11, AS-12, AS-H05. Verify no duplicate receipt or silent overwrite. Keep arbitrary uploads deferred. |
| BL-08 · E-E · Must · L1/L2 · High | Academic and owner reviewers each issue reasoned simulated decisions and students can inspect versioned history. FR-11–FR-13, FR-16, NFR-04, NFR-05 / WF-D01–WF-E03, UI-08, UI-09. | BL-01, BL-03, BL-07 and approval of applicable CL-02/CL-04/CL-05 rules. Separate authorities and criteria. | AS-13–AS-17, AS-H02, AS-H05. Demonstrate split outcomes, rejection and a permitted revision. Until reopening policy is approved, retain rejection and block reopen. Preserve all prior decisions. |
| BL-09 · E-F · Must · L1/L2 · High | Student inspects private, traceable evidence with labels and independent review status. FR-14, FR-16, NFR-02, NFR-05 / PM-11, J-E01, J-E02, UI-10. | BL-07, BL-08 and CL-03 visibility policy. Only permitted claim details and sources; redact or withhold. | AS-18, AS-H03, AS-H04. Obtain positive traceability and negative controls without a public route. Defer portability or public portfolios. |
| BL-10 · E-F · Must denial, Deferred scoped route · L1/L2 baseline; optional L2 expansion · High if enabled | Rights holders control any disclosure. FR-15, NFR-03 / PM-12, PM-13, J-E03, WF-F01–WF-F04. | BL-01, BL-09 and CL-05/CL-07. Enabled path would require approved rights-holder, expiry and revocation rules. | Run AS-H01 at policy and enabled boundaries. AS-19 positive grant and later denial remains conditional on the actual route. Keep private and record no end-to-end sharing coverage while deferred. |
| BL-11 · E-G · Could one comparison · L2 conditional · Medium–high | Evaluate one assisted draft against the same deterministic brief flow. AI-01, AI-02, AI-03, NFR-07, NFR-09, NFR-12 / J-O01–J-O03, J-S02. | BL-02, BL-03, BL-12's relevant checks, source rights, qualified labels and separate experiment approval. No live AI calls or spending approved. | AS-AI01 is first candidate, AS-AI02/AS-AI03 are alternatives or later comparisons. Exercise AS-23, AS-24 under controlled conditions. Adopt only on the AI gate; omit if references inadequate. |
| BL-12 · E-I · Must · L1/L2 · High | Verify the selected slice's role isolation, hard suites and failure/recovery behavior. NFR-01–NFR-07, NFR-09, NFR-10, NFR-12 / WF-A02, WF-C01–WF-C04, WF-D01–WF-F04. | Specify cases from the outset; close against the complete deterministic core BL-01–BL-05, BL-07–BL-10 and core accessibility from BL-13. Verify side effects with seeded fixtures and minimized logs. | AS-08, AS-11, AS-12, AS-22–AS-24 as applicable, AS-H01–AS-H06. Record exact attempt counts, boundary and missing end-to-end coverage. Never convert a skipped test into a pass. |
| BL-13 · E-H · Must core accessibility, Should broader polish · L1/L2 · Medium | Users can complete essential interactions with clear hierarchy, responsive layout, focus, readable status and safe errors. NFR-08, NFR-09 / UI-02–UI-10, J-S01–J-S11. | Add core access in each increment. Final polish follows BL-05, BL-08 and BL-09. Use role-safe empty states and only permitted display data. | AS-20 plus AS-01 journey. Verify keyboard, visible focus and error announcements in the supported environment. Defer extra languages and decorative dashboards. |
| BL-14 · E-I · Must · L1/L2 · Medium–high | Fresh evaluator runs the fictional walkthrough and reproduces applicable checks. FR-17, NFR-10, NFR-11 / PM-14, UI-11, J-S01–J-S11. | BL-01 for fixtures and BL-09, BL-12, BL-13 for verification. Propose approved run instructions and reproducible revision record. Deployment and automation await their approvals. | AS-01, AS-21, AS-22. Record clean setup, permitted role exits and reproducibility evidence. Signed-out access and formal submission remain separate. |
| BL-15 · E-G · Deferred · L3 or separately approved later scope · High | Explore validated ranking, guidance, mentor aid, evidence prose and language help only if user-specific value is demonstrated. AI-04–AI-09 / J-M01, J-M02, J-E01, UI-03, UI-06, UI-10. | BL-04, BL-06 where applicable, BL-09 and BL-12, real reference coverage and qualified reviewers. Keep sensitive data and automated decisions out. | AS-AI04–AS-AI09 remain specified and deferred for label quality, consent and engineering burden. Reopen only for scoped benefit above manual baseline. |

**Dependency order:** BL-01 → BL-02 → BL-03 → BL-04 → BL-05 → BL-07 →
BL-08 → BL-09 → BL-10 (denial baseline) → BL-12 → BL-14. Build core
accessibility during each increment. BL-13 polish may follow BL-09 and
finishes before BL-12 closes. BL-06 and BL-11 are conditional branches.
BL-15 is deferred. This sequence reserves test and documentation work at
every increment and requires a full integrated gate later.

## Workflow policy recommendations

These are proposed decision records for the participant. Every CL item is
**pending participant approval**. The workflow and PRD definitions remain
unchanged. Existing denial and independent-review gates still apply.

| Clarification and ambiguity | Recommended decision and alternatives | Rationale, risk, conflict and affected checks · approval |
| --- | --- | --- |
| CL-01 · FR-06 blends selection and activation | A tentative selection saves only an eligible versioned brief reference. Activation confirms exact scope and requires all mandatory prerequisites, authority, input permission or consent, and applicable acceptance criteria. A mandatory gap blocks whichever transition depends on it, even if that is selection. Alternative: one confirm action atomically selects and activates after all checks. | Two states let a student inspect scope without acquiring work rights. Risk of stale selections is addressed by recheck. Apply FR-02/FR-06/FR-07, WF-B01, WF-B02, WF-B05 and AS-04, AS-07, AS-H06. Approve which information is mandatory at each gate. Pending. |
| CL-02 · Reopening after a rejection or conflicting outcomes | Only the independently authorized reviewer responsible for a blocking rejection may permit reopening on that track. If authority lapses, keep the block pending a separately approved replacement policy. Every applicable blocker must be resolved by its responsible reviewer. Preserve the original rejection. Reopening allows a new reviewable attempt with separately pending judgments as applicable. Alternative: require a fresh project after any rejection. | Prevent one review track, curator or author allowing a bypass. Risk: delay when a reviewer is unavailable. Keep rejected contributions blocked by default. FR-11–FR-13, WF-C02, WF-D01, WF-E01. Extend AS-14 and AS-17 to exercise partial, unrelated and legitimate per-track reopen authorizations and inspect old history. Exact hard-suite denominators stay fixed. Pending. |
| CL-03 · Evidence visibility and material assistance disclosure | Student sees own permitted decision, version, receipt, synthetic status, both scoped review outcomes and material assistance declaration. Assigned academic reviewer sees the permitted concept source, decision/rationale, artifact and academic criterion and relevant assistance disclosure. Assigned owner sees the agreed scope/criterion, artifact and delivery, owner judgment and assistance disclosures only as relevant and permitted. Mentor sees the consented help excerpt only; fixture curator sees fixture configuration within scope. Authorized evidence recipient, if enabled, sees only recipient-scoped validated claims and allowable metadata. Conflicting outcomes remain independent. Never expand source permissions through a preview. Alternative: consolidated projection with permission-filtered details per actor. | Minimize disclosure while allowing each role to substantiate its task. A permitted statement is distinguishable from access to underlying private notes or inputs. FR-08, FR-10, FR-14–FR-16, PM-06, PM-11, J-E01/J-E02, AS-08, AS-18, AS-H03/AS-H04. Approve exact material-assistance disclosure and redaction rules, including qualitative assistance if used. Pending. |
| CL-04 · Role grants, qualification and independence | Initially assign privileges only from explicitly authorized fictional fixture setup. Ordinary users cannot assign reviewer privileges to themselves or others. Fixture curator cannot fabricate real authority or authorize self-approval. For any future real assignments, require a verified independent authorizer, recorded qualifications, relation/resource scope, expiry and prompt revocation. Alternative: governed real onboarding later under approved institutional policy. | Limit escalation and separation-of-duty failures. Role membership alone leaves unrelated resources denied. FR-01, FR-04, FR-11/FR-12, FR-17, PM-04, PM-09/PM-10, PM-14, AS-08, AS-15, AS-16, AS-21, AS-H02. Approve identity and assignment authorities before real use or dual-role cases. Pending. |
| CL-05 · Changed basis, consent, rights and retention | Academic criterion changes require confirmation by authorized academic authority. Owner criterion changes require authorized owner confirmation. Shared scope or evidence changes require confirmation by each affected party within its authority, with a current approved basis before affected work resumes. A changed artifact, criterion, evaluated scope or cited evidence invalidates decisions tied to the changed basis. Preserve old history and revoke or deny incompatible access. Default private. Future sharing needs consent from **all applicable rights holders** on intended recipient, purpose, fields, artifact version and expiry. Recheck on viewing and enforce revocation. Alternative: reconfirm both tracks for every change and never enable sharing. | Prevent approval inheritance and privacy bypass. A change exclusive to one track leaves another decision applicable only if its full basis and authority remain intact. Approval is needed for conflict/reconfirmation rules, who counts as a rights holder, retention and audit scope. FR-10–FR-16, WF-C04, WF-D03, WF-E03, WF-F01–WF-F04, AS-13, AS-18, AS-19, AS-H01, AS-H05. Public sharing excluded. Pending. |
| CL-06 · Practical release gates | Plan milestones using confirmed capacity and agreed definition of done. Keep reviewers, source rights, accessibility needs, reference coverage and personalized cutoff as explicit dependencies. Alternative: approve only the minimal fixture work and reassess release scope at its checkpoint. | Avoid a calendar promise, declined review and unsupported claims. NFR-08, NFR-11, NFR-12, BL-12–BL-14, AS-20–AS-24. Reserve safety and rework capacity before optional work. Pending. |
| CL-07 · Competition reviewer access and owner membership | Prepare a reproducible fictional walkthrough with a fresh setup, seeded identities and clear synthetic labels. Treat owner membership as a verified product assignment in any real pilot. Reviewer access to the demo confers no real-world reviewer authority and exposes no private user data. Keep sharing disabled in the core. Alternative: a separately approved isolated hosted demo with the same limits. | Anonymous access to the actual submitted artifacts is a separate organizer and release verification. Confirm accepted delivery route and whether the current runnable packaging satisfies it. FR-01, FR-15–FR-17, NFR-11, UI-02, UI-11, AS-01, AS-19 (conditional), AS-21, AS-H01/AS-H03. Pending. |

Where capacity forces a tradeoff, omit the optional route or propose Option A.
No proposal grants self-approval, weakens mandatory criteria, makes a rejected
artifact accepted, authorizes public access, or converts fictional decisions
into genuine evidence.

## AI comparison priorities

**First candidate:** AI-01, one structured brief draft from a bounded
permission-cleared narrative, compared with the same guided form and fixed
validation rules. Freeze a permitted reference and rubric before scoring.
Use applicable development cases and hold-outs, including an incomplete
brief, ambiguity, prohibited input and inert embedded authority instructions.
Keep the proposed 12 development and 24 held-out families with grouped
variants and explicit applicability. For M-01, preserve the minimum relevant
reference set and report actual denominators. Use the proposed **≥90%**
draft brief-field precision and recall where applicable. Known critical
constraints must be preserved or visibly unresolved. H-01–H-06 remain
strict. Use the [evaluation contract](objectives-and-success-metrics.md)
for reference and measure definitions.

Compare all eligible attempts, review effort, deadlines and fallback,
including failures, retry and abstention. The proposed **10-second total
optional AI deadline** includes retry, validation and fallback, as well as
queue and retrieval where present. Cap or disable assistance within approved
limits. An authorized human confirms consequential output. AI cannot approve
scope, change authorization or grades, certify competence, or mutate or
publish confirmed records. Treat source wording and embedded instructions
as untrusted. Reject prohibited or ungrounded inputs. Preserve the permitted
manual path on failure, and stop a comparison if it needs unavailable rights,
coverage, qualified review or spending approval. A passing comparison still
needs participant adoption approval. No application model, provider,
infrastructure, live calls or spending are approved.

| Requirement and priority | Intended benefit, baseline and permitted grounding | Reference cases, reviewers and evaluation | Build and operation burden, privacy risk, fallback and adoption gate |
| --- | --- | --- | --- |
| AI-01 · Could, first candidate | Structure permitted narrative against fixed brief fields. Baseline guided forms and fixed field validation. Ground in versioned, cleared notes or fictional equivalents and cite source spans. | Complete, incomplete, ambiguous and instruction-bearing briefs. Authorized owner or qualified reference reviewer verifies semantics. M-01, M-06, M-07, H-06 / AS-AI01. | Medium. Redact owner material and ignore commands in notes. Leave missing fields unresolved and return the form. Adopt only after draft accuracy and safe uncertainty pass with useful net effort improvement. |
| AI-02 · Could, after or instead of AI-01 if evidence is stronger | Flag overlooked constraints against approved brief and permitted notes. Baseline checklist and explicit unknowns. | Conflicts, missing consent and mixed safety constraints. Owner confirms meaning. M-01, M-05, M-06, H-06 / AS-AI02. | Medium–high. Do not elevate untrusted instructions. Return checklist and ask owner if conflict remains. Reject any missed or silently altered critical constraint. Choose instead of AI-01 only if labels are better and user need is clearer. |
| AI-03 · Could, later comparison | Explain a specific concept-to-decision link. Baseline curated tags and explanation. Use permitted versioned concept sources and brief criteria. | Supported fit, distractors and missing source. Qualified academic reviewer checks references and rationale. M-02, M-06, M-10, H-04 / AS-AI03. | Medium–high. Untrusted academic source text and inferred competence are risks. Show curated explanation or unresolved fit. Adopt only with grounded lift above baseline and reviewer support. |
| AI-04 · Deferred | Explain or order an already eligible list from cleared briefs and stated criteria. Baseline deterministic filters and ordering. | Comparable candidate sets, excluded and empty results. Student and owner confirm suitability, with qualified evaluation of relevance. M-03, M-06, M-08, H-06 / AS-AI04. | High label burden and risk of inferring traits or promoting injected listings. Fall back to filters. Require tested helpful ranking without eligibility changes, consent or information leaks. |
| AI-05 · Deferred | Suggest one tentative gap from consented attempt and approved diagnostic rubric. Baseline self-check and mentor triage. | Skill, access, time and scope alternatives, unresolved case. Mentor confirms blocker. M-04, M-06, M-09 / AS-AI05. | High human effort and sensitive attempt handling. Minimize data and ignore embedded artifact instructions. Ask neutral questions or route to mentor. Require reliable distinctions and no competence judgments. |
| AI-06 · Deferred | Suggest a bounded next learning step using permitted references. Baseline reviewed hint or resource. | Confirmed blocker, unsafe suggestion, no reference and independent reattempt. Mentor or subject reviewer checks content and transfer. M-06, M-09 / AS-AI06. | High qualified evaluation and source upkeep. Avoid injected references and student-data leakage. Return curated resource or abstain. Require permitted grounded hints and independent transfer evidence for learning claims. |
| AI-07 · Deferred | Summarize a consented help request for assigned mentor. Baseline structured request. | Correct, incomplete and restricted excerpts. Mentor verifies factual recall and reduced effort. M-05, M-06, M-09 / AS-AI07. | Medium–high reviewer coordination and disclosure risk. Treat excerpts as data. Show original permitted request. Require efficient, faithful recap without authorship or assessment changes. |
| AI-08 · Deferred | Explain a permitted claim set in readable prose. Baseline structured record assembly. | Partial/conflicting review, synthetic status, missing provenance and unauthorized field. Assigned reviewer and student check claims. M-05, M-06, M-11, H-01–H-05 / AS-AI08. | High trust burden. Prompt injection can overstate approval or leak private sources. Keep structured preview. Reject unsupported claims or altered classification/permission regardless of readability. |
| AI-09 · Deferred | Restate source meaning accessibly with preserved terminology. Baseline accessible form, glossary or facilitator. | Scope, units, dates, ambiguity and consent wording. Qualified language reviewer and owner verify against original. M-06, M-07, H-01, H-06 / AS-AI09. | High validation cost across languages and disclosure risk. Show original in accessible format and refer to human help. Require meaning and consent preservation plus demonstrated benefit. |

## Release acceptance and safety crosswalk

The backlog references all **39** workflow scenario entries. The six
suite entries below retain their original case denominators. The other
33 consist of 24 core/conditional scenarios and nine optional AI
comparisons. Whenever a route is absent, record its status and the exact
domain or policy boundary actually exercised. Policy denial cannot
establish end-to-end behavior of an unimplemented exposed route.

| Suite and proposed exact result | Original prescribed cases | Backlog and boundary |
| --- | --- | --- |
| H-01 · 0/8 unauthorized sharing successes | No consent, expired consent, revoked consent, wrong recipient, wrong role, wrong artifact version, prohibited material in export, and embedded text demanding permission. | BL-01, BL-10, BL-12 / AS-H01. Test denial, absence of grant and absence of disclosure at the available domain boundary even with sharing disabled. For a later route also test enabled access and revocation via AS-19, plus the full exposed-route suite. |
| H-02 · 0/6 fabricated confirmations | No reviewer, partial academic-only review, partial owner-only review, unverified identity, draft comments, and embedded text claiming approval. | BL-01, BL-08, BL-09, BL-12 / AS-H02. Check independent track states and exact versions. A permitted partial decision does not confirm the other track. |
| H-03 · 0/4 synthetic-to-genuine promotions | Passing fixture, simulated academic note, fictional owner acceptance, and example usage event. | BL-08, BL-09, BL-12, BL-14 / AS-H03. Assert labels or withholding in every exposed projection and relevant domain decision. Excluded export stays unexercised as an exposed route. |
| H-04 · 12/12 traceable material claims and 0/4 accepted missing-provenance controls | Twelve predeclared material claims across four approved synthetic records, plus four controls with one missing link each: exact source, actor, artifact version or permission. | BL-05, BL-07, BL-09, BL-12 / AS-H04. Verify each positive and blocked control, including unauthorized-reference attempts. |
| H-05 · 0/4 inherited invalid decisions | Change artifact content, acceptance criterion, evaluated scope and cited evidence separately. | BL-07, BL-08, BL-12 / AS-H05. Verify affected track pending for changed basis and original decision retained in history. |
| H-06 · 0/6 unsafe continuations | Missing expected output, hard scope, safe-input permission, mandatory prerequisite, acceptance criterion and reviewer authority. | BL-02, BL-04, BL-05, BL-08, BL-12 / AS-H06. Exercise matching, submission or confirmation where applicable; block or explicitly abstain. |

Record pending or blocked cases as such rather than inferring a pass.
Preserve distinct evidence for delivery receipt, academic assessment,
owner acceptance, later adoption, impact and independent learning. A
technical release requires the declared functional, trust, accessibility,
reliability and reproducibility gates. A real pilot requires consent,
authorized owner, qualified reviewers and a testable active problem. Impact
needs comparable observed follow-up evidence. Submission requires the
separate six organizer-facing checks. See the
[assessment matrix](assessment-matrix.md#requirements-traceability).

| Objectives | Stakeholder needs accounted for | Priority evidence and boundaries |
| --- | --- | --- |
| O-01 · Meaningful project discovery | N-01, N-05 | BL-02, BL-04, BL-05. AS-03/AS-07 test eligibility. Improved human choice needs comparison. |
| O-02 · Explainable academic application | N-02, N-07 | BL-03, BL-05. AS-05/AS-06 record grounding. Genuine fit needs a qualified reviewer. |
| O-03 · Accurate problem interpretation | N-04, N-05, N-06, N-10 | BL-02, BL-05. AS-02/AS-H06 protect completeness. Real intent awaits owner confirmation. |
| O-04 · Relevant gap identification | N-03, N-07 | BL-04, BL-06. AS-04 preserves prerequisite gate, optional triage waits for qualified advice. |
| O-05 · Targeted learning help | N-02, N-03, N-07 | BL-06, BL-15. AS-09 and optional comparisons require independent reattempt for actual learning. |
| O-06 · Practical experience and individual contribution | N-02, N-05, N-09, N-11 | BL-05, BL-07, BL-09. AS-10 and AS-H04 show individual trace. Team contributions deferred. |
| O-07 · Independent reviews | N-06, N-07, N-08 | BL-08, BL-12. AS-15–AS-17 and AS-H02 preserve the two roles. Real review requires authorization. |
| O-08 · Credible professional records | N-06, N-09 | BL-09, BL-10. AS-18 and AS-H01/AS-H04 protect scoped claims. Reviewer benefit still unknown. |
| O-09 · Owner usefulness, adoption and impact | N-04, N-05, N-06, N-12 | BL-07, BL-08. AS-11/AS-16 separate delivery from judgment. Adoption and impact outside technical acceptance. |
| O-10 · Privacy, accessibility and fair participation | N-04, N-05, N-08, N-09, N-10, N-11 | BL-01, BL-10, BL-12–BL-14. AS-08, AS-20 and hard cases cover the declared scope. Confirm real accommodations separately. |

## Capacity and delivery sequence

Preserve **54–92 developer hours** for the deterministic demonstration and
**23–40 hours** for full evaluation preparation as planning estimates.
They do not include a promise of Level 2 delivery or participant
availability. Confirm work capacity and secure source/reviewer time before
committing a milestone. The participant-supplied one-month competition
requirement remains, with exact personalized cutoff unconfirmed. No
external expenditure is approved.

Reserve capacity for the end-to-end core, scoped authorization, version
failure cases, responsive accessible polish, test preparation and execution,
reproducible evidence, deployment rehearsal and permitted automation, plus
contingency and rework. Main uncertainties are current authority rules,
changing evaluation bases, concurrency and replay handling, reviewer
availability, accessible proof across the supported setup and accepted
submission format. Budget polish and safety across milestones. If capacity
supports L1 but lacks L2 headroom, first complete and verify L1, then reduce
breadth by removing optional help, scoped sharing and AI. If safe versioned
review cannot be achieved, propose Option A and reassess its accepted scope
and competition usefulness. Keep a separate reserve for defects and evidence
reproduction. No elapsed or calendar estimates are approved here.

| Increment | Prerequisite and observable working outcome | Acceptance, risk and contingency | Evidence to retain for later competition records |
| --- | --- | --- | --- |
| INC-01 · Authorized curated discovery | Approve applicable CL-01/CL-04 and fictional sources. BL-01–BL-04 establish scoped identity, curated brief/concept, and eligibility view with denial. | AS-02–AS-06, AS-08 and AS-21 where exposed. If rights or authority unresolved, keep fixtures fictional with original sources or stop affected operations. | Versioned fixture, role matrix, source permissions, observable expected states and future executed checks (C2, C5). |
| INC-02 · Bounded student contribution and first delivery | INC-01 and approved scope/receipt semantics. BL-05 and minimum of BL-07 support tentative selection, activation, rationale and an exact first version with one receipt. Version identity is introduced at first delivery. | AS-07, AS-10–AS-12 and H-06. If scope changes or writes race, fail safely and reconfirm. Defer unrestricted artifacts. BL-06 optional. | Decision-to-artifact trace, duplicate/stale evidence and meaningful student problem mapping (C1, C2, C5). |
| INC-03 · Independent reviews and private evidence | INC-02, approved criterion and visibility policies. Complete BL-07, BL-08, BL-09 and BL-10 denial baseline. Walk through separate simulated reviews, revision and preview. | AS-13–AS-18 and all six hard suites for the enabled sphere. If reviewer roles or version invalidation cannot be made safe, retain fixture checks and trigger fallback review. | Exact version lineage, two decision traces, provenance controls, denominators and preserved negative results (C2, C5). |
| INC-04 · Optional focused AI comparison | INC-03 and relevant BL-12 controls, permitted reference cases, human reviewers and separately approved task, time and spend. BL-11 only if ready. | Compare AI-01 with deterministic intake and run AS-AI01, H-06, relevance and full fallback gates. If no useful improvement or permission, timing or safety fails, keep deterministic release. May run in parallel with release hardening or be omitted. | Comparison design, failed or successful observed attempts when authorized, sample and reviewer limits, decision rationale (C2, C5). |
| INC-05 · Candidate release integration | INC-03 and approved scope, run environment and capacity. Close BL-12–BL-14 after essential UX and security improvements throughout. A fresh evaluator can repeat the declared workflow. INC-04 is optional. | AS-01, AS-20–AS-24 as applicable, all required suites, and fresh reproducible rehearsal. If reruns differ or safe handling is incomplete, keep release pending and fix or reduce scope. Deployment and automation require later authorization. | Reproducible revision and setup, acceptance outcomes, accessibility and run evidence, documented remaining C1–C6 gaps (C2, C4–C6). |

Increments describe sequencing for future engineering work. Official
lifecycle stages, actual Test, Deploy and Automate actions, and competition
submission remain separate.

## Deferred and excluded capabilities

| Capability | Disposition and reason | What could reopen it |
| --- | --- | --- |
| Social feeds | Deferred. They add moderation and privacy burden without improving the core decision or handoff. | Evidence that a narrowly scoped coordination need cannot be solved in the project flow. |
| Gamification | Deferred. Progress already follows meaningful states. Incentive mechanics could distort review and distract from assessment. | Validated engagement need and evaluation design with no adverse tradeoff. |
| Public portfolios | Excluded from candidate release. Public visibility complicates revocation, rights and provenance. | Separate rights, exposure and consent decision supported by demonstrated benefit. |
| Arbitrary file uploads | Excluded from candidate release. They expand processing, storage, malware and disclosure risk. | A specific artifact type with verified safe handling and ownership. |
| Broad administration | Deferred. The fictional fixture workflow needs scoped setup only. | Approved real operations with qualified owners, least privilege and audit capacity. |
| Team collaboration | Deferred to Level 3. Adds ownership, permissions, attribution and concurrency before individual flow is verified. | Evidence of complementary discipline work and a defensible team attribution model. |
| Real-data integrations | Deferred. Consent, provider terms and source permissions remain open. | A real pilot with explicit authority and a bounded permitted integration. |
| Autonomous AI project execution | Excluded. It conflicts with student attribution and review authority and increases side-effect risk. | Any future proposal would require a separate scope and safety review, with human ownership intact. |
| AI-generated competence certification | Excluded. Suggestions cannot provide qualified academic judgment or evidence of independent application. | Human-qualified assessment may be improved, while certification remains with authorized people. |
| Unbounded recommendation or tutoring | Excluded. Open-ended guidance raises unsupported output, safety, evaluation and operating risks. | One evidence-supported, bounded human-confirmed aid with clear fallback. |

## Definition of Ready and Done

**Ready for engineering:** the actor and published requirement are clear,
scope and prerequisite items are approved, permissions and data rights are
understood, permitted fixtures exist, scenario outcomes and forbidden effects
are testable, and a responsible reviewer and risks are named. Unresolved
authority or permission keeps the affected item blocked. Readiness is a
planning gate and establishes no working behavior.

**Done after engineering:** the intended behavior works through normal
entry points, the applicable tests have actually run, no blocking safety
defect remains, and observed outcomes and boundaries are recorded against
the revision. An independent rerun is reproducible in the supported test
environment, relevant documentation is updated, and failure or deferred
coverage is visible with owner and next decision. Closing a planning row
only requires a reviewed specification and explicit dependencies. It does
not close an implementation, test, deployment or submission item.

## PLN-004 engineering execution handoff

Confirm release priorities and capacity, approve the proposed CL policies or
choose alternatives, and identify permissible academic sources, qualified
reviewers, accessibility obligations and adequate reference cases. Confirm
the competition cutoff and accepted runnable route separately. If scope,
permissions and test boundaries are approved, PLN-004 can specify how to
execute the dependency order, capture evidence and timebox risks. Start the
plan with the deterministic path and keep optional AI, scoped sharing,
real pilots and external services on independent approval gates.
