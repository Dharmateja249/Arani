# Decision log

| ID | Status and source | Decision | Rationale or trigger for reconsideration |
| --- | --- | --- | --- |
| D-001 | Participant-approved UND-001 scope | Inspect and draft. Obtain explicit approval before writing repository files. | Keep the foundation reviewable before making repository changes. |
| D-002 | Participant-selected configuration | Use the reported GPT-6.2 Sol and Medium configuration for UND-001 and UND-001B. | Structured inspection and documentation warrant moderate reasoning. See the [model-selection log](../codex-evidence/model-selection-log.md) for provenance. |
| D-003 | Approved for UND-001B | Use docs/ for requirements and decisions and codex-evidence/ for execution records. | Limit duplication. Split individual evidence records out when the index becomes difficult to scan. |
| D-004 | Provisional | Use the supplied lifecycle names as the working framework. | Revise stage labels and mappings once workshop materials are available. |
| D-005 | Participant-approved UND-001B scope | Create the eight corrected foundation files on work and pause after verification for commit approval. | Implement the reviewed drafts within the approved change set. |
| D-006 | Participant-approved repository rule | Require approval for changes to models, reasoning effort, MCP connections or permissions, network permissions, dependencies, external services, architecture or task scope as specified in AGENTS.md. | Give the participant the rationale, alternatives, expected benefit and relevant risks before making the change. |
| D-007 | Participant-approved UND-001C scope | Create one local commit on work with the eight foundation documents and the UND-001C evidence updates. Obtain separate approval before remote publication. | Preserve the verified foundation in local Git history. |
| D-008 | Participant-approved UND-001D publication | Publish the one approved foundation commit directly to origin/main once the live baseline and fast-forward checks pass. | The push succeeded and the live ref was verified. See the [publication record](../codex-evidence/evidence-index.md#und-001d). |
| D-009 | Participant-approved UND-002B policy | Adopt the [reasoning-effort selection policy](codex-capability-inventory.md#reasoning-effort-selection-policy) for future proposals. | Match effort to the task and retain the existing approval requirement for any setting change. |
| D-010 | Participant-approved UND-002C publication | Commit and publish the seven capability and evidence documents to origin/main using a non-forced fast-forward. | The push and independent live-ref query succeeded. See the [UND-002C record](../codex-evidence/evidence-index.md#und-002c). |
| D-011 | Participant-approved UND-003B documentation | Preserve the firsthand student-side account and broader product vision. Treat the [manual pilot](validation-plan.md#candidate-manual-pilot) as a research proposal. | The participant reported a student-side experience. Revisit prioritization after firsthand owner evidence and [competitor research](competitive-analysis.md#research-questions-for-und-004). |
| D-012 | Participant-approved UND-003C publication | Commit and publish the eight verified discovery and validation documents with a non-forced fast-forward. | The live ref and local state were verified. See the [UND-003C publication record](../codex-evidence/evidence-index.md#und-003c). |
| D-013 | Participant-approved UND-004B documentation | Record planning-chat source verification and preserve the [Knowledge-to-Impact Chain](problem-discovery.md#knowledge-to-impact-chain) and three manual journeys as research hypotheses. | Keep feature, architecture, and originality decisions open pending workflow verification and stakeholder evidence. |

Add future decisions with a stable ID, status, human owner, rationale and any
condition that would reopen the decision.
