# Codex Evidence Pack

Use the [evidence template](evidence-template.md) to record each stage and the
[model-selection log](model-selection-log.md) to record configuration choices.

| Task ID | Stage | Status | Evidence |
| --- | --- | --- | --- |
| SETUP-001 | Cloud onboarding before lifecycle work | Participant-reported | [SETUP-001](#setup-001) |
| UND-001 | Understand | Inspection and drafts completed | [UND-001](#und-001) |
| UND-001B | Understand | Approved foundation files created and verified. | [UND-001B](#und-001b) |
| UND-001C | Understand | Participant approved one local foundation commit. | [UND-001C](#und-001c) |
| Pending | Plan, Design, Implement, Test, Review, Deploy and Automate | No records yet | Add links as work is performed. |

## SETUP-001

- **Lifecycle stage and objective** — Cloud onboarding before lifecycle work.
  Prepare the Arani environment and repository checkout.
- **Model and reasoning effort** — GPT-6.2 Sol and Light as displayed during
  onboarding, according to the participant.
- **Configuration source and rationale** — Participant-supplied observations.
  Independent runtime metadata and historical selection rationale are unavailable.
- **Codex capabilities actually used** — The participant reported
  Cloud Environment Onboarding: Setup and an execution duration of 51 seconds.
- **Commands actually executed** — Unknown. No onboarding command log was supplied.
- **Outputs and artifacts** — The participant reported environment Arani,
  baseline `c030f96`, successful repository access and a clean checkout containing
  only README.md. The participant subsequently confirmed environment publication.
- **Verification results** — Historical execution and configuration remain
  unverified. UND-001 and UND-001B independently observed the checkout and full
  baseline SHA. Those checks establish repository state during the later tasks.
- **Human decisions** — The participant identified the environment and repository
  and confirmed publication of the Cloud environment.
- **Limitations and failures** — Historical commands, failure details and
  runtime metadata are unavailable.
- **Session reference** — Unavailable.
- **Git commit reference** — Participant-reported baseline `c030f96`.
  Relationship to the historical execution remains unverified.

## UND-001

- **Lifecycle stage and objective** — Understand. Inspect repository state and
  draft the competition foundation and evidence records for review.
- **Model and reasoning effort** — GPT-6.2 Sol and Medium.
- **Configuration source and rationale** — Participant selection, unverified
  against runtime metadata. The participant selected moderate reasoning for
  structured requirements analysis, repository inspection and documentation.
- **Codex capabilities actually used** — Cloud environment readiness and status,
  Cloud Runtime skill, attachment retrieval, shell, Git and in-session drafting.
- **Commands actually executed** — From `/workspace`, `cat` read the pasted brief,
  `ls -la` listed workspace entries and `rg --files` searched for instructions.
  From `/workspace/Arani`, `pwd -P`, `git rev-parse`, `git remote -v`,
  `git branch`, `git status`, `git log`, `git ls-files`, `git ls-tree`,
  `git config --local --get`, `git --version`, `ls -la`, `cat README.md`,
  `rg --files`, and explicit ancestor instruction checks inspected the checkout.
  `GIT_TERMINAL_PROMPT=0 git ls-remote --symref origin HEAD refs/heads/main`
  checked the live remote. For each of the three links in the
  [competition guidelines](../docs/competition-guidelines.md), the HTTP loop ran
  `curl -sSL --max-time 15 -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' "$source_url"`.
- **Outputs and artifacts** — Inspection report, eight proposed document
  contents, traceability matrix and acceptance plan presented in chat.
- **Verification results** — Checkout identity, baseline, inventory, clean
  state and remote default branch passed. Local `work` differed from the
  originally expected local `main`. All three official-source requests were
  blocked at proxy CONNECT with 403. Curl returned exit code 56 for the loop's
  final request, with HTTP 000 and zero bytes downloaded for each request.
  The initial workspace instruction search returned exit code 1 with no matches.
- **Human decisions** — The participant authorized read-only inspection and
  drafting. The original task prohibited repository file creation, modification
  or overwrites until explicit approval. It also prohibited stack selection,
  feature implementation, dependency installation, model or effort changes,
  new MCP connections, unauthorized permission requests, access to unrelated
  repositories, commits, pushes and deployment.
- **Limitations and failures** — Official materials and public repository
  visibility remained unverified. No historical onboarding log or independent
  execution configuration metadata was available.
- **Session reference** — Unavailable.
- **Git commit reference** — Inspected baseline
  `c030f960546d5aa90766341b41299264f00de48a`. No draft commit.

## UND-001B

- **Lifecycle stage and objective** — Understand. Reinspect the repository,
  write the eight approved foundation documents with corrections, and verify them.
- **Model and reasoning effort** — GPT-6.2 Sol and Medium.
- **Configuration source and rationale** — Participant-approved continuation
  for inspection, documentation and verification. No independent runtime metadata
  or new selection rationale was available.
- **Codex capabilities actually used** — Cloud environment status and readiness,
  Cloud Runtime guidance, shell and Git for inspection, shell for writing
  Markdown, and Python standard library for documentation verification.
- **Commands actually executed** — From `/workspace/Arani`, preflight ran
  `pwd -P`, `git rev-parse --show-toplevel HEAD`, `git branch --show-current`,
  `git branch --all --verbose --no-abbrev`, `git remote get-url origin` with
  redaction, `git --no-optional-locks status --short --branch --untracked-files=all --ignored`,
  `git ls-files`, `sha256sum README.md`, explicit ancestor instruction checks,
  `rg --files --hidden --no-ignore -g '!.git/**'`, and
  `GIT_TERMINAL_PROMPT=0 git ls-remote --symref origin HEAD refs/heads/main`.
  `mkdir -p docs codex-evidence` and `cat >` with shell noclobber created the
  eight approved files. Inline `python3` commands refined AGENTS.md and
  recorded verification results in this index and project status.
- **Outputs and artifacts** — Root [AGENTS.md](../AGENTS.md),
  [competition guidelines](../docs/competition-guidelines.md),
  [assessment matrix](../docs/assessment-matrix.md),
  [project status](../docs/project-status.md),
  [decision log](../docs/decision-log.md), this evidence index,
  [evidence template](evidence-template.md) and
  [model-selection log](model-selection-log.md).
- **Human decisions** — The participant approved the eight file writes and
  supplied URL, onboarding evidence and approval-rule corrections. The
  participant reserved approval to commit and prohibited push, deploy and
  submission in this task.
- **Limitations and failures** — The official-source proxy failures are
  historical UND-001 evidence. No source requests were repeated and no source
  was independently verified. Public access and official submission details are
  pending. No application exists, so application tests were not run.
- **Session reference** — Unavailable.
- **Git commit reference** — Inspected baseline
  `c030f960546d5aa90766341b41299264f00de48a`. Document commit pending.

### UND-001B verification

| Status | Actual command or check | Result |
| --- | --- | --- |
| Completed | `git --no-optional-locks status --short --branch --untracked-files=all --ignored`, `git rev-parse HEAD`, `git branch --show-current`, `git diff --exit-code HEAD --`, `sha256sum README.md` | Exactly eight untracked additions. Branch `work` and baseline SHA unchanged. Tracked diff empty. README SHA-256 matched the preflight value `13f48a73d94c00496e01d680e6f6946f2f0f55e4ff763638c240234c749e13f0`. |
| Completed | Inline `python3` verifier using `pathlib`, `re`, `hashlib`, `subprocess` and `urllib.parse` | Asserted the eight regular files and exact porcelain status paths. Resolved 28 local Markdown links including heading anchors. Checked all six requirement IDs in both tables, all five rubric weights summing to 100, all three evidence records and their reported configurations, and the permanent approval rules. Matched the sole submission form URL against the approved value. Found no draft insertion placeholders or common credential patterns. |
| Completed | `git ls-files --others --exclude-standard`, `git diff --no-index --check -- /dev/null "$file"`, `git diff --no-index -- /dev/null "$file"` for each new file | Reviewed every addition in full. Whitespace checks produced no diagnostics. Full diffs returned 1 for each new file, as expected for differences. |
| Failed on first pass, resolved on rerun | First diff loop ran `git diff --no-index --check` directly under `set -e` | The no-index command returned 1 on the first new file and ended the loop. The corrected loop accepted 1 when the check emitted no diagnostics and completed the review of all eight files. |
| Blocked | Organizer-source verification | UND-001 observed proxy CONNECT 403 for all three links. UND-001B did not retry or bypass the restriction. |
| Pending | Organizer details, public repository access, commit approval and remaining lifecycle work | The workshop date, deadline, official stage definitions, submission rules and signed-out access are unverified. No application tests apply at this stage. |

## UND-001C

- **Lifecycle stage and objective** — Understand. Reverify and review the eight
  foundation documents, record approval, and create one local commit on `work`.
- **Model and reasoning effort** — GPT-6.2 Sol and Medium.
- **Configuration source and rationale** — Participant-approved continuation.
  Independent runtime metadata and a new selection rationale were unavailable.
- **Codex capabilities actually used** — Cloud environment readiness and status,
  Cloud Runtime guidance, shell and Git for repository inspection and full diff
  review, and Python standard library for Markdown verification and scoped edits.
- **Commands actually executed** — From `/workspace/Arani`, preflight ran `pwd -P`,
  `git rev-parse --show-toplevel HEAD`, `git branch --show-current`,
  `git remote get-url origin` with URL redaction,
  `git --no-optional-locks status --short --branch --untracked-files=all --ignored`,
  `git diff --exit-code HEAD --`, `git diff --cached --exit-code`,
  `sha256sum README.md`, `git var GIT_AUTHOR_IDENT` and
  `git var GIT_COMMITTER_IDENT` with identity output suppressed. The UND-001B
  inline `python3` verifier and per-file `git diff --no-index` review were rerun.
  Inline `python3` and a scoped append recorded approval and preflight results.
- **Outputs and artifacts** — Eight foundation documents including updated
  evidence, configuration, decision and status records. The authorized commit
  message is `docs: establish Arani competition and evidence foundation`.
- **Verification results recorded before commit** — Preflight confirmed the
  expected checkout, origin, branch and HEAD, an empty index, exactly eight
  untracked additions and a matching README checksum. Full contents reviewed.
  All 28 pre-existing internal links resolved, including section anchors.
  All six requirements, five rubric weights totaling 100, three prior records,
  approval rules and the approved form URL passed. The whitespace, insertion
  marker and common credential pattern checks produced no findings. After the
  evidence update, the verifier resolved all 30 links and checked all four
  evidence records. The first updated verifier expected 31 links. Correcting
  that count to 30 resolved the assertion without document link changes.
- **Human decisions** — The participant approved one local commit of the eight
  files, including the UND-001C evidence updates. Remote publication requires
  separate approval.
- **Limitations and failures** — Organizer sources remain unverified after the
  historical proxy failures in UND-001. Public access remains unverified.
  No application tests apply at this stage.
- **Session reference** — Unavailable.
- **Git commit reference** — Observed parent baseline
  `c030f960546d5aa90766341b41299264f00de48a`. The resulting SHA and post-commit
  verification belong in the task response and a subsequent evidence update.
