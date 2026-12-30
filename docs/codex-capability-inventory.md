# Codex capability inventory

This inventory records what UND-002 observed for Arani and the policy approved
in UND-002B. Capability exposure is evidence that a tool was visible. Readiness
also requires a successful operation against the intended account, repository,
service or environment. See the [UND-002 evidence record](../codex-evidence/evidence-index.md#und-002).

## Demonstrated capabilities

| Capability | Observed use and supporting evidence | Practical use |
| --- | --- | --- |
| Cloud environment status and readiness, shell and Git inspection | UND-002 checked the workspace, branch, clean tree and live main ref. UND-002B repeated the baseline checks. | Tie a task or release to a specific repository revision. |
| Existing GitHub connector | UND-002 called get_repo for Dharmateja249/Arani. The result reported public visibility and main as the default branch. Signed-out access remains unverified. | Read repository metadata or review evidence for the relevant project. |
| Attachment retrieval and Cloud Runtime guidance | [UND-001](../codex-evidence/evidence-index.md#und-001) read the participant brief and used the workspace guidance. | Trace a requirement to the participant's supplied source. |
| Scoped Markdown edits and Python standard-library checks | [UND-001B](../codex-evidence/evidence-index.md#und-001b) and [UND-001C](../codex-evidence/evidence-index.md#und-001c) checked links, rubric weights, evidence records and file scope. | Validate the Evidence Pack and repeat the same checks after approved edits. |
| Local Git commits and remote Git publication | UND-001C created the foundation commit. [UND-001D](../codex-evidence/evidence-index.md#und-001d) pushed the approved commit and independently re-read the live ref. | Preserve reviewable changes and verify the revision actually published. |

## Availability and prerequisites

| Status in UND-002 | Capability | Proposed use and prerequisites |
| --- | --- | --- |
| Exposed or found on PATH, unused in UND-002 | Patch editing, Python, Node and npm | Patch editing can scope changes. Python was used in earlier tasks. Node and npm were found on PATH. These observations establish neither an approved stack nor installed application dependencies. |
| Exposed, execution unverified | Cloud desktop and browser interaction, Figma, ChatGPT Space | Exercise an approved role flow, resolve a design ambiguity or organize supplied research. Confirm the target session or workspace, access and a concrete need first. |
| Exposed, operation-specific access or approval required | GitHub issue, PR and Actions tools, Codex task attachments and delegation, automations | Inspect a relevant review or CI result, or schedule a proven evidence check. Verify operation-specific permissions. Obtain approval for external writes or scheduling, and confirm solo-challenge rules before considering delegation. No such workflow was run. |
| Exposed, integration readiness unverified | Render, Vercel, Sites, MongoDB Atlas | Check logs or a running revision only after a release route is approved. Inspect data only for an approved datastore and permitted access. No provider or datastore was selected. Cloud status showed only an SSH portal in UND-002, so an HTTP preview path was not established. |
| Exposed, optional | Image generation, sound and video inspection | Use only when an approved design needs an original asset or an existing demo needs inspection. No current foundation deliverable requires these tools. |
| Unavailable or unverified for UND-002 | General web search, signed-out GitHub access, application runs and runtime configuration metadata | No callable general web-search tool was identified. No signed-out check, application build or test, or runtime model and effort verification occurred. |

Follow [AGENTS.md](../AGENTS.md) for scope and approval. Before proposing a
model or effort change, new MCP connection, permission expansion, dependency,
external service or significant architecture or scope change, give the
participant the rationale, alternatives, expected benefit and relevant risks.
Publishing, pushing, deployment and submission need explicit approval.

## Provisional lifecycle mapping

Only actions linked to completed evidence are demonstrated. The examples below
describe proposed future work unless the row states otherwise. The official
stage definitions remain unverified.

| Stage | Practical capability use | Evidence to retain |
| --- | --- | --- |
| Understand | Inspect supplied materials and repository state. Document one firsthand example of the student's problem and separate observations from assumptions about demand and impact. UND-002 verified the baseline and visibility metadata. | Problem statement, traceability, assumptions and observed source or ref. |
| Plan | Define one smallest useful workflow from problem intake through student response and evaluation. Identify dependencies, acceptance criteria and the first decision needing participant input. | Approved scope, milestones, rationale and links to requirements. |
| Design | Walk through student, problem-owner and evaluator roles. Use a repository diagram or approved design tool when visual review resolves a concrete ambiguity. | Reviewed flow, access and data-handling decisions, and rationale for revisions. |
| Implement | After scope and architecture approval, use scoped edits and shell checks for one end-to-end workflow. Review the diff and exercise its normal entry point. | Reviewed diff, reproducible command and observed behavior at a revision. |
| Test | Execute functional tests and use browser checks where interaction or role boundaries matter. | Commands, results, any observed failure and retest, and relevant browser evidence. |
| Review | Compare the diff, test results and requirements. Use GitHub review when it fits the approved workflow. | Findings, fixes, remaining risks and the participant's decision. |
| Deploy | Publish an approved runnable release or live URL, then verify the revision and smoke-test the core flow as a fresh reviewer. The UND-001D push published documentation. | Release reference, observed smoke test and access or run instructions. |
| Automate | Turn a proven evidence-link check or stable product smoke test into an approved CI or scheduled check. | Trigger, actual run result and where the participant can inspect failures. |

## Reasoning-effort selection policy

This policy was approved in UND-002B. The task configuration remains GPT-6.2
Sol with Medium effort, as supplied by the participant. Runtime verification,
comparative benchmarks and support for each effort level in this interface
are unverified.

| Effort | When to propose it |
| --- | --- |
| Light | Bounded, reversible work with explicit checks, such as verifying one ref or updating a known field from supplied evidence. |
| Medium | Multi-source requirements work, routine scoped implementation, or verification spanning several documents or files. |
| High | A consequential decision with interacting constraints, such as assessing approved architecture options, reviewing access boundaries, or diagnosing a difficult integration failure. |
| Extra High | Only if supported by the selected model and interface and a defined, high-consequence problem remains unresolved after a bounded higher-effort pass. Consider improving the evidence or narrowing the question first. |

Record the task, current setting, rationale, alternatives, expected benefit,
relevant risks and a stopping condition. Obtain participant approval before
changing model or effort, and record the configuration source in the
[model-selection log](../codex-evidence/model-selection-log.md).

## Evidence rules

- Use a capability when it answers a project question or verifies a deliverable.
  A role walkthrough that changes the design, a test that catches a regression,
  and a release check that proves the submitted revision runs are useful examples.
- Avoid redundant calls, artificial failures and tool use for rubric coverage
  alone. Establish or expand connections only for a concrete approved need.
- Record the action, artifact, outcome and any limitations. Mark tool discovery
  separately from execution and record failed checks as failures.
- Preserve contemporaneous observations. Add later verification with its task
  ID and source. Keep GitHub visibility, signed-out access and organizer-source
  verification as distinct checks.
