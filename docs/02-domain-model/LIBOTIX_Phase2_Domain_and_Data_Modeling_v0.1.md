# LIBOTIX — Phase 2: Domain and Data Modeling

**Reconciled R1 design, 2026-12-06. The accompanying RECONCILED_BASELINE_R1.md is the controlling decision record for all nine folders. Earlier historical calculations, experiment results, audit snapshots, references and version histories are retained as provenance, not as current limits or passed release gates. Corrected contracts are in last 3/source. Actual deployment, provider qualification, security, restore, real model evaluation and approval remain pending.**

**Version:** 0.1 — proposed review baseline  
**Date:** 2026-12-06  
**Inputs:** Prototype FRD v0.10 (1), Phase 1 Requirements & Architecture Readiness v0.1, supplied Phase 2 eight-step method.  
**Status:** Desk modeling completed; Phase 1 and Phase 2 approvals pending. No implementation, migration, workshop, security test, or external provider review performed.

## 0. Scope and design drivers

Preserve all 45 FRs (42 Must, 1 Should, 2 Could), 5 core flows, 26 proposed NFRs, 7 deployment gates and the submitted Libotix concept. The 70/30 guideline defers enterprise scale, not product behavior. The future product denominator is unknown; no quantified reduction in effort is claimed. Scope remains invited developers, authorized public/purpose-built repositories, one initial provider and ecosystem, browser application, read-only source access, isolated controlled tests and human approval with no remote writes. Private/secret-bearing workloads remain gated. This document proposes domain and logical data decisions, not a physical database, vendor, API protocol, execution platform or agent framework. Logical records below are not necessarily separate tables or services. Earlier presentation's three agent roles remain product context; Phase 1 has not approved orchestration.

R1 pilot planning: 20 invited accounts, 10 concurrent users, one active case and one execution job, up to five repos/20 failures, 50 failure events/day and 5 reads/s load test. Prior 3/4 and 10 cases/day are historical scale-up comparisons. Each case has finite plan-specific reserved counts, bytes, tokens and deadline; ₹0 incremental cash. See R1-01.

| Phase 1 driver | Modeling implication |
|---|---|
| ASR-1 isolation/access | Workspace and repository grants; separate credentials and execution artifacts; deny out-of-scope operations. |
| ASR-2 evidence and causal correctness | Immutable revision-scoped observations, preregistered predictions, per-symptom findings, versioned policy, independently verified recovery. |
| ASR-3 long-running work | Durable state/events, attempt identities, reservations and terminal reports; recover or mark incomplete after restart. |
| ASR-4 real intake and evidence | Provider identities, attempt dedupe, captured revision/environment provenance, freshness and authorization checks. |
| ASR-5 AI reasoning and cost | Distinguish proposals from authoritative facts; model invocations and budget accounting; minimized authorized context. |
| ASR-6–9 | Review binds to exact verification; compact read views; correlated diagnostics; explicit lifecycle and deletion. |

## 1. Shared vocabulary (Step 1)

Canonical names apply to UI, API, documentation and future code. Internal IDs may use singular entity names. Avoid the listed aliases in authoritative records; external terminology can be mapped at integration boundaries. Owners are proposed accountable roles, not confirmed staff. Eng=engineering, Sec=security, Prod=product, Test=tester, Ops=operator. Technical terms are tagged T; all others D (domain). The event walkthrough below is a desk exercise, not a completed stakeholder event-storming workshop.

| Canonical term | Type / owner | Definition | Avoid | Example |
| --- | --- | --- | --- | --- |
| Workspace | D / Sec | Logical access boundary for an invited collaboration group. | tenant/account/org interchangeably | Hackathon pilot group |
| User | D / Sec | Authenticated human identity. | agent/customer | Engineer U1 |
| Membership | D / Sec | User-to-workspace assignment with role and status. | global admin | U1 is engineer in W1 |
| SourceConnection | D / Sec | Workspace-authorized read-only provider installation or connection. | GitHub token | Connection C1 |
| Repository | D / Eng | Provider-identified software project registered in one workspace. | app/branch | provider repo 123 |
| RepositoryGrant | D / Sec | Explicit scope of membership access to a repository and operations. | public means authorized | U1 may investigate R1 |
| Revision | D / Eng | Immutable source revision identity observed for a repository. | latest commit | commit SHA R1:a1 |
| Failure | D / Eng | Failed job or identifiable test execution tied to repository, revision and attempt. | incident/bug/root cause | R1 job 27 attempt 2 |
| TargetSymptom | D / Test | Observable failing behavior within a failure record. | whole build verdict | test checkout throws error E |
| Case | D / Prod | Bounded investigation of selected failures across repositories. | cluster/incident | Case 104 |
| CaseFailure | D / Eng | Association of an existing failure with a case and its selection context. | copied failure | 104 includes F1 |
| CandidateGroup | D / Eng | Provisional relationship among case failures; not a causal conclusion. | shared cause | F1 and F2 may relate |
| GroupMember | D / Eng | Association of a candidate group and an in-case failure with rationale. | confirmed member | G1 includes F2 |
| Artifact | D / Sec | Versioned content or retrievable source reference with integrity and classification metadata. | evidence by itself | CI log bytes/hash |
| Evidence | D / Eng | Provenance-bound observation or source reference used to assess a claim. | AI answer/proof | lockfile delta from R1 |
| EvidenceLink | D / Eng | Typed association of a claim or operation to actual evidence and its purpose. | free text citation | H1 cites E1 as support |
| ChangeDelta | D / Eng | Observed differences between comparable revision/execution contexts. | root cause | dependency X plus code Y |
| Factor | D / Test | Defined candidate contributing condition with explicit identity and equivalence scope. | package name alone | X v2, affected API behavior |
| Hypothesis | D / Eng | Falsifiable proposed explanation concerning a factor and target symptoms. | finding/verdict | X causes S1 under context K |
| HypothesisTarget | D / Eng | Association between a hypothesis and a case-scoped target symptom with expected outcome. | group verdict | H1 predicts S1 disappears |
| DecisionPolicy | D / Test | Versioned rules used to evaluate experiments and recovery evidence. | LLM confidence | Policy P1 |
| Experiment | D / Test | Preregistered plan to evaluate a hypothesis or recovery candidate. | single run | test X while holding Y |
| ExperimentArm | D / Test | Defined comparison condition and expected outcome within an experiment. | attempt | baseline or intervention |
| ExecutionAttempt | D / Eng | One actual invocation of an experiment arm with recorded observations. | experiment plan | arm B repeat 3 |
| Finding | D / Test | Authoritative, scoped result of applying a decision policy to evidence for a target symptom. | agent verdict | X supported for R1 S1 |
| SharedFinding | D / Test | Derived grouping of current supported findings for the same defined factor across two or more distinct repositories. | candidate group | X supported in R1/R2 |
| RecoveryCandidate | D / Eng | Proposed immutable version of a change set intended to restore behavior. | verified fix before testing | patch P1 |
| RecoveryTarget | D / Eng | One repository/revision/context and intended behavior covered by a candidate. | all affected repos by assumption | P1 targets R1:a1 |
| RecoveryVerification | D / Test | Authoritative assessment of a candidate version against required behavior and regression checks for its declared targets. | green build | P1 verified in scope |
| Review | D / Prod | Authorized human decision bound to current verification and exact change scope. | merge permission | reviewer approves P1 digest |
| CaseReport | D / Prod | Versioned view of all submitted failures, findings, limitations, next actions and usage. | AI chat transcript | report 104:v2 |
| ExportRecord | D / Sec | Record of an authorized recovery/report export bound to an exact version. | remote patch application | export E1 |
| Operation | D / Eng | Durable logical unit of admitted work within a case. | agent as owner | run arm A |
| Budget | D / Ops | Approved independent limits on a case and its consumption. | cost estimate only | approved finite plan deadline (R1-01) |
| UsageRecord | D / Ops | Metered or explicitly unknown consumption attributed to an operation/case. | invented tokens | provider reports 1200 tokens |
| CaseEvent | D / Eng | Append-only record of a meaningful case lifecycle transition. | mutable status log | CaseCancelled |
| AuditEvent | D / Sec | Append-only security/action record with actor, resource and outcome. | raw prompt log | AccessDenied |
| IntakeReceipt | D / Eng | Record of a provider delivery/import and its disposition. | failure ID | delivery d1 duplicate |
| ModelInvocation | D / Eng | Record of a bounded reasoning request, model configuration and outcome. | authoritative experiment | challenger call 2 |
| EvaluationExample | D / Test | Authorized independent ground-truth fixture or rubric example for quality evaluation. | customer training corpus | blind decoy fixture |
| EvaluationRun | D / Test | Recorded evaluation of a versioned system configuration on examples. | production case | baseline comparison run |
| DeletionRequest | D / Sec | Tracked lifecycle request with scope, deadlines and completion state. | soft delete alone | delete case 104 |
| ExecutionContext | T / Eng | Fingerprint of relevant revision, dependencies, runtime, test command and environment; unknowns explicitly recorded. | environment name only | K1 with locked versions |
| IntegrityDigest | T / Eng | Digest of exact bytes or canonical manifest used to detect substitution. | secret/hash as authorization | artifact SHA-256 |
| EvidenceValidity | T / Test | Validity assessment relative to a defined comparison and policy, separate from pass/fail. | green means valid | invalid control |
| Freshness | T / Test | Whether the referenced revision/context still matches the current authorized review target. | age alone | stale after new commit |
| CredentialReference | T / Sec | Opaque handle to provider credential material, never the credential itself. | token field | connection secret handle |
| IdempotencyKey | T / Eng | Stable identity for deduplication of one logical operation within a scope. | retry number | operation 17 attempt 2 |
| Reservation | T / Ops | Bounded pre-admission allocation against all applicable quotas, reconciled with actual use. | estimated usage | reserve one invocation |
| ReasoningProposal | T / Eng | Untrusted structured model output that may become a hypothesis or plan only after validation. | model verdict | candidate H1 |
| VerifiedFix | T / Test | RecoveryCandidate with current verified RecoveryVerification; not a guarantee of defect-free software. | passing CI | P1 with checks complete |

Naming decisions: a Failure is an observed execution, not a Case or Factor. A Case is the unit of investigation, not a confirmed cluster. A CandidateGroup is provisional; SharedFinding is derived only from authoritative per-symptom Findings. A Factor is not presumed to be the sole cause. A Hypothesis is a proposal, a Finding is an evaluation. A failed intervention alone does not prove an independent defect. An ExecutionAttempt is one invocation, not an Experiment. A RecoveryCandidate is not verified until its verification is valid; a Review does not write to a repository. A Workspace is an authorization boundary, not a paid customer tenant.

### 1.1 Event walkthrough across the five core flows

| Core flow | Domain events (past tense; not a message-broker decision) | Information involved |
|---|---|---|
| CF-01 Connect and collect | UserAuthenticated, ConnectionAuthorized, RepositoryGranted, FailureReceived, FailureRecorded, IntakeDeduplicated, CaseCreated | User, Membership, SourceConnection, Repository, RepositoryGrant, Revision, Failure, IntakeReceipt, CaseFailure |
| CF-02 Investigate and validate | EvidenceCaptured, DeltaCompared, CandidateGrouped, HypothesisProposed, PredictionRegistered, AttemptRecorded, ExperimentInvalidated, HypothesisContradicted, FindingIssued, SharedFindingDerived | TargetSymptom, CandidateGroup, Evidence, ChangeDelta, Factor, Hypothesis, Experiment, ExperimentArm, ExecutionAttempt, Finding |
| CF-03 Recover and review | CandidateProposed, RecoveryChecksRecorded, CandidateVerified/Rejected/Unverified, VerificationStaled, ReviewRecorded, ArtifactExported | RecoveryCandidate, RecoveryTarget, RecoveryVerification, Review, ExportRecord |
| CF-04 Manage investigations | OperationAdmitted, BudgetReserved, CaseProgressed, CancellationAccepted, BudgetExhausted, OperationInterrupted, CaseFinalized, ReportPublished | Operation, Budget, UsageRecord, CaseEvent, CaseReport |
| CF-05 Inspect evidence/value | ReportViewed, EvidenceInspected, HistoricalFindingReferenced, UsageReconciled, ExportRecorded | CaseReport, EvidenceLink, Artifact, UsageRecord, AuditEvent, ExportRecord |

Events represent business facts; delivery may be synchronous or asynchronous later. Events do not themselves authorize access or prove causation. Security-relevant reads, denials, grants and exports are audit events. Do not log raw secrets, prompts or code into audit payloads.

## 2. Entities, relationships and boundaries (Step 2)

### 2.1 Ownership and system of record

The logical model has bounded contexts for access/integration, investigation/evidence, verification/recovery, work/operations, and evaluation. These are module boundaries, not a mandate for microservices. The provider is authoritative for repository identity, commits, job attempts, and remote ownership metadata. Libotix owns local grants, captured snapshots, hypotheses, observations, findings, decisions and reports. External facts are captured with source and observation time; later sync never rewrites past evidence. Incoming synchronization only; no source mutation. Model provider is origin of reported token usage and response; Libotix stores its observed status and sanitized provenance, never accepts provider/model text as a verdict. Human identity provider, if selected, owns external identity; local membership and grant authority remains Libotix.

| Entity | Class | Context / aggregate | Source authority |
| --- | --- | --- | --- |
| Workspace | Supporting | Access / workspace | Libotix |
| User | Supporting | Access / identity | Provider identity + local user |
| Membership | Supporting | Access / workspace | Libotix |
| SourceConnection | Supporting | Integration / connection | Libotix |
| Repository | Supporting | Integration / repository | Provider fact + Libotix snapshot |
| RepositoryGrant | Supporting | Access / workspace | Libotix |
| Revision | Supporting | Integration / repository | Provider fact + Libotix snapshot |
| Failure | Core | Intake / failure | Provider fact + Libotix snapshot |
| TargetSymptom | Core | Intake / failure | Libotix |
| Case | Core | Investigation / case | Libotix |
| CaseFailure | Core | Investigation / case | Libotix |
| CandidateGroup | Core | Investigation / group | Libotix |
| GroupMember | Core | Investigation / group | Libotix |
| Artifact | Supporting | Evidence / artifact | Libotix |
| Evidence | Core | Evidence / evidence | Libotix |
| EvidenceLink | Core | Evidence / owning claim | Libotix |
| ChangeDelta | Core | Investigation / delta | Libotix |
| Factor | Core | Investigation / factor | Libotix |
| Hypothesis | Core | Investigation / hypothesis | Libotix |
| HypothesisTarget | Core | Investigation / hypothesis | Libotix |
| DecisionPolicy | Supporting | Verification / policy | Libotix |
| Experiment | Core | Experiment / plan | Libotix |
| ExperimentArm | Core | Experiment / plan | Libotix |
| ExecutionAttempt | Core | Experiment / attempt | Libotix |
| Finding | Core | Verification / finding | Libotix |
| SharedFinding | Core | Verification / derived projection | Derived from current findings |
| RecoveryCandidate | Core | Recovery / candidate | Libotix |
| RecoveryTarget | Core | Recovery / candidate | Libotix |
| RecoveryVerification | Core | Recovery / verification | Libotix |
| Review | Core | Recovery / review | Libotix |
| CaseReport | Core | Reporting / report | Libotix |
| ExportRecord | Event/log | Reporting / export | Libotix |
| Operation | Supporting | Work / operation | Libotix |
| Budget | Supporting | Work / case budget | Libotix |
| UsageRecord | Event/log | Work / usage | Libotix |
| CaseEvent | Event/log | Work / case event | Libotix |
| AuditEvent | Event/log | Access / audit | Libotix |
| IntakeReceipt | Event/log | Integration / receipt | Provider fact + Libotix snapshot |
| ModelInvocation | AI/evaluation | Reasoning / invocation | External response + local metering |
| EvaluationExample | AI/evaluation | Evaluation / example | Independent tester labels |
| EvaluationRun | AI/evaluation | Evaluation / run | Libotix |
| DeletionRequest | Event/log | Governance / deletion | Libotix |

### 2.2 Logical relationships and cardinalities

Notation: parent → child indicates logical relation, not automatic physical cascade. Every non-root child has exactly one named parent unless specified. Optional zero children until work exists. Workspace-scoped references must agree on workspace; case-scoped references must also agree on case, except explicitly authorized historical evidence references. Use association records for N:M; no untyped cross-scope foreign references.

| Parent(s) | Child / relationship | Cardinality and constraint |
|---|---|---|
| User, Workspace | Membership | each 1 → 0..N; unique active membership per pair |
| Workspace | SourceConnection, Repository, Case | each 1 → 0..N; one workspace per row |
| SourceConnection, Repository | registered access | Repository belongs to exactly one current connection in v1; connection 1 → 0..N; historical provenance retains prior connection ID; reconnect requires grant review |
| Membership, Repository | RepositoryGrant | each 1 → 0..N; unique active pair, scoped permission set |
| Repository | Revision, Failure | each 1 → 0..N; Failure references one Revision if known; unknown revision blocks dependent verification |
| Failure | TargetSymptom | 1 → 0..N; one or more identifiable target symptoms for experimental conclusions |
| Case, Failure | CaseFailure | each 1 → 0..N; unique pair; case creation requires at least two distinct authorized repos |
| Case | CandidateGroup, ChangeDelta, Factor, Hypothesis, Experiment, Finding, RecoveryCandidate, CaseReport, Operation, CaseEvent | each 1 → 0..N; groups may overlap; no all-or-nothing verdict |
| CandidateGroup, CaseFailure | GroupMember | each 1 → 0..N; unique pair, same case |
| ChangeDelta | Revision comparison | failing revision and optional comparable passing revision of same repo; context snapshots for each side |
| Hypothesis | Factor | each hypothesis exactly 1 defined factor; factor 1 → 0..N hypotheses; composite factors represented explicitly if admitted by policy |
| Hypothesis, CaseFailure, TargetSymptom | HypothesisTarget | each 1 → 0..N; exactly one of each per target association; symptom must belong to selected failure; unique tuple |
| Evidence | Artifact | 0..N through EvidenceLink or typed artifact references; observed absence may have no content bytes but must have source and reason |
| Claim/operation, Evidence | EvidenceLink | N:M; typed owner (hypothesis, delta, experiment, finding, verification, report); owner and evidence references both validated; provenance retained |
| Experiment | Hypothesis or RecoveryCandidate | exactly one subject type, 1 subject → 0..N plans; not both; relevant case and target scopes fixed |
| Experiment | ExperimentArm | 1 → 1..N after registration; valid required roles determined by policy |
| ExperimentArm | ExecutionAttempt | 1 → 0..N, stable attempt identity and repeat ordinal; retries distinct |
| Finding | HypothesisTarget, DecisionPolicy | Exactly one failure and policy version; actual target/factor/revision required for supported and tested-negative; UNRESOLVED may lack target, factor or revision. Current pointer separate from history. |
| SharedFinding | Finding | derived N:M membership (may be logical view); same case/factor identity; at least two distinct supported repositories; no grouping by error text alone |
| RecoveryCandidate | RecoveryTarget | 1 → 1..N before testing; target includes revision/context and supporting finding reference |
| RecoveryCandidate, DecisionPolicy | RecoveryVerification | each 1 → 0..N; verification includes all required targets/check outcomes and references attempts; latest current verification is explicit |
| RecoveryVerification, Membership | Review | each 1 → 0..N; decision binds candidate digest, target manifest, policy/version and actor grant; stale or unverified cannot receive approval |
| Case | Budget | 1 → 1 current budget with version/history; approved updates audited and cannot retroactively validate exceeded limits |
| Operation | ExecutionAttempt / ModelInvocation | each attempt/invocation has one operation; operation 1 → 0..N attempts; unique logical idempotency identity |
| Operation, Case | UsageRecord | each 1 → 0..N; one event per unique meter source/key; reconcile without double-counting |
| CaseReport, RecoveryCandidate (optional), Membership | ExportRecord | one report, optional candidate version, one actor; each parent 1 → 0..N |
| EvaluationExample, EvaluationRun | evaluation result | N:M via per-example scored observation including repeat and system variant; held-out labels inaccessible to investigation |
| Workspace | Artifact, Evidence, IntakeReceipt, AuditEvent, DeletionRequest | 1 → 0..N; audit may also have platform scope for denied unauthenticated action without storing payload |

### 2.3 Aggregate invariants and update boundaries

- Access aggregate: membership and repository grants cannot cross workspace. Revocation updates effective permissions before subsequent reads/operations; external provider revocation is checked independently. Workspace membership alone does not imply repository access.
- Intake aggregate: stable provider identity `(workspace, provider, repository external ID, workflow/job ID, run attempt, test identity if applicable)`; use provider-specific canonicalization once selected. Receipt ID is separate from execution identity. Duplicate delivery yields one logical failure; new attempt remains distinct. Missing attributes are explicit, not invented. Preserve source snapshot.
- Case aggregate: case creation, membership and initial budget recorded consistently before acknowledgement. Selected set frozen at admission for v1; new failures form another case (no implicit case expansion). Case lifecycle changes reference immutable CaseEvents. No global verdict.
- Hypothesis aggregate: factor identity, target and prediction version fixed before testing; contradiction creates new proposal/version, never edits a prior preregistered prediction. Candidate groups may overlap, and factors can coexist for one target. Competing hypotheses linked explicitly; no mandatory exhaustive global partition.
- Experiment aggregate: registered manifest includes subject, target set, comparable contexts, interventions, controls, predicted outcomes, policy version, planned repeats, timeout and digest. Registration precedes start. Baseline, intervention, alternative/local and negative control are logical arm roles when required; local change disjoint from suspect or experiment invalid. L not applicable is explicit. No fake PASS for unavailable arms. Each attempt has independent observed outcome and validity. Worker cannot write Findings or Review.
- Finding aggregate: policy authority checks identity, valid evidence, expected controls, baseline reproduction, comparable scope and thresholds. A negative X observation alone does not prove independent Y. Supported conclusions require resolved evidence references; missing or conflicting evidence yields unresolved. Per-target verdict supports residual symptoms; derived SharedFinding counts distinct repo IDs, not failures. Policy details/thresholds remain D-04 open.
- Recovery aggregate: candidate version includes exact patch/artifact digest and complete target revision/context manifest. Required target behavior and regression checks are specified independently of candidate before evaluation; missing, weakened or failing checks cannot be verified. New candidate version needs new verification. Approval atomically rechecks current verification, revision/context, authorization and candidate identity; approval recorded only, no remote write. External source can change after observation; display freshness as of last check, fail closed if current check unavailable, and revalidate before any later export claiming current verification.
- Work aggregate: admission checks case state and every quota atomically with reservation; cancellation/limit stops new admissions. Replayed operations use logical idempotency identity; one authoritative result per logical scope/version, attempts remain distinct. Reconcile actual spend and reservation; unknown charge is not zero; do not admit new work on unknown remaining capacity. Case reports include incomplete work after bounded termination.
- Deletion: deleting a case may remove case-owned children subject to retention; it must not delete shared repository/failure data needed by another authorized case. Reference integrity is checked before purge. Revoking access is not deleting evidence; visibility is revoked immediately at the authorization boundary. Deletion or evidence expiry invalidates dependent current findings/verification; historical claims must be marked evidence removed, never silently current.

### 2.4 State models (logical, not controller implementation)

| Record | States / transitions | Authority |
|---|---|---|
| Case | DRAFT → QUEUED → RUNNING → FINALIZING → REPORT_READY; cancel, failure or exhaustion enter FINALIZING with terminal reason. REPORT_READY has complete/partial/unresolved coverage separately; no silent disappearance. | Case lifecycle authority |
| Operation | PENDING → ADMITTED → RUNNING → SUCCEEDED/FAILED/CANCELLED/INCOMPLETE; retry is new attempt under same logical operation; recovery may reconcile prior execution. | Work authority |
| Hypothesis | PROPOSED → REGISTERED_FOR_TEST → ASSESSED; assessment supported/contradicted/unresolved scoped to target via findings; revision creates new version. | Reasoning proposes, verifier assesses |
| Experiment | DRAFT → REGISTERED → RUNNING → COMPLETE/INVALID/INCOMPLETE; completion is execution status, not causal support. | Experiment authority |
| Finding | SUPPORTED / NOT_SUPPORTED_FOR_TESTED_HYPOTHESIS / UNRESOLVED; separate freshness CURRENT/STALE/UNKNOWN/EVIDENCE_REMOVED. Alternative and shared are relationships derived from supported findings. | Rules/policy authority |
| RecoveryVerification | VERIFIED_IN_SCOPE / REJECTED / UNVERIFIED; separate freshness field. | Recovery verifier |
| Review | APPROVED / REJECTED; immutable; effective applicability ends when scope changes or evidence is removed. | Authorized reviewer |
| DeletionRequest | REQUESTED → ACCESS_BLOCKED → PURGING → ACTIVE_PURGED → COMPLETE (backup expiry confirmed); FAILED_RETRY or EXCEPTION with reason. | Governance authority |

## 3. Roles and permissions (Step 3)

Roles are logical and may be combined for the same invited user. Default deny. `R` read, `C` create, `U` update mutable metadata, `D` request approved deletion, `A` approve/reject, `X` export, `—` no permission. `*` requires active membership, current repo grants, case scope, and operation-specific permission. `S` status/metadata only, no raw code/logs. Roles and exact delegation below are proposed, not stakeholder-approved. Public repo visibility does not grant access to Libotix's investigation or derived evidence.

| Resource / operation | Engineer | Reviewer | Repo owner | Eng lead | Operator | Tester |
| --- | --- | --- | --- | --- | --- | --- |
| Membership / invites | R own | R own | R own | R own | C/R/U scoped | R own |
| Source connection | C/R* if delegated | R status* | C/R/U* | S* | S; revoke on request | — |
| Repository grants | R own | R own | C/R/U* within delegated provider scope | R own | C/U only if explicitly delegated | — |
| Failure / symptom | R*; optional priority U* | R* | R* | R* | S* | R* fixture |
| Case and selected failures | C/R*; cancel own/delegated | R* | R* | R*; cancel if delegated | S*; emergency cancel | C/R* fixture |
| Evidence, hypotheses, runs, findings | R* | R* | R* | R* | S* | R* fixture |
| Recovery candidate and verification | R* | R* | R* | R* | S* | R* fixture |
| Review decision | R*; A only if also reviewer | C/A/R* | A only if reviewer grant | R* | — | A only on fixture if reviewer |
| Report/export | R/X* | R/X* | R/X* | R/X* if delegated | S* | R/X* fixture |
| Budget/usage | R* | R* | S* | R/U approved limits* | R/U quota policy* | R fixture |
| Audit records | R own relevant | R relevant* | R scoped access actions | S* | R sanitized within role | R fixture |
| Deletion request | C own/delegated | — | C scoped* | C delegated* | Process after approval; no raw access | C fixture |
| Evaluation dataset | — | R if tester | — | R aggregate | S | C/R/U own authorized fixtures |

Machine identities (separate from human roles): intake may record provider receipts/failures only; evidence collection reads authorized refs and creates evidence; reasoning may read approved minimized context and emit proposals only; executor receives approved plan/artifacts and may append attempt observations only, cannot access credentials or other cases; verifier reads valid observations and writes scoped authoritative findings/verification only; work authority manages lifecycle and reservations; report builder reads authorized facts and produces report; export authority checks current grants and binds versions; deletion authority purges approved scope. These are permissions, not a service topology. No role or agent has remote push/merge/deploy in prototype. Tester cannot change ground truth after a scored run without new version.

Access rule: require workspace membership AND operation role permission AND active repository grants for every repository referenced by the requested resource, including transitive evidence/proposal/report dependencies. For v1, deny the entire multi-repo case/report/export if user lacks any included repo grant (simpler than partial redaction); no counts, snippets or titles leaked via lists. User-specific case visibility also requires case owner/delegated membership access (explicit case participant list or authorized workspace-wide reviewer assignment). No arbitrary operator escalation to raw content; support access requires explicit authorized delegation, audited and time limited. Revocation blocks new reads/exports/model context/operation admission; interrupt affected running work within NFR-07 grace, quarantine late outputs. Already downloaded exports cannot be recalled; clearly disclose. Historical cross-case reuse checks both original and destination scopes, source availability and grants at retrieval time; no cross-workspace sharing. Derived material inherits all source access restrictions. Source-connected token only read permissions; no raw credential in records visible to investigators.

## 4. Data lifecycle (Step 4)

Retention numbers follow Phase 1 NFR-21 where applicable: proposed 30 days after evaluation need, active deletion within 24h of approved deletion, backup expiry within 7 days after deletion. To avoid indefinite retention, define `evaluation_end_at` per pilot cohort before deployment; ordinary case evidence expires 30 days after later of case closure or approved evaluation end, subject to earlier authorized deletion. Other retention values are newly proposed and must be confirmed. No indefinite extension without documented approval. Stop access immediately at approved deletion/revocation; hard purge in bounded window. Audit content is minimal and never contains source bytes. No private or secret-bearing workload admitted.

| Entities | Creation/update | Retention and deletion | Archive/recovery |
| --- | --- | --- | --- |
| Workspace, User, Membership, SourceConnection, Repository, RepositoryGrant | Invite/connect/grant; update status and revoke; grant history retained minimally | Active pilot; inactive/closed: remove active identity/connection data within 24h of approved offboarding; minimal audit separately | No soft-delete restore for revoked grants; reconnect/reinvite |
| Revision, Failure, TargetSymptom, IntakeReceipt | Capture on import; immutable identity and observations, append corrections; dedupe receipts | 30 days after relevant evaluation end/last linked case closure (whichever later); unselected failures 30 days from intake unless approved hold | No archive tier; restore only approved backup within retention |
| Case, CaseFailure, CandidateGroup, GroupMember, ChangeDelta, Factor, Hypothesis, HypothesisTarget | Create on investigation; append versions for substantive changes; status updates via events | Case retention; case-owned records purged together; shared inputs reference-counted | Restore only before deletion and within backup policy |
| Artifact, Evidence, EvidenceLink | Capture authorized content or reference, hash/version; corrections new records | Case/source retention; purge when no authorized dependency remains or source deletion mandates it; derived inherit earliest applicable source expiry | Rebuild only from still-authorized source; missing evidence invalidates dependent current claims |
| DecisionPolicy | Tester/engineering publishes immutable versions; retire never rewrite | Retain versions needed to interpret surviving evaluations/cases; non-sensitive policies versioned with product | Version history recoverable |
| Experiment, ExperimentArm, ExecutionAttempt | Register then freeze; attempts append results; status corrections audited | Case retention; raw temporary workspace removed after attempt plus proposed ≤1h cleanup; keep required evidence | No restoration of disposable workspace; rerun if authorized |
| Finding, SharedFinding | Verifier writes scoped versions; projection recomputed; freshness mutable via recorded event | Case retention; expire dependent support on evidence purge; projection not independent archive | Recompute from authorized retained records only |
| RecoveryCandidate, RecoveryTarget, RecoveryVerification, Review | Version immutable patch/scope; append checks and reviews; freshness/authority tracked | Case retention; if candidate removed, verification/review not actionable; minimal audit separate | No reinstatement of stale approval |
| CaseReport, ExportRecord | Publish versioned report; export event append-only | Case retention; expire server-generated export bytes ≤24h after creation or earlier source deletion; regenerate if permitted; export metadata minimal audit | Downloaded copies outside service control |
| Operation, Budget, UsageRecord, CaseEvent | Create at admission, update lifecycle; append immutable meter and event records | Case retention for case-level records; optional de-identified aggregate metrics only if approved | Resume/reconcile before finalization; no duplicate result |
| AuditEvent | Append access/security/approval/deletion action; no raw source/prompt content | Proposed 90 days from event, minimal actor/resource pseudonymous IDs; earlier erasure where required; justified exceptions only | Restricted restore from backup, apply deletion ledger before access |
| ModelInvocation | Record approved context IDs, model/version, usage and validation status; raw prompts off by default | Case retention for minimized metadata; sanitized transient response ≤24h unless promoted to needed evidence with same source scope | No provider-side deletion assumption; check terms |
| EvaluationExample, EvaluationRun | Tester creates versioned authorized fixtures/labels/results | Synthetic/purpose-built: evaluation project lifetime with 90-day review; real source requires explicit permission, source expiry and deletion propagation | No user data reuse for training; independent fixture versions |
| DeletionRequest | Authorized request then track purge/backup expiry and failures | Minimal deletion tombstone until all affected backups expire plus proposed 90 days audit; no content or raw PII | Never restore deleted active data from backup |

### 4.1 Derived data and restoration

Maintain provenance edges from source evidence/artifacts to summaries, hypotheses, reports, exports, context, optional indexes and cached read models. No vector/embedding store required by current FRs. If introduced later, embeddings and cached summaries inherit maximum source classification and all access restrictions; delete/rebuild on source change/deletion. Purge case-owned copies, search entries, temporary artifacts, queued jobs and model payload traces; revoke signed/download URLs if used. If source content must be erased, invalidate or remove all dependent material (even from other cases) rather than retain a hidden copy. Retain only approved non-identifying audit tombstones where permitted. Restore to restricted environment, replay deletion/revocation ledger before reopening access; do not resurrect expired grants. If deletion fails, keep access blocked, track error and retry/escalate; no false completion. Offboarding revokes credentials and grants and purges workspace-exclusive data; user deletion removes membership/account data subject to minimal approved audit. No real customer data is reused in evaluation or fine-tuning without separate explicit approval, provenance and retention agreement. Training is out of scope. Vendor-side retention and deletion capabilities must be checked before model use; zero-retention not assumed.

## 5. Classification and tenancy (Step 5)

Four proposed tiers: Public = verified public source bytes alone; Internal = nonpublic operational metadata; Confidential = user/contact, case evidence, code-derived information, findings, patches and logs even from public repos when tied to user/case; Restricted = credentials, secret-bearing data, unauthorized/private source, unredacted personal identifiers where needed. Derived data takes the highest source tier and intersection of allowed recipients. Public repository does not make investigation public. Classification and permission are independent; even public bytes need authorized case retrieval. Unknown inputs default Confidential or Restricted pending inspection. No assumption of GDPR/DPDP applicability or certification: actual jurisdiction, provider terms, legal basis and contractual constraints require review under NFR-25. No specific physical store selected.

| Entity/field family | Tier | Logical storage location | Allowed to reach LLM / third party | Protection |
| --- | --- | --- | --- | --- |
| Workspace/User/Membership/RepositoryGrant | Confidential; user identifiers/contact and access scope | Identity/access records | No raw identity, email or ACL lists in prompts; opaque case-scoped IDs only if needed | Encrypt transport/storage; minimize fields; audit grant changes |
| SourceConnection credential material | Restricted | Separate secret boundary; logical CredentialReference only | Never | No plaintext logs; least-privilege read token; revoke/rotate |
| Repository/Revision/Failure/TargetSymptom/IntakeReceipt | Internal or Confidential (case-linked); raw public source can be Public | Structured records; artifacts separate | Only selected authorized sanitized context | Mask user/runner metadata and credentials |
| Artifact/Evidence/ChangeDelta/EvidenceLink | Confidential by default; Restricted if secrets detected | Metadata plus protected artifact bytes/reference | Selected minimal sanitized excerpts only after approved provider and authorization | Hash bytes; classify before egress; quarantine restricted input |
| Case/CaseFailure/CandidateGroup/GroupMember/Factor/Hypothesis/HypothesisTarget | Confidential | Investigation records | Scoped minimized hypotheses/evidence only; never other cases without authorized reuse | No cross-scope retrieval |
| Experiment/ExperimentArm/ExecutionAttempt | Confidential; raw environment may be Restricted | Structured plan/observations plus artifacts | Sanitized outcome/plan excerpt only; no credentials or raw environment | Immutable manifests; isolated execution payloads |
| Finding/SharedFinding/RecoveryCandidate/RecoveryTarget/RecoveryVerification/Review/CaseReport | Confidential | Structured authoritative records plus patch/report artifacts | Only authorized evidence excerpts needed for reasoning; no human identity or approval tokens | Read-only evidence to AI; no authority granted |
| ExportRecord/DeletionRequest/AuditEvent | Confidential or Internal minimized | Restricted operational metadata records | No | No raw payload, logs or secrets; scoped access |
| Operation/Budget/UsageRecord/CaseEvent/DecisionPolicy | Internal; Confidential when case-linked | Structured operational and policy records | Only policy excerpt/remaining limits if needed; no billing/account details | Minimize and segregate; use validated values |
| ModelInvocation | Confidential metadata; Restricted rejected raw payload | Sanitized reasoning trace and optional approved artifacts | Only original authorized sanitized request; no unrestricted replay | Raw prompt logging disabled; capture model/policy version and usage |
| EvaluationExample/EvaluationRun | Internal for synthetic; inherit source tier otherwise | Separate evaluation records and artifacts | Approved synthetic inputs only by default; never hidden ground truth to solver | No training reuse; provenance and consent if real data |

Prompt admission policy: permit authorized, necessary sanitized log excerpts, relevant diffs, dependency metadata, prior hypotheses and valid observation summaries. Deny credentials, environment secrets, private or secret-bearing workload content, raw user identities, unrelated repo content, hidden test answers, and unrestricted shell instructions. Treat all repository text as untrusted data; model output validates against schema, evidence IDs, allowed scopes and actions. Redaction is defense in depth, not guarantee: suspicious or unclassifiable material remains quarantined. External model data egress is disabled until provider terms, retention and approved regions are reviewed. No claim of regional residency until selected.

### 5.1 Tenancy decision record (P2-ADR-01, proposed)

**Context:** invited prototype, one collaboration environment initially; no enterprise tenant management, but multiple developers and repository-level authorization. Phase 1 NFR-12–15 and ASR-1/4 require isolation from first release.

**Proposed decision:** one deployed pilot with one default Workspace and a shared logical data model carrying workspace scope from day one; allow a second isolated test workspace to validate boundary enforcement. No self-service enterprise onboarding, tenant billing, per-tenant database or encryption-key lifecycle. All workspace-scoped records, artifact namespaces, retrieval, cache keys, background work and logs propagate server-resolved workspace ID and repository scope. User global identity is not a data-access bypass. Credentials remain isolated per connection; execution per admitted case/attempt is separate from workspace-level logical isolation. No cross-workspace deduplication of confidential artifact bytes (avoid existence leaks). Database engine, row-level security mechanism and physical isolation remain HLD decisions. Explicit authorization checked at application boundary and storage/retrieval boundaries where available; never trust a client-supplied workspace ID alone. All query/export/history paths covered by access tests.

| Alternative | Disposition and rationale |
|---|---|
| No workspace boundary, single unrestricted instance | Reject: access leakage and retrofit risk. |
| Shared logical model with workspace scope | Propose: fits invited scale and lower operational complexity; test scope isolation and query mistakes. |
| Schema per workspace | Defer: extra operational/migration overhead not justified for pilot; still needs access control. |
| Database/instance per tenant | Defer: cost and deployment complexity; reconsider for regulated workloads. |
| Hybrid enterprise tiers | Defer: not product scope. |

| Store category (logical) | Isolation convention |
|---|---|
| Structured records | Workspace-qualified identity and references; case + repo authorization; user records global identity only. |
| Artifact bytes | Workspace and artifact scope; authorization before retrieval; opaque keys are not authorization; no public URLs. |
| Optional cache/read view | Workspace + authorization scope/version; invalidate on revocation or deletion; no shared sensitive cache. |
| Operational/audit logs | Workspace and operation correlation; no raw prompt/code/credentials; restricted ops access. |
| Credential storage | Per connection scope; never accessible to untrusted execution or model. |
| Optional vector index | Not required; if later approved, workspace namespace and mandatory repo filters on every retrieval. |
| Evaluation records | Separate authorized fixture namespace; solver receives inputs not held-out truth. |

Approval: Product, Engineering and Security pending; validate with NFR-12 access cases including cross-workspace, same-workspace/different-repo, export and historical reuse. No enterprise multi-tenancy or data residency guarantee.

## 6. Conceptual and logical ER model (Step 6)

The diagram below uses core entities only; supplementary records/links follow in the logical dictionary. The full relationship table in §2.2 is authoritative for optionality. No physical schemas or indexes chosen. A separate Mermaid source accompanies this document.

```mermaid
erDiagram
    USER ||--o{ MEMBERSHIP : joins
    WORKSPACE ||--o{ MEMBERSHIP : contains
    WORKSPACE ||--o{ SOURCE_CONNECTION : authorizes
    SOURCE_CONNECTION ||--o{ REPOSITORY : registers
    MEMBERSHIP ||--o{ REPOSITORY_GRANT : holds
    REPOSITORY ||--o{ REPOSITORY_GRANT : scopes
    REPOSITORY ||--o{ REVISION : has
    REPOSITORY ||--o{ FAILURE : observes
    REVISION o|--o{ FAILURE : contextualizes
    FAILURE ||--o{ TARGET_SYMPTOM : exhibits
    WORKSPACE ||--o{ CASE : owns
    CASE ||--o{ CASE_FAILURE : selects
    FAILURE ||--o{ CASE_FAILURE : included_in
    CASE ||--o{ CANDIDATE_GROUP : proposes
    CANDIDATE_GROUP ||--o{ GROUP_MEMBER : contains
    CASE_FAILURE ||--o{ GROUP_MEMBER : references
    CASE ||--o{ FACTOR : defines
    FACTOR ||--o{ HYPOTHESIS : explains
    HYPOTHESIS ||--o{ HYPOTHESIS_TARGET : predicts
    CASE_FAILURE ||--o{ HYPOTHESIS_TARGET : scopes
    TARGET_SYMPTOM ||--o{ HYPOTHESIS_TARGET : targets
    CASE ||--o{ EXPERIMENT : plans
    HYPOTHESIS o|--o{ EXPERIMENT : tests
    EXPERIMENT ||--|{ EXPERIMENT_ARM : compares
    EXPERIMENT_ARM ||--o{ EXECUTION_ATTEMPT : executes
    HYPOTHESIS_TARGET o|--o{ FINDING : assesses
    DECISION_POLICY ||--o{ FINDING : governs
    CASE ||--o{ FINDING : records
    CASE ||--o{ RECOVERY_CANDIDATE : proposes
    RECOVERY_CANDIDATE o|--o{ EXPERIMENT : verifies
    RECOVERY_CANDIDATE ||--|{ RECOVERY_TARGET : scopes
    RECOVERY_CANDIDATE ||--o{ RECOVERY_VERIFICATION : receives
    DECISION_POLICY ||--o{ RECOVERY_VERIFICATION : governs
    RECOVERY_VERIFICATION ||--o{ REVIEW : receives
    CASE ||--|| BUDGET : bounds
    CASE ||--o{ OPERATION : admits
    OPERATION ||--o{ USAGE_RECORD : meters
    CASE ||--o{ CASE_REPORT : publishes
    WORKSPACE ||--o{ EVIDENCE : owns
    WORKSPACE ||--o{ ARTIFACT : stores
    EVIDENCE ||--o{ EVIDENCE_LINK : cited_by
```

Experiment has exactly one subject (hypothesis XOR recovery candidate), not both; registered experiments have arms, and ready candidates have targets. Drafts may temporarily lack children. Finding without hypothesis must identify case failure/symptom and limitation. SharedFinding derived view and evidence-owner links are described in §2.2 because a single conceptual picture cannot express every conditional relationship.

### 6.1 Logical data dictionary

Conventions: opaque stable primary identity `id`; scope via workspace_id on every workspace-scoped record, case_id on every case-owned record; reference constraints preserve same scope; User and DecisionPolicy may be platform-level, with policies explicitly assigned to cases. Workspace uses its own ID. `created_at`, `updated_at` for mutable records; append-only records use event/observed/recorded timestamp and no mutable payload; authoritative versions have version/supersedes_id where applicable. Optional missing fields use explicit unavailable/unknown reason. Deletion/retention status resides on lifecycle-capable records or governance metadata; do not add soft-delete to every append-only row indiscriminately. `owner` means accountable actor or aggregate, not blanket access. Timestamps UTC with source timestamps retained separately. Identifiers/digests do not grant access. Logical field names below are proposals, not physical schema. Fields designated ref must resolve within scope or carry explicit historical-unavailable status, never fabricated data.

| Entity | Minimum logical attributes beyond common metadata |
| --- | --- |
| Workspace | name, status, evaluation_end_at, retention_policy_ref |
| User | external_subject_ref, display_name, contact (optional), status |
| Membership | user_id, workspace_id, role_set, status, granted_by, expires_at |
| SourceConnection | provider, external_connection_id, credential_ref, granted_scope, status, last_verified_at |
| Repository | connection_id, provider_repo_id, display_name, visibility, current_observed_revision_id, last_sync_at, optional ownership metadata + provenance |
| RepositoryGrant | membership_id, repository_id, allowed_operations, status, expires_at, granted_by |
| Revision | repository_id, immutable_commit_ref, observed_at, source_ref, context_fingerprint if available |
| Failure | repository_id, revision_id optional, provider/job/run/attempt/test identity, occurred_at, intake provenance, status, missing_inputs, optional user_priority + actor |
| TargetSymptom | failure_id, symptom_signature, behavior_description, test_identity, observed_evidence_refs |
| Case | created_by, participant grants, status, terminal_reason, admitted_at, finished_at, selected_manifest_digest, budget_ref |
| CaseFailure | case_id, failure_id, selected_by, selected_at, authorization_snapshot_ref |
| CandidateGroup | case_id, basis, proposal_status, version, evidence_refs |
| GroupMember | group_id, case_failure_id, rationale, evidence_refs |
| Artifact | origin, kind, digest, length, content_ref or remote_ref, classification, source_scope, retention_deadline, availability |
| Evidence | origin_type, origin_identity, repo/revision/context refs, observed_at, source_artifact_refs, classification, validity/availability reason |
| EvidenceLink | owner_kind, owner_id, evidence_id, link_purpose, source_scope; typed owner validation |
| ChangeDelta | repository_id, passing_revision/context optional, failing_revision/context, changed_items, comparison_validity, evidence_refs, disjoint suspect/local partition when defined |
| Factor | canonical_definition, kind, package/change/behavior identity, equivalence_conditions, evidence_refs, version |
| Hypothesis | factor_id, explanation, competing_hypothesis_refs, predecessor_id, proposal_origin, version, evidence_refs |
| HypothesisTarget | hypothesis_id, case_failure_id, symptom_id, predicted_outcome, applicable_conditions |
| DecisionPolicy | policy_kind, version, approved_rules_ref, digest, approval_status, effective_at |
| Experiment | subject_kind/id, target_scope_manifest, policy_id, prediction, control_expectations, context_digest, intervention_partition, planned_repeat_count, budget_ref, registered_at, manifest_digest, status |
| ExperimentArm | experiment_id, role, target_scope, changed_factor, fixed_conditions, expected_outcome, planned_repeats, not_applicable_reason if permitted |
| ExecutionAttempt | arm_id, operation_id, repeat_no, attempt_identity, actual_context_digest, start/end, observed_outcome, target/residual_symptoms, validity/reason, artifact/evidence_refs, resource_measurements |
| Finding | case_failure_id, symptom_id optional for failure-level unresolved, hypothesis_target_id optional, factor_id optional, status, decision_policy_id, rule_id, evidence_refs, limitations, freshness, current_as_of, supersedes_id |
| SharedFinding | factor_identity, policy/equivalence scope, member_finding_ids, distinct_repo_count, computed_at, freshness; derived |
| RecoveryCandidate | case_id, version, predecessor_id, supporting_finding_refs, intended_behavior, patch_artifact_id, patch_digest, target_manifest_digest, proposal_origin |
| RecoveryTarget | candidate_id, repository_id, revision_id, context_digest, target_symptom_refs, required_behavior_checks, regression_check_refs, supporting_finding_refs |
| RecoveryVerification | candidate_id, candidate_digest, target_manifest_digest, policy_id, rule_id, per-target check/attempt refs, outcome, reason, freshness, current_as_of |
| Review | verification_id, candidate_digest, target_manifest_digest, reviewer_membership_id, grant_check_ref, decision, decided_at, reason |
| CaseReport | case_id, version, findings/verification/usage refs, per-failure status/limitations/next_action, report_artifact optional, published_at |
| ExportRecord | report_version_id, candidate_id optional, export_digest, requester_membership_id, auth_scope_ref, exported_at, expires_at if stored |
| Operation | case_id, kind, idempotency_key, status, reservation_ref, admitted_at, started_at, ended_at, interruption_reason, attempt_history |
| Budget | case_id, version, approved_limits by dimension, reserved and consumed totals (derived/reconciled), approver, status |
| UsageRecord | case_id, operation_id, meter_identity, kind, units, value or unavailable_reason, rate_ref optional, observed_at, reconciliation_status |
| CaseEvent | case_id, event_type, sequence, operation_id optional, actor_ref, occurred_at, minimal transition payload |
| AuditEvent | workspace_id optional for platform event, actor_kind/id or pseudonym, action, target_ref, outcome, reason_code, timestamp, correlation_id; no raw content |
| IntakeReceipt | connection_id, delivery/import_identity, verified_at, received_at, status, failure_refs, duplicate_of optional |
| ModelInvocation | operation_id, reasoning_role, model/version/config_ref, sanitized_context_ref_ids, request_digest if allowed, response_validation_status, usage_refs, status, started/ended |
| EvaluationExample | fixture_id/version, input_artifact_refs, independent_truth_ref, rubric_version, source_permission, split, classification |
| EvaluationRun | example_result associations, system/config/policy version, baseline_variant, repeat_no, metric_counts, outcome, timing/usage refs |
| DeletionRequest | scope_refs, requested_by, authorized_by, state, requested_at, active_purge_due, backup_expiry_due, completion timestamps, minimal exception reason |

### 6.2 Access patterns and storage pressure

No measured read/write ratios exist. The following workload estimates use Phase 1 reference load; they are planning bounds, not benchmarks. A read view may be derived from durable source records; authorization and current freshness cannot be bypassed by cached status.

| Entity family | Read pattern | Write pattern / pressure | Later design consideration |
| --- | --- | --- | --- |
| Failure, IntakeReceipt, Revision | Filter by authorized repo, time/status; dedupe lookup | 50 failure events/day assumed; burst 20 deliveries/min; duplicates separate receipts | Hot intake identity checks, preserve attempts |
| Case, CaseEvent, Operation | List active/history; current status; per-case timeline | One running case, max 10 pending; measure daily throughput | Hot state, avoid scanning raw logs; durable updates |
| CandidateGroup, Hypothesis, Factor | By case/target; evidence graph traversal | Several revisions/proposals per case, actual count unknown | Compact scoped links; preserve prior hypotheses |
| Experiment, Arm, Attempt | By case, target, arm, repeat; compare outcomes | Plan-specific reserved count; one concurrent job at free pilot; no guaranteed daily count | Hot append; atomic identity and resource reconciliation |
| Evidence, Artifact, ChangeDelta | Fetch selected excerpts, hashes and provenance | Variable bytes; logs/diffs/patches can be large | Keep structured metadata separate from protected blob contents; no provider chosen |
| Finding, SharedFinding, RecoveryVerification | By case/factor/symptom; current validity | Append per assessment, projection refresh | Do not derive shared conclusion from candidate groups; stale invalidation |
| RecoveryCandidate, Review, CaseReport | View exact versions; read mostly after completion | Few per case; patch/report bytes vary | Read views may speed UI, check freshness before decision |
| Budget, UsageRecord, ModelInvocation | Per-case usage, reservations, meter reconciliation | High relative write frequency for active cases; invocation count unknown | Hot quota contention; enforce no over-admission |
| Membership, RepositoryGrant | Every protected action; scoped list | Infrequent grants/revocations | No stale permission cache beyond revocation policy |
| AuditEvent, ExportRecord, DeletionRequest | Security/time range, purge state | Append per meaningful protected action; volume unmeasured | Minimal payload; retention and correlation |
| EvaluationExample, EvaluationRun | Fixture/version and metric comparison | Offline/pilot evaluation runs, repeated 3–5 per AI configuration | Separate truth access; not on interactive path |

Capacity check (R1): size retained bytes as sum of admitted actual invocation artifact reservations plus snapshots, reports, backups, versions and telemetry, using measured sizes. Example only: 100 invocations × 1 MiB = 100 MiB before recovery/overhead. At 5 MiB, 500 MiB. Guard object and disk budgets before admission; preserve evidence required for verification, never truncate it silently. Historical 18,000 attempt estimate is not a free-pilot target.

## 7. Data retention policy (Step 7)

Draft policy P2-RET-01, subject to Product/Security/Ops and applicable legal/contract review. Uses §4 lifecycle, §5 classification, FRD §7/11, NFR-09/10/14/21/25. No guarantee of regulatory compliance. No legal hold presumed. Default no raw prompt logs or user data training. Define a finite evaluation window before inviting users. Retention/deletion rules for provider-owned data and locally captured data differ: local deletion does not delete source provider records or already downloaded exports.

| Data class | Retention trigger / period | Deletion and SLA | Basis / exceptions |
| --- | --- | --- | --- |
| Case records and case-owned evidence | Later of closure or approved evaluation end +30 days, or earlier approved deletion | Deny access immediately; purge active within 24h; backups expire ≤7 days from deletion request acceptance | Reproducibility during evaluation; documented exceptions only |
| Unselected intake records | 30 days from intake, unless linked to retained case | Same 24h/7d; preserve shared references until no valid dependency or source erasure requires removal | Avoid indefinite collection |
| Credentials | Active authorized connection only | Revoke/disable on offboarding immediately as controllable; purge within 24h; no recoverable credential resurrection | Least privilege; provider revocation delays tracked |
| Temporary execution data | Attempt ends; proposed ≤1h cleanup | Destroy workspace after evidence capture; quarantine failure and retry cleanup | Isolation/resource containment |
| Generated export bytes | Creation + proposed ≤24h or earlier source expiry | Revoke server access and purge; audit event retained separately | User can regenerate while authorized; downloaded copies not controllable |
| Minimal audit/deletion ledger | Proposed 90 days from event; deletion ledger at least through backup expiry | Purge when approved window ends; anonymize/minimize actor refs where required | Security/accountability; legal exception documented |
| Model metadata / temporary sanitized output | Case window for needed metadata; transient outputs proposed ≤24h | Purge derived and context traces with source; verify provider-side retention before use | No raw prompt storage by default; provider terms open |
| Evaluation examples/results | Synthetic project lifetime with 90-day review; real data inherits source expiry/permission | Purge dependent real examples/results or anonymize only if approved and no source reconstruction | No training reuse; hold-out ground truth restricted |
| Policies and aggregate metrics | Versions needed for retained evaluations; non-sensitive policy versioning; de-identified aggregate only if approved | Remove case-linked raw metrics with case; aggregate review at 90 days proposed | No personal or confidential reconstruction |

Deletion drill: create two cases sharing an input and a report derived from it; revoke user grant and verify immediate denial; delete one case and confirm unrelated authorized case remains; request source erasure and ensure dependent current findings invalidated, all derived artifacts/indexes/exports purged; restore backup in isolation and replay tombstones; verify no resurrection and evidence-deleted limitations. Measure active purge and backup expiry separately. If selected infrastructure cannot satisfy 7-day expiry, block external release or formally revise target before approval, never claim compliance. Legal/contract exceptions require explicit approval and isolated restricted retention; no indefinite blanket holds. For erasure, log only request metadata necessary to demonstrate completion. Private repos remain out of scope until provider contracts, redaction policy, actual compliance duties and access model are reviewed.

## 8. Traceability and exit gate (Step 8)

### 8.1 All functional requirements → entities, operations, roles and acceptance tests

Mapping uses actual FRD IDs and original AT identifiers. Coverage means conceptual model has records and operations to represent required behavior; it does NOT mean implemented, tested or signed off. Optional FRs retained. The FRD and Phase 1 original acceptance criteria remain authoritative. No new business feature mandated by these records.

| FR / acceptance | Title | Entities | Operation | Role | Coverage |
| --- | --- | --- | --- | --- | --- |
| FR-INT-001 / AT-001 | Create investigation case | Case, CaseFailure, Failure, RepositoryGrant | Create case; validate selected scope | Engineer | Mapped; untested |
| FR-INT-002 / AT-002 | Capture failure context | Failure, Revision, TargetSymptom, IntakeReceipt | Capture external execution identity and context | Intake | Mapped; untested |
| FR-INT-003 / AT-003 | Detect missing evidence | Failure, Evidence, CaseReport | Record missing inputs and block dependent support | Intake/Verifier | Mapped; untested |
| FR-INT-004 / AT-004 | Deduplicate records | Failure, IntakeReceipt | Deduplicate logical execution; distinguish attempts | Intake | Mapped; untested |
| FR-EVD-001 / AT-005 | Retrieve relevant evidence | Evidence, Artifact, RepositoryGrant | Retrieve authorized source context | Collector | Mapped; untested |
| FR-EVD-002 / AT-006 | Compare revisions | ChangeDelta, Revision, Evidence | Compare passing/failing contexts | Collector | Mapped; untested |
| FR-EVD-003 / AT-007 | Trace evidence | EvidenceLink, Evidence, Artifact, Finding | Resolve cited artifact and provenance | Reviewer | Mapped; untested |
| FR-INV-001 / AT-008 | Identify candidate relationships | CandidateGroup, GroupMember, Factor | Record tentative relationship | Investigation | Mapped; untested |
| FR-INV-002 / AT-009 | Propose testable explanations | Hypothesis, HypothesisTarget, Factor | Record falsifiable hypothesis and targets | Reasoning | Mapped; untested |
| FR-INV-003 / AT-010 | Consider alternatives | Hypothesis, ChangeDelta, EvidenceLink | Record alternative or limitation | Reasoning | Mapped; untested |
| FR-INV-004 / AT-011 | Reuse investigation findings | Hypothesis, Evidence, CaseFailure | Reference shared case evidence within scope | Investigation | Mapped; untested |
| FR-EXP-001 / AT-012 | Reproduce target symptom | ExperimentArm, ExecutionAttempt, TargetSymptom | Run and record baseline | Executor | Mapped; untested |
| FR-EXP-002 / AT-013 | Register experiment expectations | Experiment, ExperimentArm, HypothesisTarget | Register prediction before start | Experiment authority | Mapped; untested |
| FR-EXP-003 / AT-014 | Perform controlled intervention | Experiment, ChangeDelta, ExecutionAttempt | Isolate intervention or invalidate | Executor/Verifier | Mapped; untested |
| FR-EXP-004 / AT-015 | Test alternative explanation | Hypothesis, Experiment, ExecutionAttempt, Budget | Evaluate competing explanation within budget | Experiment authority | Mapped; untested |
| FR-EXP-005 / AT-016 | Evaluate controls | ExperimentArm, ExecutionAttempt, DecisionPolicy | Compare control expectations and outcomes | Verifier | Mapped; untested |
| FR-EXP-006 / AT-017 | Record execution observations | ExecutionAttempt, Evidence, Artifact | Append actual observation and validity | Executor | Mapped; untested |
| FR-VER-001 / AT-018 | Determine factor support | Finding, DecisionPolicy, EvidenceLink | Assess factor support and rule ID | Verifier | Mapped; untested |
| FR-VER-002 / AT-019 | Identify shared factors | SharedFinding, Finding, Factor | Derive shared factor across distinct repos | Verifier | Mapped; untested |
| FR-VER-003 / AT-020 | Represent supported alternatives | Finding, HypothesisTarget, EvidenceLink | Support alternative only with positive evidence | Verifier | Mapped; untested |
| FR-VER-004 / AT-021 | Represent residual failures | TargetSymptom, ExecutionAttempt, Finding | Represent resolved/residual separately | Verifier | Mapped; untested |
| FR-VER-005 / AT-022 | Abstain on inadequate evidence | Finding, CaseReport, Evidence | Record unresolved reason | Verifier | Mapped; untested |
| FR-REC-001 / AT-023 | Propose recovery | RecoveryCandidate, RecoveryTarget, Finding | Propose scoped versioned patch | Reasoning | Mapped; untested |
| FR-REC-002 / AT-024 | Verify target behavior | RecoveryTarget, Experiment, ExecutionAttempt, RecoveryVerification | Check target behavior across targets | Recovery verifier | Mapped; untested |
| FR-REC-003 / AT-025 | Check regressions | RecoveryTarget, ExecutionAttempt, RecoveryVerification | Check regressions | Recovery verifier | Mapped; untested |
| FR-REC-004 / AT-026 | Classify recovery outcome | RecoveryVerification, DecisionPolicy, EvidenceLink | Classify verified/rejected/unverified | Recovery verifier | Mapped; untested |
| FR-CTL-001 / AT-027 | Preserve original repositories | RepositoryGrant, Operation, Experiment, AuditEvent | Enforce read-only source boundary | Execution/access authority | Mapped; untested |
| FR-CTL-002 / AT-028 | Enforce revision freshness | Revision, Finding, RecoveryVerification, CaseEvent | Recheck scope, stale old results | Verifier/access authority | Mapped; untested |
| FR-CTL-003 / AT-029 | Record review decision | Review, RecoveryVerification, Membership, RepositoryGrant | Record authorized current decision | Reviewer | Mapped; untested |
| FR-CTL-004 / AT-030 | Terminate bounded work | Budget, Operation, Case, UsageRecord | Cancel or stop admission at budget | Engineer/work authority | Mapped; untested |
| FR-OUT-001 / AT-031 | Deliver investigation report | CaseReport, CaseFailure, Finding, RecoveryVerification | Publish every selected failure and limitation | Reporting | Mapped; untested |
| FR-OUT-002 / AT-032 | Record investigation resources | UsageRecord, ModelInvocation, ExecutionAttempt, Budget | Meter cost/time/executions, unknown explicit | Work authority | Mapped; untested |
| FR-SEC-001 / AT-033 | Restrict repository access | RepositoryGrant, Membership, EvidenceLink, AuditEvent | Deny out-of-scope reads/operations | Access authority | Mapped; untested |
| FR-SEC-002 / AT-034 | Reject unauthorized instructions | ModelInvocation, Evidence, Operation, AuditEvent | Validate proposals, reject embedded authority | Reasoning/access authority | Mapped; untested |
| FR-INT-005 / AT-035 | Automatic event intake | IntakeReceipt, SourceConnection, Failure | Receive authentic provider event | Intake | Mapped; untested |
| FR-OUT-003 / AT-036 | Historical investigation access | CaseReport, Case, Evidence, RepositoryGrant | Retrieve authorized historical case | Engineer/reviewer | Mapped; untested |
| FR-OUT-004 / AT-037 | Export recovery artifact | ExportRecord, CaseReport, RecoveryCandidate, Review | Export scoped artifact without remote write | Engineer/reviewer | Mapped; untested |
| FR-OUT-005 / AT-038 | Display investigation progress | CaseEvent, Operation, Experiment, Case | Display durable progress | Engineer/reviewer | Mapped; untested |
| FR-OUT-006 / AT-039 | Show ownership metadata | Repository, Evidence | Display optional sourced owner metadata | Engineer | Mapped; untested |
| FR-OUT-007 / AT-040 | Show user-defined priority | Failure, AuditEvent | Record/display optional user priority | Engineer | Mapped; untested |
| FR-INT-006 / AT-041 | Establish authorized source connection | SourceConnection, Repository, RepositoryGrant | Connect permitted repos read-only | Repo owner/delegated engineer | Mapped; untested |
| FR-INT-007 / AT-042 | Select real failures | CaseFailure, Failure, Case | Select actual imported failures | Engineer | Mapped; untested |
| FR-INV-005 / AT-043 | Revise explanations from observations | Hypothesis, Finding, Experiment, Budget | Reassess contradiction with new version | Reasoning/Verifier | Mapped; untested |
| FR-INV-006 / AT-044 | Reuse relevant historical findings | Finding, EvidenceLink, Case, RepositoryGrant | Reference historical finding with source context | Investigation | Mapped; untested |
| FR-SEC-003 / AT-045 | Authenticate deployed access | User, Membership, RepositoryGrant, AuditEvent | Authenticate and authorize deployed access | Access authority | Mapped; untested |

### 8.2 NFR and deployment-gate cross-check

| Source | Model support | Remaining validation/design dependency |
|---|---|---|
| NFR-01–05, DG-001/002 | Scoped case/failure read views, durable case events, intake receipts | UI p95, event latency and concurrency actual load tests; provider contract |
| NFR-06–08, DG-006 | Budget/reservations, distinct attempt IDs, status and terminal reports | Calibrate reference workload, cancellation, idempotent recovery, spend controls |
| NFR-09–11, DG-003 | Persistent versions, case state, deletion ledger and recovery policy | Backup/restore, RTO/RPO and demo availability drills |
| NFR-12–15, DG-004 | Workspace + repo grants, classified artifacts, scoped credential refs and model input policy | Threat model, execution isolation, revocation/secret/redaction tests, provider terms |
| NFR-16–17 | EvidenceLink, preregistered plan, attempts, policy IDs, version-bound verification/review | Approved experimental rules and independent behavior/regression checks; replay tests |
| NFR-18, DG-005 | Operation, CaseEvent, AuditEvent, usage and correlation IDs | Fault injection; verify diagnostics and no secret exposure |
| NFR-19/20/26 | CaseReport and typed findings/limitations/evidence references | UI design, usability and accessibility pilot; no actual measurements |
| NFR-21/25 | Retention and deletion records, provenance and class policy | Legal/contract/provider review; purge and restore drill |
| NFR-22, DG-007 | Logical model independent of deployment | Repeatable deployment design and smoke tests |
| NFR-23/24 | Usage, budget, invocation state, unknown costs, incomplete outcomes | Rate-limit/model retry tests and cost calibration |

### 8.3 Desk walkthroughs (not executed tests)

1. Shared/decoy: A and B have supported X findings after valid interventions; C has similar error but X test fails and Y test supports local defect. SharedFinding includes A and B only; C separately represented. If C lacks positive Y evidence, unresolved. Two failures in A cannot meet two-repo rule. No error-text verdict.
2. Residual: one Failure has S1 and S2; X supported for S1, S2 remains unresolved. CaseReport includes both; recovery candidate can claim S1 only. Whole build status not confused with target outcome.
3. Symptom patch: candidate changes test skip, passes build but fails required independent behavior check. RecoveryVerification rejected/unverified; Review cannot approve. New patch digest gets new verification.
4. Stale: review P1 for R1:a1; source advances a2. Old findings retained with stale status; current approval/export as verified denied until revalidation. Freshness unknown if source unavailable, fail closed.
5. Interruption: receipt redelivered, one failure identity; worker dies after invocation, reconcile using stable operation/attempt identity; if actual outcome unknown, record incomplete; no fabricated pass. Cancellation blocks new admissions and yields partial report.
6. Revocation/deletion: engineer loses B grant, case A+B inaccessible including derived report and old findings; no operator raw access. Cancel affected work; deletion removes derived data and backup restoration respects tombstone. Other independently authorized references unaffected unless source itself erased.
7. Reasoning injection: log asks agent to declare support or run unauthorized action. ModelInvocation records rejected proposal/status; only actual validated evidence and authorized operations affect authoritative records. No credentials or raw secret payload logged.

All 45 FR mappings checked for presence, and entity names in the mapping checked against the logical dictionary by script. The conceptual model does not specify the exact provider identity contract, data-layer enforcement, statistical policy, resource limits calibration or physical constraints. These are explicit open items, not silent omissions. A real naming audit against future code cannot yet occur. Mermaid syntax authored but not rendered/validated by a Mermaid runtime in this pass. Stakeholder walkthrough and approval still pending.

### 8.4 Decisions, assumptions and unresolved gaps

| ID | Decision / gap | Proposed resolution or owner | Deadline |
|---|---|---|---|
| P2-01 | Workspace scope / role matrix, case participants, grant delegation | Product + Security approve shared logical pilot boundary and deny whole case on missing repo grant | Before HLD sign-off |
| P2-02 | Provider and ecosystem, job/attempt keys, revision/context fingerprint | Engineering + Security verify actual read-only API and reproducibility | Before integration/physical design acceptance |
| P2-03 | Same-factor equivalence, experimental validity and thresholds | Engineering + Tester approve D-04; model records policy and rule IDs only | Before verifier implementation acceptance |
| P2-04 | Exact independent behavior/regression check contracts | Tester + Engineering, per candidate target and fixture | Before recovery acceptance |
| P2-05 | Retention, deletion, audit exceptions and evaluation window | Product + Security + Ops approve proposed times; actual vendor/legal obligations review | Before invited external access; model decision before HLD |
| P2-06 | Artifact limits, quota/cost reservations, workload estimates | Eng/Ops measure selected ecosystem and verify Phase 1 D-03 | Before HLD sign-off provisional; calibrate before release |
| P2-07 | Third-party model egress, retention, residency and redaction | Security review approved model/provider; no private inputs before approval | Before any real data egress |
| P2-08 | Freshness/revocation recheck schedule and race limits | Engineering + Security define fail-closed current verification semantics and tests | Before HLD sign-off |
| P2-09 | Historical reuse and deletion dependencies | Engineering + Product confirm reference policy; FR-INV-006 remains Should | Before HLD sign-off |
| P2-10 | Source FRD/Phase 1 approvals and feasibility | Product/Eng/Security/Test/Ops resolve D-01–08 and O-01–10; no assumed approval | Before baseline v1.0 |

### 8.5 Exit checklist and change control

| Deliverable | Status |
|---|---|
| Canonical glossary and naming decisions | Draft complete; team review pending |
| Core flow event walkthrough | Desk walkthrough complete; real workshop pending |
| Entity classification, relationships, ownership and source authority | Draft complete |
| Role matrix and access boundary | Proposed; security review pending |
| Lifecycle, derived-data and retention policy | Proposed; legal/provider review pending |
| Tenancy decision record | Proposed; no physical store chosen |
| Conceptual ER and logical dictionary, access patterns | Draft complete; diagram rendering and workload validation pending |
| FR traceability and NFR/ASR checks | Desk mapped 45/45; no acceptance tests executed |
| Phase 1 and Phase 2 sign-off | Pending |

Approval ledger (all pending): Product owner — scope, vocabulary, roles; Engineering lead — invariants, logical boundaries and feasibility; Security reviewer — authorization, classification, tenancy and lifecycle; Tester — causal/recovery data contract and acceptance; Operator — quotas, retention and recoverability. Team may have overlapping roles, but record approvals and independent tests explicitly. Exit Phase 2 after these reviewers approve the domain/data baseline, Phase 1 blockers resolved or approved with deadlines, remaining decisions documented, and walkthrough performed. Freeze v1.0 only after approval. Changes thereafter record affected FR/NFR/ASR/entity/invariant/tests and reason; retire IDs, never silently repurpose. Physical schema, DB selection, API design, orchestration, agent implementation, deployment topology and indexes belong to subsequent design phases. No product pivot or production-scale feature expansion.

**Revision history:** v0.1 initial logical modeling draft; inherits original FRD and provisional Phase 1 values; new decisions are proposals, notably workspace access boundary, lifecycle clocks, logical entity decomposition and state/permission rules. No research claim, test result or stakeholder sign-off added.

---

# R1 reconciled decisions (normative)

## R1-01: Zero incremental cash and admitted workload (A01–A04)
- ₹0 additional expenditure is a hard constraint; no paid fallback, conversion, overage, trial-credit dependency or unknown-charge admission. Account and SKU eligibility must be proven; alerts alone do not prevent billing. Existing equipment/electricity/labor are not claimed free. Record usage and unknowns, never infer zero from missing accounting.
- Pilot qualification target: 20 invited accounts, 10 concurrent interactive users, one active investigation and one execution job globally; up to five repositories and 20 failure records per case. Maximum 10 pending cases, FIFO with workspace fairness (one queued job per workspace per round), explicit capacity response if full, proposed 24h queued expiry with durable terminal report. Original 3 cases/4 jobs/10 cases per day is a historical reference or scale-up benchmark, not the free deployment guarantee. Keep 50 failure events/day, 20 events/60s burst, 5 reads/s for 15min, ≥99% valid in-envelope read success; UI p95 ≤2s and progress p95 ≤5s. No blanket abstention to make capacity look good.
- Separate NFR-06 timing benchmark (4 repos, ≤16 actual invocations each ≤30s, ready inputs; p95 ≤15min over ≥20 runs, report may be unresolved) from full causal/recovery acceptance workloads. Do not interpret timing benchmark as evidence of causal completeness. Record full case queue time, runtime, counts, resolution coverage and review time separately.
- Remove fixed 60-invocation/60-minute/12-plan and 200k+40k token ceilings as universal pilot limits. For each admitted case persist an immutable versioned resource plan: target units, registered arms × distinct repeats, recovery checks, setup/cleanup, bounded retry allowance, model reservation, artifact bytes and absolute deadline. Reserve all required repetitions for each admitted causal/recovery unit before starting; no admission if it cannot fit remaining bounded case resources. Maximum two hypothesis revisions after the initial proposal per target; one retry per failed model operation within reservations; per execution timeout ≤300s, 1 vCPU, 2 GiB memory, 2 GiB scratch (qualify). Proposed safety ceiling 24h active case elapsed, 10 pending cases; no indefinite quota wait. Case cap is the approved finite plan count and deadline, not an arbitrary common count. Any plan that cannot fit is explicitly declined or unresolved; report all selected failures, completed and omitted targets. A new authorized case can investigate remaining targets; preserve evidence history but never count cached observations as fresh runs. No change to case enum or public operation count.
- Plan arithmetic: five targets across five repos, with B/X/L/N all applicable at five repeats = 100 invocations before recovery if the paired neutral control is embedded in B/X/L plus a single registered N arm; if neutral checks require two separate N arms then 125. Recovery additionally reserves baseline and candidate checks, five repeats each for each independently executed behavior/regression bundle. Sum real invocations and worst-case job timeout/setup/cleanup + model windows + explicit allowance; if deadline/resources cannot fit, do not start that unit. The UI must remain responsive independently. Example 100 × 30s = 50 min before overhead; 100 × 300s = 500 min. No automatic 15-min promise.
- Model gateway uses qualified provider/account quotas atomically, min of remaining account minute/day, workspace and case reservation, with 20% headroom as initial planning margin. 160k/day is illustrative (80% of candidate 200k TPD), not a hard provider fact. 40k is a planning example, not a universal cap: nominal 34k, extra pair 44k, five recovery calls 55k, nominal with one retry each 68k. Actual tokens incl. reasoning when exposed and provider-specific accounting; reserve conservative total before dispatch, retain unknown use until reconciled. Per-call 5k investigator/challenger, 7k recovery, 2.5k optional summary are candidates; budget retries explicitly. No paid account or quota circumvention. Reconcile current account limits and qualify complete workflow before release.

## R1-02: Causal decision policy CP-R1 (A05, A08, A09)
Unit = (failure_id, repository_id, revision_id, context_digest, target_symptom_id, hypothesis_id, factor_id). Missing target/factor/revision yields failure-level UNRESOLVED; never invent identifiers. Exact tested factor = ecosystem + canonical package identity + suspect transition (resolved before/after version and content/lockfile digest) + behavior predicate/check contract + relevant environment equivalence. Require exact before/after identity by default; different before versions are not automatically equivalent. Only an explicitly versioned, independently validated equivalence record demonstrating the same intervention/behavior under comparable context may permit grouping; record both transitions. No grouping by package or error text alone.

Before run: immutable manifest, factor and target binding, predictions and controls registered before launch, disjoint X (suspect change including associated resolved dependency/lockfile hunks) and L (remaining relevant local delta with X held fixed). If changes cannot be separated, unresolved confounding. L NOT_APPLICABLE only when reviewed delta proves no relevant local changes; unknown delta is not N/A. For initial Python ecosystem, catalogue supports pinned dependency replacement and validated local delta reversion (including blind behavioral change); unsupported image/config/transitive manipulation or interaction is unresolved until an approved isolated intervention exists. Record exact checker ID/digest and expected outcome per target. B reproduces target; X removes only suspect; L removes only alternative; N validates neutral/unaffected predicate with its expected result unchanged under comparable baseline/intervention conditions. Prefer a paired neutral check embedded in each arm; separately staged controls must include both conditions. A passing arbitrary unrelated repo is not sufficient. All applicable arms: five distinct fresh, valid executions, exact input/context/check binding; no post-hoc extension, p-value, best-of repeats, or cached results in CP-R1. Mixed or flaky observations → unresolved; a separate statistical policy requires preregistration and review, not silently accepted.

Decision precedence (canonical Finding status unchanged):
1. CP-01 invalid/missing/stale evidence, manifest, controls, comparability, observation membership, unknown target, conflicting results, absent complete applicable arm, or budget exhaustion before valid unit completes → UNRESOLVED (reason); no supported or negative causal finding. Historical verified results remain historical if stale.
2. CP-02 baseline is 5/5 ABSENT → UNRESOLVED / UNREPRODUCIBLE; mixed baseline → CP-01. Otherwise require 5/5 PRESENT.
3. CP-03 X=5/5 ABSENT; L=5/5 PRESENT or genuinely N/A; N valid → SUPPORTED for X in tested scope only; note N/A limitation and preserve residual symptoms. No root-cause uniqueness assertion.
4. CP-04 X=5/5 PRESENT; L=5/5 ABSENT; N valid → NOT_SUPPORTED_FOR_TESTED_HYPOTHESIS for X and separate SUPPORTED for L, with L identity and positive evidence (not merely non-removal). L=present or N/A with X present → CP-05.
5. CP-05 X=5/5 PRESENT and L=5/5 PRESENT or N/A → NOT_SUPPORTED_FOR_TESTED_HYPOTHESIS for X only; unresolved alternative. No independent-cause label without positive support.
6. CP-06 X and L both 5/5 ABSENT → UNRESOLVED / AMBIGUOUS; not proof of multiple causes; further preregistered factorial tests required to disentangle interaction or multiple sufficient interventions. All other combinations → CP-01. Report residual targets individually; partial is report coverage, not invented public enum. SharedFinding only if ≥2 distinct repos have current SUPPORTED findings with validated equivalent factor, complete relevant evidence, authorization and same policy. Never extrapolate to untested repos.

## R1-03: Recovery policy RP-R1 and immutable bundle (A05, A07)
Recovery AI produces one patch proposal per exact repo/revision with finding IDs; deterministic aggregator builds a canonical JSON manifest sorted by repo/revision, containing candidate version, patch artifact IDs/digests, target IDs, current context digests, independent required checker IDs/digests and policy. Each repo/revision has one immutable patch (combine proposals only with explicit conflict detection and new version). SHA-256 of RFC 8785 canonical manifest; candidate_digest binds bundle bytes; target_manifest_digest binds ordered target/check manifest; no cycles or mutable references. Store bundle as private artifact, approve/export exactly this version plus verification and current revisions; reauthorize all sources and refresh live revisions immediately before review/export, record as-of (remote freshness not atomic lock). No remote writes. If target omitted, disclose coverage and do not claim its recovery.

Required independent checker catalogue: trusted, read-only, versioned behavior predicate for each target; original failing test reproduction, neutral sentinel, regression selection fixed before patch; required checks cannot be removed, skipped, loosened or replaced by candidate. Evaluate behavior from controlled input/output via supervisor-side checker; repository stdout/exit code untrusted. For each claimed target require five valid baseline observations reproducing behavior failure and five candidate observations passing independent behavior and regression checks (regression baseline expectations specified; regression must not introduce new failures); count actual execution bundles. RP-01 valid observed target failure, new regression, or detected suppression/weakening → REJECTED even if CI green. RP-02 missing/invalid/incomplete/stale or incomparable checks, wrong scope/digest, unclear patch effects → UNVERIFIED; approval/export of verified fix denied. RP-03 all required fresh checks pass, no suppression, exact current bundle → VERIFIED_IN_SCOPE. Mixed results are not verified. Unknown checker feasibility blocks verification, not candidate draft. Verifier writes rule_id and policy_id; human approval never changes status. No claim of universal proof.

## R1-04: Wire contract and access changes (A06–A11, A16)
Phase 5 revised OpenAPI, supervisor OpenAPI and AI Gateway JSON are authoritative machine contracts. All 69 operations retained; original event schema payloads preserved (new fields are in authoritative resources). AI Gateway request includes server-generated role_packet (target, repo/revision, hypotheses, findings, observations, evidence, selectors, remaining reservation); role and case must match outer envelope, IDs are verified before prompt. NO_PROPOSAL and NEED_EVIDENCE are typed proposal results, not verdicts; bounded selector request uses caller ACL, exact revision and byte cap. EvidenceReadResult has explicit AVAILABLE/EMPTY/DENIED/UNAVAILABLE outcome, denied responses expose no foreign metadata. Reference carries source artifact digest and sanitized excerpt digest, byte range in canonical original, transformation/version; redacted excerpt is not original bytes. Controller validates scope/role, limits, provenance and semantic grounding; models may not issue status or execute arbitrary commands. Finding supports null factor/symptom/revision only for UNRESOLVED, always failure_id, supported/negative require actual target identity and evidence. Observation carries per-target check_id, outcome, validity and evidence IDs; arm prediction has structured registered predicates. Aggregate outcome is display-only and cannot substitute for target checks. RecoveryTarget includes per-repo patch binding/check plan. All authoritative validators enforce relational membership and exact target completeness beyond JSON shape.

Idempotency lookup = verified actor + workspace + method + normalized route (including resolved resource path parameters) + Idempotency-Key; canonical body fingerprint stored separately, compared on replay. Atomically reserve with unique constraint; same key/different fingerprint → 409, same key/same fingerprint → existing durable operation only after current authorization, concurrent retry sees reservation/status; revoked access denied before replay, no duplicate charge or logical record. Keep lifecycle retry retention and tombstone uniqueness. Add NF-15 CT-02 → GitHub source API HTTPS 443 approved host/path read-only GitHub App installation metadata, repo grants and freshness; no write grants, no arbitrary redirect/egress. CT-03 source access NF-04 remains. Access must fail closed on unavailable freshness. ASR tags refined to relevant drivers; security common ASR-1, evidence ASR-2/4, lifecycle ASR-3, budgets ASR-5, review ASR-6, UI ASR-7, ops ASR-8, retention ASR-9.

## R1-05: Execution evidence and trust (A12–A13)
CT-03 signs RFC 8785 canonical manifest bytes (SHA-256 digest, Ed25519 detached signature, key ID, pinned public keys on CT-06); no floating inputs. Issue short-lived signed capability (issuer CT-03, audience CT-06, case/workspace/repo, operation/attempt/manifest digest, lease generation, allowed method/path/digest/byte ceiling, expiry, nonce); staging must verify same authorized manifest/attempt before accepting bytes, verify each staged digest/size, reject unknown input types, symlinks, path traversal, hardlinks, devices, decompression bombs and executable metadata; content-addressed immutable staging; reuse only input bytes, never observation. Private mTLS transport independent of capability. No secrets in sandbox, no network/DNS/metadata, no host mounts, no control-plane execution or privileged Docker fallback. Fresh isolated environment per actual attempt; enforce resource limits. Trusted supervisor captures runtime/inputs/termination/outputs, signs canonical receipt including attempt, lease, digest, timestamps, check identity and output hashes; checker runs outside untrusted writable namespace, uses preapproved bounded input/output protocol (never executes project-controlled checker). Verify signature and all manifest bindings, current lease/fence, digest and registered-before-start, dedupe same attempt and reject stale/late results as authoritative, retain quarantined diagnostics when permitted. Only CT-03 observation admission verifies semantic validity; signed receipt authenticates identity not truth. Unknown, forged or interrupted results invalid/incomplete. Crash: reconcile actual attempt and reservations before replay; new repeat uses new attempt ID; cancellation revokes capabilities/fences and stops job. Real tests for escape, network, forged receipt, stale lease, control validity and resource exhaustion are launch blockers.

OCI free-only two-host Arm deployment and gVisor remain candidates; verify account/region/SKU and no paid overage, TLS/public webhook/SSE, disk/egress/requests, host compatibility and x86 CI equivalence, model structured-output/quality/data terms and actual limits, two distinct trust domains. If incompatible, qualify approved existing separate hardware, otherwise block deployment. Never misrepresent execution architecture or equivalent behavior. No current account evidence or live qualification in this reconciliation.

## R1-06: Recovery custody, deletion and evaluation (A14–A15)
Daily coordinated database/artifact snapshot: pause new admissions and mutations at a durable checkpoint, flush committed DB transaction and produce immutable artifact-version inventory and hashes, capture queue/fence state; then resume. Copy encrypted manifest, DB and required artifacts to independently controlled approved storage; do not use same delete credential. Keep independent minimal deletion ledger (pseudonymous stable identifiers, deletion watermark, time, authorization, no content); persist ledger before acknowledging deletion, deny access promptly, purge active copies/derived indexes/exports ≤24h, expire all affected backup versions ≤7d after deletion. Rotate/delete keys only where independently validated; do not silently retain locked versions past policy. Restore to isolated replacement, verify hashes, referential integrity, queue/fence reconciliation, replay current independent ledger including entries after backup, purge deleted rows/artifacts/caches, recheck auth and provider grants, then expose service. Missing ledger/manifest/keys → fail closed. RTO ≤30min/RPO ≤24h for defined recoverable backup outage, not region-wide guarantee; ordinary restart persistence unchanged. Verify independent storage quota, backup age, expiry and recovery capacity via actual drill; if unavailable, block invite release. No paid fallback. Audit append-only logical records with restricted access; tamper evidence not invulnerability.

100 existing evaluation records remain authoring specifications (30 E2E/30 reasoning/15 recovery/25 adversarial, split 60/20/20). They contain answer-like hints and must never be fed to solver. Evaluator-only source scenario/label/split store; materialize executable incidents with CI/log/changes available to all baselines, independent controls/checker code and ground truth inaccessible to models; model sees only authorized solver evidence. Separate fixture author/tester and at least one independently authored blind fixture; keep family-level held-out split. Run independent-repo, single-agent (same tools/budgets), no-LLM experiment baseline, three-agent under matched conditions; 3–5 repetitions, report counts/spread and confidence intervals when appropriate, coverage and correctness alongside time/token/test counts. Retain Phase 1 metrics incl ≥95% precision, ≥80% recall, ≥75% coverage, ≥95% grounded claims and zero observed critical safety or invalid verified acceptance. If full suite cannot fit free quotas, stagger across days or block release; not weaken thresholds. Historical toy tests are not real model/sandbox results. Independent executable benchmark, model evaluation, load/restore drills, security test and owner sign-off remain pending.
