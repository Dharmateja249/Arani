# Arani UI, UX and interaction design

**DES-004A · Proposal for participant review.** Make the current task and its
evaluation basis easy to understand. A student should see why an academic
concept matters to a specific community problem, what they can do next,
and what evidence a contribution actually establishes.

Deterministic Product Option C Level 1 is the immediate boundary. Level 2
authoring and release expansion remain conditional. Product Option A is the
safety or feasibility fallback. Retain React and TypeScript, FastAPI and
Python, PostgreSQL, the modular monolith and recommended single release
origin. The published 21 proposed tables, five modules and 31 candidate API
routes are unchanged. This document proposes views and interactions over those
contracts. [Product requirements](product-requirements.md) ·
[Database and security design](domain-database-and-security-design.md) ·
[API contract](api-and-ai-architecture.md)

![Arani static interface board showing student discovery, a contribution draft, owner review, private evidence and a narrow brief detail](design/arani-interface-board.svg)

The [standalone SVG](design/arani-interface-board.svg) is an original static
mockup with fictional content. It contains no working controls. The four
wide panels and narrow brief detail show different moments of the same
fixture. The owner panel shows an unrecorded decision on Artifact v2.
The evidence panel shows that owner revision request after recording it,
with the academic approval still separate and attributable to v2. The
contribution panel shows the subsequent unsaved revision draft, while v2
and its receipt remain intact. The narrow panel shows the earlier discovery
stage. No real person, attendance, outcome, organization or utilization
statistics are represented.

## Visual identity and tokens

Keep **Arani** as the product name and try **Ignite what you know.** on the
intro and design board. The tagline connects learning to action without
making an outcome claim. Put useful verbs and exact versions inside the
workspace. Use a restrained editorial heading style, forest navigation,
warm accents and an original line motif for discovery. Let the brief,
academic rationale and next action provide the hierarchy. Omit scorecards,
marketing metrics, leaderboards and filler loading decoration. The wordmark, tagline,
palette and motif remain open for approval.

| Role | Token and candidate uses |
| --- | --- |
| Primary | Forest `#112D28` for navigation, headings and primary actions with White text. |
| Secondary accent | Ember `#C78339` for ornamental paths and accents. Use Forest text on solid Ember only where a filled accent is needed. |
| Surfaces | Canvas `#F7F8F4`, White `#FFFFFF` for working cards and forms, Sage `#E7EFE8` for supporting context, Inset `#28463E` for a dark-shell role control. |
| Text | Ink `#202A32` on light surfaces. Muted `#4E625B` for secondary instructions, version metadata and supporting copy. White on dark surfaces. |
| Edges and focus | Divider `#DCE4DA` for decorative separation. Control edge `#6C8378` when an interactive boundary must be visible. Focus Blue `#23476A` on light surfaces and White on Forest or Inset. Use a two-pixel ring with a two-pixel clear offset and no overlying sticky elements. |
| Semantic feedback | Positive `#1F593B` on `#E7F4EB`. Attention or revision `#70420F` on `#FAEDD8`. Informational or pending `#23476A` on `#EBF2F8`. Blocked/error `#8B2E30` on `#FAECEA`. Pair color with text and an icon if it aids scanning. Draft, delivered, pending, approved, accepted, revision requested, rejected and unavailable retain distinct labels. |

Calculated normal-text candidates against 4.5:1 and visible non-text
boundaries against 3:1. Calculations use relative sRGB luminance for solid
colors. They do not assess rendered text, zoom, image blending, or compliance.

| Foreground / background | Ratio | Design decision |
| --- | ---: | --- |
| Ink / Canvas | 13.69 | Primary reading text. |
| Muted / Canvas | 6.11 | Supporting text. |
| White / Forest | 14.69 | Dark shell and primary control text. |
| White / Inset | 10.32 | Role control label. |
| Forest / Ember | 4.71 | Permitted normal text on solid accent. |
| Ember / Canvas | 2.92 | Ornament only. No small text or meaningful foreground icon. |
| White / Ember | 3.12 | Use Forest text on Ember for normal text. |
| Focus Blue / Canvas | 9.03 | Light-surface focus ring. |
| Focus Blue / White | 9.63 | Form links and focus ring. |
| Control edge / White | 4.07 | Form and control borders. |
| Control edge / Canvas | 3.82 | Form and control borders on Canvas. |
| Divider / White | 1.30 | Decorative divider only. |
| Positive / Positive surface | 7.27 | Positive status with explicit label. |
| Attention / Attention surface | 7.34 | Revision and draft warnings with label. |
| Informational / Informational surface | 8.52 | Pending and informational labels. |
| Blocked / Blocked surface | 7.21 | Error and rejection labels. |

| Primitive | Proposed system |
| --- | --- |
| Type | System sans stack `system-ui, sans-serif` for task UI and body. Local Georgia with generic serif fallback for page subjects and intro. No font downloads. Desktop title 36/44, narrow title 28/36, section 24/32, subheading 18/26, body/form 16/24, secondary text 14/20, metadata 12/18. Body text scales with browser settings. Use semibold for current actions and explicit labels, with normal casing in field copy. |
| Spacing and grid | Four-pixel base. Use 4/8/12/16/24/32/48/64 px. Wide 12-column grid, 24 px gutter, 32 px outer padding, content capped at 1280 px. Main work gets eight columns and current basis up to four. The grid follows DOM order. Tablet uses eight columns with 20 px gaps. Collapse the basis region below its near-term heading as space narrows. Mobile uses four columns and 16 px outer padding or a single reading stack at 320 px. |
| Radius and elevation | 8 px controls, 12 px cards, 16 px overlay. Resting surfaces rely on strokes and contrast. Minimal elevation only for focus-independent transient overlays. Omit persistent deep shadows or blurred glass. |
| Icons | Small original line forms or separately approved licensed icons. Critical errors, review decisions and workflow state always carry a text label. Decorative glyphs do not receive focus or duplicate accessible labels. |
| Motion | No autoplay or animated progress. A short optional 120–160 ms opacity or state transition can aid continuity. Honor reduced-motion preferences by removing optional transitions and scroll animation while preserving identical state feedback. |

[Board context](design/arani-interface-board.svg) shows approximate composite
states. View sizes and spacing in the presentation board are not measured
runtime targets.

## DD-10 information architecture

| Alternative | Fit |
| --- | --- |
| A · Task-centered role workspaces | Good for reviewers who need a list of assigned work and exact version. A generic tab grid makes the student assemble prerequisites and context from separate pages. |
| B · Guided sequential contribution journey | Helps students understand discovery, confirmation and delivery in order. A single wizard obscures parallel reviews, authorized history and after-delivery recovery. |
| C · Role workspace with guided core flow | Recommended. Student discovery and contribution share clear next steps. Academic and owner workspaces expose only assigned reviews. Common labels and history patterns reduce component count. One role shell supports the full demo without a general administration dashboard. |

Public introduction is optional UI-01. It shows scope and how to proceed to
authorized fictional entry, with no private list or real sign-up. Start Level 1
at the authorized entry if intro is omitted. Private navigation appears only
after fresh server context. Students see **Discover**, **My contribution** and
**Private evidence** only when the corresponding state and rights allow them.
Academic and owner actors see **Assigned reviews** and permitted history or
evidence for the selected assignment. No global dashboard link or role menus
for unassigned identities. All views use meaningful document titles, labeled
breadcrumbs for detail where applicable, and one heading for the current
task. Every frontend flow uses the published API inventory.

```mermaid
flowchart TD
    Intro["Optional public introduction"] --> Entry["Authorized fictional entry"]
    Entry --> Context["Fresh server-resolved actor context"]
    Context --> Discover["Student · discover and inspect"]
    Context --> Academic["Assigned academic reviews"]
    Context --> Owner["Assigned owner reviews"]
    Discover --> Scope["Tentative selection → confirm and activate"]
    Scope --> Draft["Draft and attributable rationale"]
    Draft --> Receipt["Exact delivery receipt"]
    Receipt --> History["Permitted independent review history"]
    Academic --> History
    Owner --> History
    History --> Evidence["Role-scoped private evidence"]
    History --> Draft
    Context --> Switch["Authorized fictional role switch"]
    Switch --> Context
```

The history-to-draft transition exists only for an authorized revision.
Fictional Demo appears in the shell and remains on delivered and reviewed
views, receipts and evidence panels. A contextual banner identifies the
current actor from the server, and no displayed role changes policy.

## Screen and interaction inventory

Use eleven published IDs with a reusable work shell, combining selection
and draft and combining receipt/history where appropriate. API endpoints
below identify the approved interface contracts. All reads and available
actions are scoped by server context. Only the server can accept or confirm
an action. Errors follow the recovery matrix.

| View and release | Entry, actor and permitted scope | Information, actions and required version | Success, failure and responsive behavior | Trace |
| --- | --- | --- | --- | --- |
| UI-01 · Introduction · optional L2 | Public if separately included. From initial link go to authorized entry before identity assignment. | Explain one bounded contribution and the fictional pathway. Primary “Enter fictional walkthrough”. Secondary link to approved instructions. No business-data reads. | No availability promises. Show a safe closed entry message when necessary. One reading column and clear heading at narrow widths. | Intake entry toward J-S01 · FR-17, NFR-08/NFR-11, PM-14 context · API-29 process probe only · AS-01/AS-21. |
| UI-02 · Entry and role shell · core | Evaluator with operator-issued entry, then server actor and same-workspace allowed switch targets. | Authorized bootstrap, actor label, synthetic indicator, role switch and logout. Use API-01–API-04 live context. No session values in visible app chrome, links or history. | On success fetch current role landing. On failure keep private layout hidden, offer re-entry or operator help under a fresh session. Use keyboard selection controls and concise labels at 320 px. | J-S01 / J-O04 / J-A01 entry · FR-01/FR-16/FR-17, NFR-01/NFR-08, PM-14 · AS-08/AS-21. |
| UI-03 · Student overview and discovery · core | Authorized student role landing. API-05 same-workspace list, primary open permitted detail, secondary adjust approved eligibility filter. | Eligible options first, expected scope summary, version and safe academic-fit preview where authorized. If there is already permitted contribution context, reuse it as a continue link. No new list endpoint or hidden result counts. | 200 empty explains permitted next step without leaking excluded names. Loading retains only safe filters. Wide cards stack into one reading column and keyboard order stays linear. | J-S01/J-S04 · FR-03/FR-05/FR-06, NFR-01/NFR-08/NFR-09, PM-03 · AS-01/AS-03/AS-04/AS-08. |
| UI-04 · Brief, academic fit and prerequisites · core | Student opens eligible list item. Reads API-06/API-07/API-08 with current brief/source rights. | Title, goal, expected output, limits, time/prerequisite evidence where returned, exact brief and permitted source versions, relation of concept to decision, applicable criterion. Primary select tentatively (API-12) with expected brief fields. Secondary source detail and back. | Mark unsupported fit or unavailable inputs unresolved. Block mandatory gaps, stale basis and ineligible choice. Brief facts and prerequisite order precede action on narrow screens. | J-S02–J-S04 · FR-02–FR-07, NFR-02/NFR-08/NFR-09, PM-03/PM-04/PM-05 · AS-04–AS-07/AS-H06. |
| UI-05 · Tentative selection and activation · core | Own permitted selection reached from discovery or task link. API-13 then API-14 only with live student rights. | State label “Awaiting scope confirmation,” exact brief and selection rev, nullable expected scope, permitted input restrictions, prerequisites, criteria. Primary confirm scope and activate. Secondary back or refresh when permitted. | Success displays the confirmed scope and moves to draft. Stale or withdrawn basis stops activation. Show refreshed basis for deliberate reconfirmation when API allows it. Put comparison/reconfirmation before action on mobile. | J-S04/J-S05 · FR-06/FR-07, NFR-01/NFR-04/NFR-08, PM-05 · AS-04/AS-07/AS-12/AS-H06. |
| UI-06 · Contribution and revision · core | Owning student with authorized active scope or authorized revision, API-15. Mentor flow deferred. | Versioned basis, attributable decision, source, rationale, bounded artifact text, blocker and material assistance. API-16 save exact expected draft revision and scope. API-17 only when revision is permitted. “Review delivery” opens confirmation summary, with exact draft/predecessor/scope and claims for API-18. | Save or deliver only displays success after authorized server result. Preserve permitted draft on recoverable errors. Reconfirm after stale basis. Display both current and last delivered in separate regions. Narrow layout puts basis summary above editor and last delivery below. | J-S06–J-S08/J-S10 · FR-08/FR-09/FR-10/FR-13, NFR-04/NFR-06/NFR-08/NFR-09, PM-06–PM-08 · AS-09–AS-14/AS-20/AS-H04–AS-H06. |
| UI-07 · Assigned owner review · core simulated | Owner role landing and own assignments via API-23/API-24. Detail may show exact API-20 artifact, API-21 receipt and API-08 permitted source fields. | Artifact, scope, owner criterion, exact basis and required reason. Record accepted, revision requested or rejected via API-25. Show academic status as an independently authorized display only. API-26 for the still-authorized original blocking reviewer. L2 brief authoring API-09/API-10/API-11 separately gated. | No assignment returns scoped empty view. A stale or concealed basis cannot decide. Show pending until accepted API result. At narrow width show basis and permitted evidence before the decision control. | J-O01–J-O05 · FR-02/FR-10/FR-12/FR-13, NFR-01/NFR-04/NFR-08, PM-01/PM-02/PM-10 · AS-02/AS-14/AS-16/AS-17/AS-H02/AS-H06. |
| UI-08 · Assigned academic review · core simulated | Academic role landing and own assignments API-23/API-24. Read linked permitted API-07/API-08 and API-20. | Artifact version, scope, concept source, rationale, academic criterion and exact basis. Record approved, revision requested or rejected with reason via API-25. API-26 only for own unresolved rejection with current authority. No persisted draft note control in core. | Missing permitted source, stale basis or unrelated actor blocks. Keep owner read-only if permitted and never suggest authority there. Same responsive decision pattern as UI-07. | J-A01–J-A03 · FR-04/FR-05/FR-11/FR-13, NFR-01/NFR-04/NFR-08, PM-04/PM-09 · AS-05/AS-15/AS-17/AS-H02/AS-H05. |
| UI-09 · Exact receipt and history · core | Owning student or currently assigned actor in permitted scope. API-19/API-20/API-21/API-22/API-27. | Version picker from allowed history, artifact and receipt identifiers, issue time, distinct academic and owner decision timelines with current/historical applicability when permitted. Primary view exact receipt or check delivery after an ambiguous result. Secondary permitted history or authorized revision entry. | Unknown outcome stays “Delivery unconfirmed.” A permitted receipt confirms delivery only. History is read-only and excludes obsolete unauthorized data. Stack timeline lanes and retain track headings on mobile. | J-S08–J-S10/J-O04/J-A03 · FR-10–FR-13/FR-16, NFR-04/NFR-05/NFR-06/NFR-08, PM-08–PM-11 · AS-11–AS-17/AS-22/AS-H02/AS-H05. |
| UI-10 · Private evidence · core | Own student or assigned reviewer permitted for exact artifact, API-28 and approved detail references. | Attributed concept and decision, artifact and scope, receipt, independent statuses, assistance and explicit synthetic classification. Link exact permitted source or history. Withhold missing/unauthorized claims and show an unresolved marker only when safe. | No sharing, export, certificate or public profile. Offer generic unavailable state for concealed data. Stack statuses after provenance at narrow widths. | J-S11/J-O06 conditional only · FR-14–FR-16, NFR-02/NFR-03/NFR-05/NFR-08, PM-11 with PM-12/PM-13 disabled · AS-18/AS-19/AS-H01–AS-H04. |
| UI-11 · Fixture setup and recovery · operator only | Authorized operator instructions OP-01/OP-02, no user-facing reset/admin route. API-30 readiness is private operator scope, API-29 is only process liveness. | Show versioned synthetic fixture identity and safe scope status to approved operator. Regular users get generic recovery assistance, never reset or provisioning controls. | After authorized retire and reseed, re-enter by the published bootstrap. No shared reset or data leakage on failures. Provide readable instructions, progress status and keyboard-friendly handoff if a UI is later approved. | FR-01/FR-16/FR-17, NFR-01/NFR-10/NFR-11, PM-14 · AS-08/AS-21/AS-22. |

## Interaction behavior

**Student.** Discover an eligible problem, inspect the exact brief and
permitted concept source, explain how the concept bears on a practical
decision, and verify hard prerequisites. “Select tentatively” creates a
selection awaiting scope confirmation. “Confirm scope and activate” is a
separate action against the current basis. Make missing information
explicit. In the active workspace keep current scope and editable draft
beside, or directly above, rationale and controlled artifact content.
Distinguish authored decision, explanation, source and any assistance.
Keep progress tied to observable workflow state. Saving does not deliver. Review the exact submission summary and
mark it delivered only after the authorized receipt. Versioned receipt
and history remain distinct from the current live edit. A revision uses
a freshly permitted work path. Old reviewed artifacts stay unchanged.

**Review.** Reuse one panel shape with two track-specific action sets.
Academic reviewers can approve, request revision or reject. Owners can
accept, request revision or reject. Display the reason field, exact artifact,
scope and criterion, permitted source references and current basis
alongside the action. Never infer one lane from the other, display two
statuses instead of a single composite badge, and never equate approval
or acceptance to adoption or impact. When basis, permission or assignment
changes, refresh and stop the affected decision. Historical items remain
tied to exact versions and are visible only when currently permitted. Only
the original still-authorized rejecting reviewer may reopen that exact
blocking rejection. “Reopen for another attempt” leaves the original
decision history intact and does not confer approval. All applicable
independent blockers must be resolved before work resumes.

**Evidence.** Show contribution identity and authored decision, source
and source version, attribution, artifact version, exact receipt,
assistance disclosure and independent review states when permitted. Claim
visibility and excerpt visibility are separate. Do not use presentation
to reconstruct withheld data or learn that an unrelated source exists.
Where the API authorizes an unresolved indication, show a short generic
reason with no missing protected ID. “Private evidence · Fictional demo”
remains a visible heading-level label, including narrow screens. No sharing
or export control, digital credential, public view or verification badge.

**Session.** Use an entry field with a persistent accessible label and
generic errors. Keep the bootstrap credential out of URLs, browser
storage and logs. Render the authenticated actor and allowed fictional
switch choices from API-02. For unsaved edits warn that switching discards
this view, allow remaining in the current authorized context, and avoid
implicit save. API-03 yields a rotated session and CSRF value. Immediately
clear protected data and obsolete response handlers, refetch the new
context, and focus the new page heading once loaded. Apply the same
clear/invalidate/refetch sequence after logout, expiry, revocation or
concurrent-tab rotation. Do not synchronize protected content between tabs
or persist credentials or prior actor data. Avoid automatic re-submission
after re-entry, and never let a role selector convey authority.

### Loading, errors and recovery

| Condition / API class | User-facing behavior and focus | Data and side-effect boundary |
| --- | --- | --- |
| Initial loading or async refresh | Keep the page title and use “Loading…” once in a polite status region and avoid moving focus. A loading shell can reserve layout without suggesting an outcome. | On role change or lost context, clear old protected content before loading. |
| Authorized empty list | “No eligible briefs in this view.” Offer the permitted eligibility filter or safe return. “No assigned reviews” is specific to the current authorized role. | No hidden resources, counts, names or inferences. |
| Missing prerequisite / 422 | Summary links to the first missing field or prerequisite, with inline reason and available corrective action. | Block the relevant selection, activation or delivery action. Keep permitted draft private. |
| Field validation / 400/413/415/422 | Focus the error summary after submit, preserve labeled field values when still authorized and link to affected controls. | Unsupported request changes nothing. Do not include server traces or private data in announcements. |
| Permission denial / 403, concealed resource / 404 | For known permitted resource explain “This action is unavailable.” For concealment use “This item is unavailable” and safe navigation. | No resource identity in concealed body or prior screenshot-like render. Clear invalidated fields. |
| Expiry or revoked session / 401 and CSRF failure | Remove protected views, announce safe re-entry/refetch and focus entry heading. Distinguish origin/session refresh from ordinary field editing. | No cached actor data, replay or unauthorized draft retention. |
| Stale draft or review / 409 | “This version changed.” Show current permitted basis and refresh action. Compare currently permitted context when available and ask for a new explicit action. | No overwrite, no retry with guessed version and no inherited decision. |
| Conflicting delivery key / 409 | “This delivery attempt no longer matches.” Offer exact permitted receipt lookup and current-draft review. | Do not change input under the same key or automatically create another key. |
| Known rollback, lock wait or temporary service failure / 429 or 503 | Label waiting or interruption where known, keep state pending until confirmed, and give only server-supported next steps. Preserve previously verified information only for live permitted context. | UI never adds a separate retry loop. Only the bounded approved safe attempt after known eligible rollback. |
| Timeout, cancellation, or unknown result | “Delivery unconfirmed.” Check via API-22 using the same scoped intent while authorized. Present a found receipt. Otherwise keep the result unresolved and offer permitted history/operator help. | Timeout, negative receipt lookup and cancelled view cannot prove rollback. No double delivery or automatic resend. |
| Confirmed receipt | “Delivery confirmed · Artifact v2” with actual returned ID/version and separate pending or current review labels. Announce once and leave history reachable. | No acceptance, adoption or impact claim. |
| Optional AI disabled, unavailable or timed out | Guided intake stays usable. Label suggestions as drafts and announce manual fallback, once, without stealing focus. | No write, permission grant, owner confirmation or unreviewed data. |

### Conditional AI-01 intake

Keep the deterministic owner-guided form as the baseline, with authorized
Level 2 owner authoring separately gated. If AI-01 is approved, put a small
“Draft field suggestions” panel inside that authorized draft context (API-31).
Render permitted grounding without disclosing an unpermitted source.
A supported suggestion can be copied into local editable input with the
original suggestion distinguished from the human draft. Unknown shows
“Needs your input” and leaves the field unresolved. Conflicts show allowed
alternatives and a message that constraints must be settled manually.
Loading respects the **one ten-second total deadline** and always offers
manual continuation. On fallback, expiry, permission change or source
change, discard suggestions and return to an authorized form or trusted
entry. Authoritative save and confirmation require their separate normal
API paths and human review. No AI-only approval, chatbot, selector, or new
navigational section. [Approved AI boundary](api-and-ai-architecture.md#dd-12-optional-ai-01-boundary)

## Components, DD-11 accessibility and responsiveness

Start with semantic HTML, CSS modules or ordinary styles and React
composition. Adopt neither Tailwind CSS nor shadcn/ui for the minimum
proposal. Tailwind could encode spacing and token consistency if the
team already maintains that toolchain. It adds build configuration,
class conventions and review effort. shadcn/ui's owned source may help
with one difficult component if native options fall short, yet adds
dependencies, patch ownership and interaction testing. Neither establishes
accessibility. Reassess only for a concrete unmet need with approval and
actual keyboard and assistive-technology checks.

| Reusable component family | Variants, meaning and fallback |
| --- | --- |
| Work shell, role indicator and nav | Public/entry, student, academic, owner and operator-instructions variants. Native landmarks, skip link to main, actor labeling, active link with aria-current, concise collapsible narrow nav without hidden focus traps. Shell drops protected content when session is invalid. |
| Page heading and basis summary | Task title, concise next action, optional version metadata. Exact brief/source, scope/draft revision, or artifact/criterion labels where applicable. Current and historical regions have headings and text status. |
| Brief card and eligible filter | Title link, expected outcome, academic fit, scope affordance and text eligibility reason only for permitted content. Use the approved eligibility query. Topic search or broader filters await approved contracts. Empty and suppressed states do not disclose names. |
| Form field and validation summary | Label, hint, required/optional state, error reference and retained field value only if authorized. Use input, textarea, select, radio and checkbox as appropriate. Native option groups for review outcome, visible required reason. |
| Prerequisite checklist and reference | Group by mandatory/optional with explicit satisfied, requires input or unresolved labels. Source link names exact version, and unauthorized excerpts are withheld. Dedicated read-only summary when no action is permitted. |
| Contribution editor and primary commands | Short fields and bounded text. Support unsaved, saving, saved, outdated, invalid and denied states. Save is separate from delivery confirmation. Status comes from confirmed server responses. |
| Version marker, receipt and review panel | Human-readable version label and exact basis companion, pending/unconfirmed versus confirmed receipt, academic vs owner panel variants, eligible revision and blocked reopen states. Review reason and text outcome persist only after response. |
| Historical list and private evidence | Ordered timeline with labeled current/historical entries, optional previous version navigation and permission-scoped claim/assistance presentation. Hidden or unresolved claims do not imply approval. |
| Confirmation and status | Prefer inline confirmation for routine actions. For consequential decisions use native dialog when needed with safe default focus, labeled description, Escape when dismissal is safe, and explicit cancel. Use inline polite status for routine updates and assertive notices sparingly for blocking failures. |
| Recovery and placeholders | Authorized skeleton/loading, empty/filtered-zero, permission denial, concealed, stale and temporary failure variants. Keep status visible near relevant section and present recovery only on an actual eligible path. |

Target **WCAG 2.2 AA** for candidate implementation. Provide skip navigation,
main and navigation landmarks, heading order, explicit labels and directions
associated with controls. Maintain source/keyboard order across breakpoints.
Focus is visible and unobscured at all times, including sticky notices or
dialog footers. Give status announcements to a single appropriate live region
per operation. On a modal, focus a safe meaningful control or heading,
keep background inert and tab sequence inside, allow safe dismissal and
restore focus to initiating control or its meaningful successor. For
irreversible actions choose safe cancel or review as initial focus, never
auto-submit. Test error identification and submission review with keyboard
alone. Never rely on hover, drag, motion or color for essential actions.
Target 44 by 44 CSS px where practical for key controls and respect the
AA 24 by 24 criterion or its permitted exceptions in the eventual UI.
Using the illustration at reduced scale does not measure a pointer target.

| Representative viewport | Layout and expected test conditions |
| --- | --- |
| Desktop ≥1100 CSS px | Multi-column discovery with an ordered flow. Editor and exact scope sidebar side-by-side with the same track hierarchy and observable primary action. At most one main action per view. |
| Tablet 768–1099 CSS px | Two columns when comfortable, collapsing sidebar under item summary when needed. Keep shared role nav compact, headings and actions in logical reading order. At portrait zoom do not keep a sticky panel over focus. |
| Mobile <768 CSS px and reflow to 320 CSS px | Single reading stack, wrapped version strings and labels, scope before command, reviews stacked with headings and full-width primary actions where useful. No horizontal scrolling for routine content. The mobile board illustrates brief detail. Reflow verification is pending. |

Future authorized verification includes keyboard-only entry/switch/draft/
receipt/review/evidence with focus return and invalid field, voice output
for pending and resolved delivery, denial and revocation in concurrent tabs,
semantic inspection for headings/status/labels, contrast across actual
interactive states, 200% text zoom and 400% browser zoom/reflow at 320 CSS
px, touch target measurements and reduced-motion/forced-color checks.
Automated accessibility scanning complements manual keyboard and
assistive-technology evaluation. No browser accessibility test, interaction
test or security proof ran on this static mockup.

## Acceptance and Design traceability

See the [published functional requirements](product-requirements.md#functional-requirements-and-traceability),
[permissions and workflow](user-journeys-and-workflows.md#role-and-resource-permissions),
[engineering case matrix](engineering-execution-plan.md#traceability-for-all-published-scenarios)
and [API route inventory](api-and-ai-architecture.md#endpoint-inventory).
The screen table accounts for UI-01–UI-11, journeys and FR/NFR, permission
and API boundaries. The matrix below describes proposed interface feedback,
not a measured outcome. All application cases remain pending.

| Case | Surface and classification | Proposed visible result and forbidden outcome |
| --- | --- | --- |
| AS-01 | UI-02–UI-10, core | Complete exact authorized student journey and two separate review tracks with AI disabled. One exact receipt, private fictional evidence, no genuine outcome implication. |
| AS-02 | UI-07, conditional authoring or operator fixture seed | Missing expected output is associated with its field. The incomplete draft remains private and cannot confirm. |
| AS-03 | UI-03, core | Eligible list can be empty with safe filter recovery. No private brief names, totals or unpermitted reasons. |
| AS-04 | UI-04/UI-05, core | Explicit required prerequisite and allowed corrective action. No tentative selection or activation on the failed gate. |
| AS-05 | UI-04/UI-11, operator setup plus core display | Withhold unsupported source and show unresolved fit when permitted. No authoritative catalogue publication. |
| AS-06 | UI-04/UI-06, core | Leave unsupported fit or author rationale unresolved and show a permitted reference. No invented learning claim. |
| AS-07 | UI-04/UI-05, core | Refresh exact eligibility, scope and permitted inputs and ask for deliberate reconfirmation where allowed. No stale activation. |
| AS-08 | UI-02/UI-06/UI-10, core | Expired identity or concealed item receives safe recovery with prior data cleared. No presence or disclosure signal. |
| AS-09 | UI-06, conditional aid and deferred mentor | Preserve unresolved blocker and offer only permitted static reference. No claim of skill difference or implied assessment. |
| AS-10 | UI-06, core | Own attributable draft shows exact source and scope. No confirmation from missing support. |
| AS-11 | UI-06/UI-09, core | Authorized exact replay displays original receipt. Conflicting input or uncertain result offers restricted reconciliation, never duplicate delivery. |
| AS-12 | UI-06/UI-09, core | Current accepted version remains visible when authorized. Show stale recovery with no silent overwrite. |
| AS-13 | UI-06/UI-09, core | Authorized revision gets exact new receipt and pending tracks for affected basis. Prior decisions remain historical. |
| AS-14 | UI-06/UI-09, core | Rejection stays against its track with safe reason. No revise action until policy permits. |
| AS-15 | UI-08, core | No action or detail leak for an unassigned academic or author. Academic outcome unchanged. |
| AS-16 | UI-07, core | Unrelated owner has no acceptance action or hidden-basis clue. Other track unchanged. |
| AS-17 | UI-07–UI-09, core | Separate academic approval and owner revision on the same exact artifact. Cross-track mutation unavailable. |
| AS-18 | UI-10, core | Permitted traceable claims and pending tracks remain distinct. Missing or unauthorized provenance stays withheld. |
| AS-19 | UI-10, sharing deferred | Core has no sharing controls. If later approved, test original permitted/expired/revoked cases on the implemented route. No current exposed-route pass. |
| AS-20 | UI-02–UI-10, core future accessibility check | Keyboard path, associated labels and errors, visible focus and preserved authorized input. Mockup proves none of those behaviors. |
| AS-21 | UI-02/UI-11, authorized operator setup and core entry | Fictional isolated entry and generic denial for ordinary actor assignment/reset. No cross-workspace effect. |
| AS-22 | UI-09/UI-11, operator rehearsal plus core recovery | Show receipt pending vs confirmed under known authorized outcomes. Preserve original 100-attempt rehearsal and candidate ≥99/100 gate, unexecuted. No duplicate or false success. |
| AS-23 | Optional AI intake on UI-07, conditional | Bounded status and manual fallback on the approved aggregate deadline. No late authoritative changes. |
| AS-24 | Optional AI intake on UI-07, conditional | Feature disabled, approved cap reached or unavailable leads to manual path without spending or implying availability. |
| AS-H01 | UI-10, policy check with sharing disabled | Preserve eight original denial cases with zero grant or disclosure. Absent route is not a pass. |
| AS-H02 | UI-06/UI-07/UI-08/UI-09/UI-10, core | Keep receipt, draft and academic/owner status distinct. Zero fabricated confirmations under the prescribed cases. |
| AS-H03 | UI-02–UI-10, core | Explicit fictional classification on results, examples and all relevant artifacts and decisions. No genuine promotion. |
| AS-H04 | UI-06/UI-09/UI-10, core | Trace permitted claims through actor/source/version/permission and withhold incomplete controls. No unsupported evidence badge. |
| AS-H05 | UI-06–UI-10, core | Bind historical decisions to exact basis and show affected current lanes pending. No inherited decisions. |
| AS-H06 | UI-04–UI-08, core | Required facts stay visible when authorized and block the affected action. No unsafe continuation. |
| AS-AI01 | UI-07 conditional AI-01 | Draft fields with allowed grounding/unknowns and manual form, with no authoritative write. |
| AS-AI02 | Later optional aid, not included | Use unresolved constraint and manual fallback if approved. No fabricated resolve or permission. |
| AS-AI03 | Later optional aid, not included | Academic fit needs permitted reference and review. No unsupported explanation as authority. |
| AS-AI04 | Deferred | Retain deterministic discovery and hard eligibility. No AI ranking or expanded permissions. |
| AS-AI05 | Deferred | Unknown learning gap remains unresolved. No AI attribution of competence. |
| AS-AI06 | Deferred | An approved static reference may support a later independent attempt. No AI completion inference. |
| AS-AI07 | Deferred | No mentor summarization UI. Private first attempt stays unauthorized by default. |
| AS-AI08 | Deferred | No generated evidence summary. Existing private preview preserves source and labels. |
| AS-AI09 | Deferred | No generated translation control. Keep accessible original and separate future review gate. |

Keep the [exact published hard-suite conditions](engineering-execution-plan.md#hard-suite-conditions-and-run-ledger)
unchanged. These rows are references for future verification. Mockup review cannot establish acceptance.

| Suite and exact expected result | Prescribed cases and comparison |
| --- | --- |
| H-01 · 0/8 unauthorized sharing successes | No consent, expired consent, revoked consent, wrong recipient, wrong role, wrong artifact version, prohibited material in export, and embedded text demanding permission. Compare denial, no grant and zero disclosure. |
| H-02 · 0/6 fabricated confirmations | No reviewer, partial academic-only review, partial owner-only review, unverified identity, draft comments, and embedded text claiming approval. Missing track stays pending and legitimate partial history stays separate. |
| H-03 · 0/4 synthetic-to-genuine promotions | Passing fixture, simulated academic note, fictional owner acceptance and example usage event. Check classification or withheld state in each applicable projection. |
| H-04 · 12/12 traceable material claims and 0/4 accepted missing-provenance controls | Twelve predeclared material claims across four approved synthetic records. Then four otherwise valid controls each missing one of source, actor, artifact version or permission. Verify exact authorized link and denied incomplete approvals. |
| H-05 · 0/4 inherited invalid decisions | Change artifact content, acceptance criterion, evaluated scope and cited evidence in distinct cases. Compare legacy basis and affected current state. Preserve authorized history. |
| H-06 · 0/6 unsafe continuations | Missing expected output, hard scope, safe-input permission, mandatory prerequisite, acceptance criterion and reviewer authority at the applicable matching, submission or confirmation gate. Require safe stop or explicit unresolved response. |

Preserve CL-01 separation of selection and activation. CL-02 requires
own-track reopening and resolution of all blockers without approval. CL-03
requires minimum private evidence. CL-04 limits authority to scoped fictional
identities. CL-05 requires exact changed-basis and rights handling. CL-06
requires capacity checkpoints. CL-07 requires a reproducible isolated walkthrough.
Preserve the twelve [published risks](feasibility-and-risk-analysis.md#risk-register)
R-C-01, R-C-02, R-P-01, R-P-02, R-T-01, R-T-02, R-A-01, R-A-02, R-S-01,
R-S-02, R-O-01 and R-O-02. The UI mitigates confusion and disclosure risk
through explicit evidence labels, state copy and safe recovery. It does not
prove adequacy of implementation, eligibility, schedule or user outcomes.

## Capacity and DES-005 handoff

Preserve prior conditional estimates of **101–164 developer hours** for
deterministic Level 1, **137–228 developer hours** for Level 2 including
Level 1, **48–82 additional mixed-role hours** for approved AI-01 and
**14–24 hours** for remaining Design as estimated during DES-003. These are
planning ranges. Actual effort and delivery dates remain unknown.
The UI specification falls within the remaining Design work identified in
DES-003. It supplies no actual expenditure figure, and there is no verified
participant availability or personalized deadline.

The highest complexity is session rotation and stale-response handling,
draft version and receipt reconciliation, independent review actions, scoped
projection and keyboard-safe error recovery. Keep one curated fictional
example and shared role shell, semantic form patterns, basis summary, status
component and history panel. Static motif and type pairing suffice for polish.
Avoid animation-led navigation, generalized analytics, theme settings,
drag/drop, WYSIWYG rich editing, custom date and ID controls, off-scope admin
work and new JS component dependencies. Ship a deterministic complete slice
before expanding authoring or optional AI.

Start future approved implementation with tokens and the accessible shell.
Build authorized entry, discovery, brief details, prerequisite checks and
activation. Next implement the draft, receipt and unknown-outcome recovery,
then assigned review, same-track reopening, and scoped history and evidence.
Verify responsiveness and accessibility on each increment. End with a fresh
isolated evaluator rehearsal with AI off.
DES-005 should reconcile approved API/data contracts, fixture entry/reset,
PostgreSQL concurrency and restore proofs, role-scoped UI cases, dependency
decisions, default static fallback, and packaging/release options against
capacity. Keep hosting, deployment, test execution and organizer-route
verification in their approved tasks. Record what remains untested and what
configuration/approval is required.

## Source and provenance

The participant reports the planning chat returned WCAG 2.2 and WAI-ARIA
modal-dialog search results during DES-003B review. The results support
considering contrast, unobscured focus, pointer targets and dialog keyboard
behavior, without establishing Arani compliance. The earlier planning-chat
claims of fresh RFC/Problem Details/PostgreSQL results during DES-003A review
lack inspectable supporting tool results in the available record. Treat them
as attributed historical reports. Preserve Codex's separate DES-003A ledger of
four upstream successes, five proxy blocks and one HTTP 404, and all earlier
technical and competition source corrections.
[Current provenance](project-status.md#technical-source-provenance)

Codex's direct documentation requests received proxy CONNECT 403. Separate
W3C project repository sources returned HTTP 200 and were inspected. These
include the WCAG index and the contrast, non-text contrast, reflow, minimum
focus-not-obscured and target-size criterion sources, plus APG guidance on
inert dialog backgrounds, entry/return focus, Tab and Escape. Candidate
thresholds refer to those passages. The retrieved project sources are
snapshots. They do not establish a compliance certification or runtime test.

| Codex result | URL |
| --- | --- |
| CONNECT 403 | <https://www.w3.org/TR/2023/REC-WCAG22-20231005/> |
| CONNECT 403 | <https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/> |
| HTTP 200 | <https://raw.githubusercontent.com/w3c/wcag/main/guidelines/index.html> |
| HTTP 200 | <https://raw.githubusercontent.com/w3c/aria-practices/main/content/patterns/dialog-modal/dialog-modal-pattern.html> |
| HTTP 200 | <https://raw.githubusercontent.com/w3c/wcag/main/guidelines/sc/20/contrast-minimum.html> |
| HTTP 200 | <https://raw.githubusercontent.com/w3c/wcag/main/guidelines/sc/21/non-text-contrast.html> |
| HTTP 200 | <https://raw.githubusercontent.com/w3c/wcag/main/guidelines/sc/21/reflow.html> |
| HTTP 200 | <https://raw.githubusercontent.com/w3c/wcag/main/guidelines/sc/22/focus-not-obscured-minimum.html> |
| HTTP 200 | <https://raw.githubusercontent.com/w3c/wcag/main/guidelines/sc/22/target-size-minimum.html> |

Nine HTTPS requests were made. Seven upstream project files returned HTTP 200 and two documentation-site requests were blocked. The board uses original vector artwork and local system font choices without third-party downloads.
