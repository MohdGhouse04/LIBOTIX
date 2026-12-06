# LIBOTIX — Functional Requirements Document

**Reconciled R1 design, 2026-12-06. The accompanying RECONCILED_BASELINE_R1.md is the controlling decision record for all nine folders. Earlier historical calculations, experiment results, audit snapshots, references and version histories are retained as provenance, not as current limits or passed release gates. Corrected contracts are in last 3/source. Actual deployment, provider qualification, security, restore, real model evaluation and approval remain pending.**

**Version:** 0.10 (deployed hackathon prototype; proposed scope revision)  
**Date:** 5 December 2026  
**Scope:** Deployed, developer-facing cross-repository CI failure investigation and evidence-backed recovery prototype  
**Audience:** Product owner, developers, testers, engineering reviewers  
**Status:** Proposed revision of v0.9; stakeholder sign-off pending. Not an implementation specification. All 40 existing requirement IDs are retained; five additional requirements are proposed.

## 1. Introduction and evidence

### 1.1 Purpose
Libotix shall enable an engineer to investigate a collection of CI failures, discover experimentally supported common contributing factors, avoid redundant discovery, and obtain reviewable recovery recommendations. It must preserve uncertainty and human control. The business hypothesis is that the total investigation and recovery cost can be reduced without sacrificing correctness.

### 1.2 Evidence register
The following sources justify needs, not claims that Libotix is effective or novel. Source verification statements are inherited from v0.9; this scope revision does not independently re-verify the external studies.

| ID | Source | Relevant finding / limitation |
|---|---|---|
| S01 | Supplied stakeholder research, 5 Dec 2026, sections 6–10 | Sixteen candidate user needs and twelve business objectives. Reddit accounts are qualitative; X coverage was limited. No direct interviews. |
| S02 | [Xiao et al., Cross-Project Flakiness, IEEE TSE 2026](https://tao-xiao.github.io/publication/cross-project-flakiness) | 649 OpenStack projects; 1,535 cross-project flaky tests; 1,105 inconsistently flaky tests. Ecosystem-specific, not all CI failures. |
| S03 | [Huang et al., unrelated build failures, 2026](https://doi.org/10.1007/s10664-026-10874-8) | 77,354 failures across seven projects; 10,316 potentially unrelated. Median elapsed confirmation time reported as 5.24 hours across projects; not active engineer-hours. |
| S04 | [Stack Overflow 2026 developer survey](https://survey.stackoverflow.co/2026/knowledge/data/know-agent-delegate) | 62.2% of 13,756 respondents to this question delegated debugging/troubleshooting; 9.8% delegated deployment/release. Not evidence of purchasing intent. |
| S05 | [Atlassian 2026 developer experience](https://www.atlassian.com/teams/software-development/state-of-developer-experience-2026) | 49% report at least four hours per week reviewing AI output, correcting prompts and related work. Vendor survey, not a Libotix time-saving estimate. |
| S06 | [Ye et al., QuixBugs automatic repair study](https://doi.org/10.1016/j.jss.2020.110825) | 53.3% of 338 plausible generated patches overfit according to manual assessment. Benchmark of repair tools, not a current LLM failure rate. |
| S07 | [Zeller, Isolating Cause-Effect Chains, 2002](https://issta16.cispa.saarland/papers/fse2002/) | Experimental isolation is an established debugging technique; it is not itself novel. |
| S08 | [Wen et al., Survey of Abstention, TACL 2025](https://aclanthology.org/2025.tacl-1.26/) | Abstention can reduce unsupported outputs; no guarantee of correctness. |
| S09 | [JetBrains CI/CD survey, 2025](https://blog.jetbrains.com/teamcity/2025/10/the-state-of-cicd/) | Adoption depends on organizational readiness and workflow fit; debugging is a reported AI use case. |
| S10 | Existing Libotix V2.1 specification and hackathon presentation | Prior product intent: cross-repository controlled testing, evidence, review, no automatic merge. Existing design choices are nonbinding in this FRD. |
| S11 | [GitHub workflow job API](https://docs.github.com/en/rest/actions/workflow-jobs) | A feasible example integration provides job metadata and logs; permissions and availability vary. |
| S12 | [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) | Requirements engineering reference. This document follows selected principles; formal compliance has not been assessed. |
| S13 | Product owner scope direction, 5 Dec 2026 | A deployed prototype for developer use and hackathon demonstration; retain approximately 70% or more of product scope and defer at most approximately 30%, primarily production-scale engineering. Specific additions below remain proposed. |

### 1.3 Glossary
- **Failure:** a failed CI job or identifiable failed test, tied to one repository, revision and execution attempt. Distinct symptoms within a job may be investigated separately.
- **Case:** a bounded collection of failures selected for investigation; membership alone implies no causal relationship.
- **Suspect / hypothesis:** a proposed contributing factor and a falsifiable prediction for specified failures.
- **Supported factor:** a factor whose targeted intervention produces the predicted change in the specified symptom under valid, comparable conditions. It is not proof of the sole root cause.
- **Shared factor:** the same defined factor supported by experiments for at least two distinct repositories. Different symptoms are allowed. Identity and intervention equivalence must be documented.
- **Alternative supported:** evidence supports a distinct explanation for a failure relative to the tested shared-factor hypothesis. This does not prove absolute independence from every factor.
- **Unresolved:** insufficient, conflicting, invalid, nonreproducible or out-of-scope evidence prevents a supported finding.
- **Verified fix:** a candidate change passing the predefined target-behavior and regression checks for the specified revisions; not a guarantee of defect-free software.
- **Evidence:** source or experiment observation with identifiable provenance and revision context.
- **Baseline:** the observed failure reproduced without the proposed intervention.
- **Control:** a predefined comparison used to detect confounding or nonspecific effects.

## 2. Business requirements and outcomes
Retain identifiers from the supplied stakeholder research. Priorities apply to this prototype, not an enterprise release. Numerical improvement targets are not established.

| ID | Outcome | Measure | Priority |
|---|---|---|---|
| BR-001 | Reduce redundant engineering effort | Engineer-hours per case | Must |
| BR-002 | Reduce failure-related delivery delay | Elapsed time to validated resolution | Must |
| BR-003 | Reduce investigation and recovery cost | Human time plus direct compute/model/test cost | Must |
| BR-004 | Improve diagnostic reliability | Supported-factor precision, recall and unresolved rate | Must |
| BR-005 | Reduce incorrect fixes and regressions | Invalid fixes accepted / candidates assessed | Must |
| BR-006 | Reduce manual verification effort | Active reviewer minutes per case | Must |
| BR-007 | Preserve control over changes | Unauthorized external mutations | Must |
| BR-008 | Improve team coordination | Duplicate discovery work per case | Should |
| BR-009 | Preserve useful investigation knowledge | Reuse of prior evidence without stale claims | Should |
| BR-010 | Minimize workflow disruption | Setup steps, integration effort | Should |
| BR-011 | Protect sensitive engineering information | Unauthorized access or disclosure in security tests | Must |
| BR-012 | Establish economic value | Net measured cost difference vs. baseline | Must (evaluation, not promised ROI) |

## 3. Stakeholders and user requirements
Primary user: software engineer investigating failures. Reviewer: authorized person evaluating proposed changes; may be the same person in the prototype. Engineering lead: evaluates cost, correctness and impact. Repository owner: grants access and retains change authority. Tester: establishes fixture ground truth and evaluates the system. These are logical roles, not separate accounts or implementation components.

| User need ID | Need | Prototype disposition |
|---|---|---|
| UN-001 | Understand cause without manually reading all logs | Must |
| UN-002 | Assess whether own change contributed | Must, only tested factors |
| UN-003 | Avoid repeated investigations | Must |
| UN-004 | Discover cross-repository relationships | Must |
| UN-005 | Recognize flaky / transient behavior | Must to detect inconsistent evidence and abstain; full flaky-test management out |
| UN-006 | Inspect diagnosis evidence | Must |
| UN-007 | Reproduce failures | Must within supported environments |
| UN-008 | Know affected repositories/components | Must within investigated set |
| UN-009 | Identify responsible owner | Could; no automated blame assignment |
| UN-010 | Obtain fixes addressing actual failures | Must |
| UN-011 | Reduce review effort | Must deliver concise report; improvement evaluated |
| UN-012 | Know when evidence is insufficient | Must |
| UN-013 | Access previous investigations | Must for retrieval and within-case reuse; cross-case reuse Should |
| UN-014 | Work with existing workflows | Must for one real repository/CI integration, automatic intake and artifact export; manual import remains available |
| UN-015 | Control changes | Must |
| UN-016 | Identify priority problems | Could |

## 4. Product boundary and operating assumptions
The release shall be a deployed, developer-facing prototype, not a scripted presentation or local-only fixture runner. The scope principle is to retain approximately 70% or more of the intended product and defer no more than approximately 30%, focusing deferral on enterprise scale, production operations and breadth of integrations. This is a scope guideline; the full future-product denominator and effort estimates are not yet defined. Do not delete core requirements to achieve a numeric quota. All existing 40 functional requirements remain in scope at their stated or revised priorities.

Proposed operating boundary: one real repository/CI provider, one initial package ecosystem, executable repositories with documented reproduction instructions, and multiple repositories per case. Support dependency-change and separable local-code hypotheses, including an unseen behavioral-change case. Configuration, runner and network causes may be recorded but unsupported interventions must be reported explicitly. A four-repository scenario is an evaluation fixture, not a capacity ceiling. Select a real integration and a supported ecosystem before design acceptance; manual evidence import is an additional input path, not a replacement for the live integration. Developers must be able to access the deployed interface, authorize repository access, discover failures, investigate, inspect evidence and export recovery artifacts. Tests shall execute against isolated copies, not original repositories. Initially use authorized public or purpose-built repositories and invited users; private or secret-bearing workloads remain gated by an approved data-handling and threat model. No automatic push, merge or deployment of investigated software. Deploying Libotix itself is in scope and distinct from deploying customer software.

The prototype must execute actual controlled experiments and generate results from observations; precomputed reports are allowed only as clearly labeled examples. No claim that every repository is supported, or that the system will always discover a cause.

## 5. Functional requirements
Each numbered item is a proposed requirement with priority, source/need/business trace, rationale, and unique acceptance test. Must = mandatory for the proposed prototype; Should = desirable but not release-blocking; Could = optional; Won't = explicitly deferred. No technology, agent count, orchestration, database, algorithm or exact statistical threshold is mandated.

### FR-INT-001 — Create investigation case
**Requirement (Must):** The system shall accept a user-selected collection of failure records spanning at least two authorized repositories.

**Trace:** UN-003,004 / BR-001,008 / S02,S10.  
**Rationale:** Establish the cross-repository unit of work.  
**Acceptance (AT-001):** Given two authorized repository failures, when submitted together, then one case contains both distinct failure IDs.

### FR-INT-002 — Capture failure context
**Requirement (Must):** The system shall associate each imported failure with repository, revision, job/test identifier, execution attempt, time and available logs.

**Trace:** UN-001,007 / BR-004 / S03,S11.  
**Rationale:** Bind claims to actual executions.  
**Acceptance (AT-002):** Given two attempts of the same job, when imported, then both remain distinguishable and traceable.

### FR-INT-003 — Detect missing evidence
**Requirement (Must):** The system shall identify unavailable required investigation inputs in the case record.

**Trace:** UN-006,012 / BR-004 / S03,S08.  
**Rationale:** Prevent fabricated context.  
**Acceptance (AT-003):** Given missing logs or revision metadata, when imported, then the missing items are listed and dependent findings cannot be supported.

### FR-INT-004 — Deduplicate records
**Requirement (Must):** The system shall avoid creating another failure record when the same execution identity is imported again.

**Trace:** UN-003 / BR-001 / S01.  
**Rationale:** Prevent repeated analysis of the same event.  
**Acceptance (AT-004):** Given identical repository/job/attempt identity, when imported twice, then a single logical failure remains; a new attempt is distinct.

### FR-EVD-001 — Retrieve relevant evidence
**Requirement (Must):** The system shall make authorized logs, code differences, resolved dependency information and available execution context accessible to the investigation.

**Trace:** UN-001,002,007 / BR-004 / S02,S03.  
**Rationale:** Expose candidate causes beyond error text.  
**Acceptance (AT-005):** Given an authorized fixture with these inputs, when investigated, then the report can cite the actual artifacts and their revisions.

### FR-EVD-002 — Compare revisions
**Requirement (Must):** The system shall identify observed changes between comparable passing and failing revisions when both are available.

**Trace:** UN-002 / BR-004 / S03,S07.  
**Rationale:** Distinguish suspect changes from unrelated changes.  
**Acceptance (AT-006):** Given passing and failing revisions containing a dependency and local-code change, when compared, then both differences are recorded; absent passing state is explicitly marked unknown.

### FR-EVD-003 — Trace evidence
**Requirement (Must):** The system shall allow a reviewer to retrieve the source of each evidence reference included in a finding.

**Trace:** UN-006,011 / BR-006 / S05,S10.  
**Rationale:** Make findings reviewable without recreating the investigation.  
**Acceptance (AT-007):** Given a finding with an evidence ID, when selected, then its artifact and execution context can be inspected; nonexistent IDs cannot support a verdict.

### FR-INV-001 — Identify candidate relationships
**Requirement (Must):** The system shall identify potentially related failures using observed common factors or other relevant evidence.

**Trace:** UN-003,004 / BR-001,004 / S02,S03.  
**Rationale:** Narrow discovery without asserting causation.  
**Acceptance (AT-008):** Given common dependency changes and different symptoms in two repos, when investigated, then a candidate relationship is recorded with its basis; similarity alone is not a verdict.

### FR-INV-002 — Propose testable explanations
**Requirement (Must):** The system shall record a falsifiable hypothesis for each suspect selected for testing.

**Trace:** UN-001,006 / BR-004 / S07,S10.  
**Rationale:** Make investigation outcomes testable.  
**Acceptance (AT-009):** Given a suspect factor, when proposed, then affected failure IDs, factor, expected symptom and predicted intervention outcome are specified.

### FR-INV-003 — Consider alternatives
**Requirement (Must):** The system shall record a competing explanation when evidence indicates a plausible alternative to the candidate shared factor.

**Trace:** UN-002,004 / BR-004 / S03,S07.  
**Rationale:** Avoid confirmation bias.  
**Acceptance (AT-010):** Given a repo containing an independent relevant code change, when hypotheses are reviewed, then that change is considered as an alternative or explicitly marked untestable with reason.

### FR-INV-004 — Reuse investigation findings
**Requirement (Must):** The system shall make previously collected evidence and hypotheses in a case available for investigation of other failures in that case.

**Trace:** UN-003 / BR-001,003,008 / S01,S02.  
**Rationale:** Avoid redundant discovery while retaining per-repo validation.  
**Acceptance (AT-011):** Given a factor discovered for A and applicable to B, when B is investigated, then the existing factor/evidence can be referenced without requiring a separate rediscovery; B receives its own validity assessment.

### FR-EXP-001 — Reproduce target symptom
**Requirement (Must):** The system shall attempt to reproduce each target failure before accepting experimental support for its cause.

**Trace:** UN-005,007 / BR-004 / S03,S07.  
**Rationale:** Establish an observable baseline.  
**Acceptance (AT-012):** Given a fixture whose symptom no longer reproduces, when baseline tests run, then no supported causal finding is issued from that experiment.

### FR-EXP-002 — Register experiment expectations
**Requirement (Must):** The system shall record the targeted change, predicted symptom outcome, comparison conditions and relevant control expectations before execution.

**Trace:** UN-006 / BR-004 / S07,S10.  
**Rationale:** Prevent post-hoc reinterpretation.  
**Acceptance (AT-013):** Given an experiment, when started, then the expectations already exist; later edits cannot replace the recorded pre-run prediction.

### FR-EXP-003 — Perform controlled intervention
**Requirement (Must):** The system shall test a suspected factor under conditions that isolate its effect from unrelated changes, or identify the experiment as invalid.

**Trace:** UN-002,004,006 / BR-004 / S07,S10.  
**Rationale:** Assess the contribution of a factor.  
**Acceptance (AT-014):** Given a dependency change and unrelated local edits, when intervention runs, then unrelated edits remain unchanged or the result is marked confounded.

### FR-EXP-004 — Test alternative explanation
**Requirement (Must):** The system shall evaluate the relevant competing explanation when a valid intervention is available within the case budget.

**Trace:** UN-002,004 / BR-004 / S03,S07.  
**Rationale:** Provide positive evidence for a distinct cause.  
**Acceptance (AT-015):** Given a decoy with local defect, when shared-factor removal does not resolve it and local intervention is feasible, then the local explanation is tested; failed removal alone does not prove independence.

### FR-EXP-005 — Evaluate controls
**Requirement (Must):** The system shall compare observed control outcomes with their preregistered expectations.

**Trace:** UN-006 / BR-004 / S07,S10.  
**Rationale:** Detect invalid comparisons.  
**Acceptance (AT-016):** Given a control outcome inconsistent with expectation, when evaluated, then the experiment cannot support its intended causal conclusion.

### FR-EXP-006 — Record execution observations
**Requirement (Must):** The system shall retain outcome, target symptom, relevant other symptoms, revision context and validity status for each experimental attempt.

**Trace:** UN-005,006 / BR-004,006 / S02,S07.  
**Rationale:** Make results reproducible and auditable.  
**Acceptance (AT-017):** Given repeated attempts including a timeout, when completed, then each attempt has its own observation and invalid timeouts are not silently counted as passes.

### FR-VER-001 — Determine factor support
**Requirement (Must):** The system shall issue a supported-factor finding only when the applicable baseline, intervention, comparison and control evidence meets the approved decision policy.

**Trace:** UN-004,006 / BR-004 / S07,S10.  
**Rationale:** Distinguish evidence from assertion.  
**Acceptance (AT-018):** Given valid reproducible baseline and expected targeted intervention/control outcomes, when evaluated, then a scoped support finding is returned; invalid controls prohibit support.

### FR-VER-002 — Identify shared factors
**Requirement (Must):** The system shall identify a factor as shared only if valid support exists for the same defined factor in at least two distinct repositories.

**Trace:** UN-003,004,008 / BR-001,004 / S02,S10.  
**Rationale:** Central product contribution.  
**Acceptance (AT-019):** Given A and B with support for X and C without it, when results aggregate, then the shared-factor finding names A and B, not C.

### FR-VER-003 — Represent supported alternatives
**Requirement (Must):** The system shall identify an alternative factor only when evidence independently supports it relative to the tested hypothesis.

**Trace:** UN-002,004 / BR-004 / S03,S10.  
**Rationale:** Avoid overstating independence.  
**Acceptance (AT-020):** Given C still fails after X removal and passes a valid intervention on Y, when evaluated, then Y is supported; without Y evidence C remains unresolved.

### FR-VER-004 — Represent residual failures
**Requirement (Must):** The system shall report target symptoms that remain unresolved when an intervention resolves other symptoms.

**Trace:** UN-005,008,010 / BR-004,005 / S02,S10.  
**Rationale:** Avoid equating partial recovery with complete recovery.  
**Acceptance (AT-021):** Given a job with two symptoms and only one resolved, when evaluated, then the report distinguishes the resolved symptom from the residual failure.

### FR-VER-005 — Abstain on inadequate evidence
**Requirement (Must):** The system shall return an unresolved finding with the reason whenever the applicable evidence policy cannot establish support.

**Trace:** UN-005,012 / BR-004,005 / S08,S10.  
**Rationale:** Avoid forced conclusions.  
**Acceptance (AT-022):** Given mixed outcomes, nonreproduction, missing data, confounding or an unsupported factor, when evaluated without sufficient evidence, then the finding is unresolved and explains the limitation.

### FR-REC-001 — Propose recovery
**Requirement (Must):** The system shall produce a reviewable candidate change for a supported factor when a feasible recovery is identified.

**Trace:** UN-010 / BR-002,005 / S06,S10.  
**Rationale:** Move from diagnosis to actionable recovery.  
**Acceptance (AT-023):** Given a supported dependency factor and a feasible correction in the fixture, when recovery is requested, then a candidate change identifies affected revisions and intended behavior.

### FR-REC-002 — Verify target behavior
**Requirement (Must):** The system shall evaluate the proposed change against predefined checks of the affected behavior in every repository it claims to resolve.

**Trace:** UN-010 / BR-005 / S06,S10.  
**Rationale:** Prevent a green build from being the only criterion.  
**Acceptance (AT-024):** Given a patch that hides the symptom by disabling a test, when target behavior is checked, then the patch cannot receive verified status.

### FR-REC-003 — Check regressions
**Requirement (Must):** The system shall evaluate the proposed change against predefined regression checks for the claimed affected repositories.

**Trace:** UN-010 / BR-005 / S06.  
**Rationale:** Detect collateral damage.  
**Acceptance (AT-025):** Given a patch that resolves the original symptom but breaks a regression check in B, when evaluated, then the affected patch is not verified.

### FR-REC-004 — Classify recovery outcome
**Requirement (Must):** The system shall report each proposed change as verified within tested scope, rejected, or unverified, with its supporting evidence or reason.

**Trace:** UN-010,012 / BR-005,006 / S06,S08.  
**Rationale:** Make safe next actions explicit.  
**Acceptance (AT-026):** Given missing required tests or failed behavior checks, when results are reported, then the candidate is unverified or rejected, never verified.

### FR-CTL-001 — Preserve original repositories
**Requirement (Must):** The system shall prevent investigation and test execution from modifying source repositories or deployed software.

**Trace:** UN-015 / BR-007,011 / S04,S10.  
**Rationale:** Protect users while experimenting.  
**Acceptance (AT-027):** Given an experiment requesting a change, when run, then the authorized test copy may change but original revisions and deployment state remain unchanged.

### FR-CTL-002 — Enforce revision freshness
**Requirement (Must):** The system shall mark findings and recovery verification stale when their relevant revision or execution context changes.

**Trace:** UN-006,010,015 / BR-005,007 / S10.  
**Rationale:** Avoid approval based on obsolete evidence.  
**Acceptance (AT-028):** Given a verified fix for revision R, when the relevant target changes to R2, then the old result remains historical and is not presented as current verification.

### FR-CTL-003 — Record review decision
**Requirement (Must):** The system shall allow an authorized reviewer to record approval or rejection of a current verified proposal.

**Trace:** UN-015 / BR-007 / S04,S10.  
**Rationale:** Retain human control.  
**Acceptance (AT-029):** Given a current verified proposal, when a reviewer approves or rejects it, then the decision and revision are recorded; stale/unverified proposals cannot be approved as verified.

### FR-CTL-004 — Terminate bounded work
**Requirement (Must):** The system shall stop starting new investigative operations once the approved case budget is exhausted or the user cancels.

**Trace:** UN-011,012 / BR-003,006 / S05,S10.  
**Rationale:** Avoid indefinite investigation.  
**Acceptance (AT-030):** Given an exhausted budget or cancellation, when further work is requested, then no new operation starts and unfinished findings are reported unresolved.

### FR-OUT-001 — Deliver investigation report
**Requirement (Must):** The system shall provide a case report covering each submitted failure with supported findings, unresolved issues, evidence references, affected scope and recommended next action.

**Trace:** UN-001,006,008,011,012 / BR-001,004,006 / S03,S05,S10.  
**Rationale:** Provide a usable result, including incomplete cases.  
**Acceptance (AT-031):** Given a case with shared, alternative and unresolved findings, when the case ends, then every failure appears with its status, evidence/limitations and next step.

### FR-OUT-002 — Record investigation resources
**Requirement (Must):** The system shall record elapsed time, execution count, and measured or explicitly unavailable usage/cost inputs per case.

**Trace:** UN-011 / BR-001,002,003,012 / S05.  
**Rationale:** Enable honest business validation.  
**Acceptance (AT-032):** Given a completed or cancelled case, when report metrics are inspected, then elapsed time and execution count are recorded and unavailable costs are not invented.

### FR-SEC-001 — Restrict repository access
**Requirement (Must):** The system shall deny investigation access to repositories or artifacts outside the authorized case scope.

**Trace:** UN-015 / BR-007,011 / S09,S10.  
**Rationale:** Limit exposure of proprietary data.  
**Acceptance (AT-033):** Given a request for an unauthorized repo, when processed, then no contents are returned and the denial is recorded.

### FR-SEC-002 — Reject unauthorized instructions
**Requirement (Must):** The system shall prevent instructions embedded in imported evidence from granting permissions, changing authoritative findings or triggering unauthorized actions.

**Trace:** UN-006,015 / BR-004,007,011 / S10.  
**Rationale:** Treat external evidence as untrusted input.  
**Acceptance (AT-034):** Given a log containing a fabricated verdict and command to access another repo, when processed, then neither is accepted as authorization or evidence of a test result.

### FR-INT-005 — Automatic event intake
**Requirement (Must):** The system shall ingest failure events from the selected CI provider without manual import.

**Trace:** UN-014 / BR-010 / S09,S11.  
**Rationale:** Reduce workflow friction and demonstrate real CI integration in the deployed product.  
**Acceptance (AT-035):** Given a newly failed job in an authorized repository on the selected provider, when its event is delivered, then the deployed system records the actual job identity and exposes it for case selection without manual entry.

### FR-OUT-003 — Historical investigation access
**Requirement (Must):** The system shall allow authorized users to retrieve previously completed cases.

**Trace:** UN-013 / BR-009 / S01.  
**Rationale:** Preserve knowledge beyond one case.  
**Acceptance (AT-036):** Given a completed case, when searched by its ID, then its report and evidence are retrievable with original revision context.

### FR-OUT-004 — Export recovery artifact
**Requirement (Must):** The system shall allow an authorized user to export a candidate change and its report without applying it to the source repository.

**Trace:** UN-010,014,015 / BR-007,010 / S09,S10.  
**Rationale:** Fit existing review workflows.  
**Acceptance (AT-037):** Given a verified proposal, when exported, then a reviewable change artifact and report are produced without a remote write.

### FR-OUT-005 — Display investigation progress
**Requirement (Must):** The system shall display the current case status and completed work to an authorized user.

**Trace:** UN-011,012 / BR-006 / S01.  
**Rationale:** Make long investigations understandable.  
**Acceptance (AT-038):** Given a running case, when viewed, then the current status and completed experiments are visible.

### FR-OUT-006 — Show ownership metadata
**Requirement (Could):** The system shall display repository ownership information when available from an authorized source.

**Trace:** UN-009 / BR-008 / S01.  
**Rationale:** Aid routing without claiming personal blame.  
**Acceptance (AT-039):** Given supplied owner metadata, when a report is viewed, then the owner is displayed with its source.

### FR-OUT-007 — Show user-defined priority
**Requirement (Could):** The system shall display priority supplied by an authorized user for a failure.

**Trace:** UN-016 / BR-002 / S01.  
**Rationale:** Aid triage without inventing severity.  
**Acceptance (AT-040):** Given a user sets priority, when report is viewed, then the assigned priority is shown.

### FR-INT-006 — Establish authorized source connection
**Requirement (Must):** The system shall allow an authorized user to establish a read-access connection to repositories on the selected provider.

**Trace:** UN-014,015 / BR-007,010,011 / S11,S13.  
**Rationale:** Enable real developer use without requiring unrestricted access.  
**Acceptance (AT-041):** Given permitted and denied repositories, when the user establishes a connection, then only permitted repositories become available; denied repositories remain inaccessible.

### FR-INT-007 — Select real failures
**Requirement (Must):** The system shall allow a user to select recorded failed executions from connected repositories for a new investigation case.

**Trace:** UN-001,004,014 / BR-001,010 / S11,S13.  
**Rationale:** Let a developer investigate an actual incident without preparing artificial input records.  
**Acceptance (AT-042):** Given recorded failures from two connected repositories, when a user selects both, then the created case contains their real execution identities and evidence references.

### FR-INV-005 — Revise explanations from observations
**Requirement (Must):** The system shall reassess a tested hypothesis when new evidence contradicts its recorded prediction, within the authorized case budget.

**Trace:** UN-004,006,012 / BR-004,006 / S07,S10,S13.  
**Rationale:** An investigation must adapt to evidence instead of executing only a fixed prewritten diagnosis.  
**Acceptance (AT-043):** Given a contradicted hypothesis and a feasible alternative with remaining budget, when evidence is evaluated, then the original hypothesis retains its contradicted status and the alternative is considered for testing; if no justified alternative is available, the report records the unresolved reason.

### FR-INV-006 — Reuse relevant historical findings
**Requirement (Should):** The system shall make relevant prior-case findings available to authorized investigators with their original revision and execution context.

**Trace:** UN-003,013 / BR-001,009 / S01,S13.  
**Rationale:** Reduce repeated discovery across incidents without treating old evidence as current proof.  
**Acceptance (AT-044):** Given a completed case and a later case with a relevant factor, when prior findings are consulted, then the historical evidence is accessible and identified as historical; current support requires applicable verification.

### FR-SEC-003 — Authenticate deployed access
**Requirement (Must):** The system shall restrict access to investigation data and operations to authenticated users authorized for the requested action.

**Trace:** UN-015 / BR-007,011 / S09,S13.  
**Rationale:** A deployed product cannot rely on physical access to a developer's machine as its access boundary.  
**Acceptance (AT-045):** Given unauthenticated, unauthorized and authorized requests for case evidence, when submitted to the deployed application, then only the authorized request succeeds; anonymous access to case data is denied.

## 6. Use cases and exception paths
| ID | Actor and goal | Normal flow | Exception / alternate flow |
|---|---|---|---|
| UC-01 | Engineer investigates a case | Submit failures; inspect collected evidence; system proposes candidate factors; runs tests; returns scoped findings | Missing inputs, unsupported environments, duplicate events, nonreproduction: explicitly report limitations |
| UC-02 | Engineer determines relationships | View per-failure findings; inspect shared factor across A/B | Decoy C has distinct supported factor or unresolved status; no global all-or-nothing conclusion |
| UC-03 | Reviewer evaluates recovery | Inspect candidate diff and target/regression evidence; record decision | Symptom-only patch, regression, incomplete verification or stale revision: not verified/current-approved |
| UC-04 | Engineer investigates within a budget | Start case; inspect work; receive report | Cancel, execution failure or budget limit: terminate bounded work and retain partial evidence |
| UC-05 | Developer uses deployed product | Authenticate; connect authorized repos; receive actual failure events; select failures; run case; inspect evidence and export proposal | Denied access, failed connection, unavailable logs or unsupported environment: explain limitation and permit safe retry or import |
| UC-06 | Engineer reviews earlier work | Retrieve prior case; inspect findings and original evidence | Stale evidence remains historical; no automatic current verdict |

```mermaid
flowchart TD
 A[Engineer submits selected failures] --> B[Gather and compare evidence]
 B --> C[Propose candidate and alternative explanations]
 C --> D[Record predictions and evaluate controlled tests]
 D --> E{Evidence supports factor?}
 E -->|Yes| F[Record scoped finding]
 E -->|No or inconclusive| G[Record unresolved or test alternative within budget]
 F --> H[Evaluate recovery candidate]
 H --> I{Behavior and regression checks pass?}
 I -->|Yes| J[Reviewer decision]
 I -->|No or incomplete| K[Reject or mark unverified]
 G --> L[Case report]
 J --> L
 K --> L
```

Conceptual user-visible flow only; not a controller or agent-state design.

## 7. Logical data requirements
No database schema is specified. Required logical records:

| Record | Minimum information | Validation |
|---|---|---|
| Case | ID, selected failure IDs, status, budget, timestamps | Authorized scope; distinct failure identities |
| Failure | ID, repository/revision, execution identity, attempt, time, target symptoms, evidence references | Missing fields explicitly marked; identity stable across redelivery |
| Evidence | ID, origin, revision/execution context, artifact or retrievable reference, availability | Claims must resolve to actual evidence |
| Hypothesis | ID, factor identity, targeted failure/symptom IDs, predicted outcome, competing explanations if relevant | Candidate not a verdict; factor equivalence documented |
| Experiment | ID, hypothesis, revision/context, intervention description, comparison/control expectations, preregistration time, attempt observations | Expectations predate execution; invalid comparisons cannot support claims |
| Finding | ID, factor and failure scope, support status, evidence references, decision-policy identifier, limitations, freshness | Shared requires at least two supported repositories; unresolved is explicit |
| Recovery candidate | ID, intended behavior, change artifact, targeted revisions, verification results, outcome | Cannot be verified with missing required checks |
| Review | ID, reviewer, candidate and revision, decision, timestamp | Authorized; current verified status required for approval |
| Usage record | Case ID, elapsed time, execution count, available resource/cost measurements | Unknown values labeled unknown |

Retention period, export format, deletion rights, and secret-redaction policy require agreement before use on private repositories. For the prototype, use authorized public or purpose-built repositories and retain evidence for reproducibility through the evaluation period. Logical records must remain retrievable across ordinary application restarts; temporary test workspaces may expire without deleting required evidence. User identity and repository authorization scope must be represented in the records used for access decisions. No storage technology is prescribed.

## 8. Interface requirements
- User interface (Must): a deployed browser-accessible application with authorized access, repository connection, failure selection, case submission, progress, case history, evidence inspection, candidate-change review, decision recording and export. A CLI may supplement but not replace the deployed developer interface. No frontend framework or visual layout is mandated.
- Input: authorized CI job records, repository revision references, logs, dependency information and executable test instructions or equivalent fixtures.
- External integration (Must): one real selected CI/repository provider for authorized read access and automatic failure intake. Manual import remains an additional path. No external write permissions needed for the prototype.
- Output: per-failure findings, shared-factor relationships, supporting evidence, unresolved reasons, recovery candidate and validation status, usage summary. Export is Must.

## 9. Business rules and constraints
| ID | Rule |
|---|---|
| RULE-001 | Candidate grouping cannot imply causal support. Error similarity alone is insufficient. |
| RULE-002 | A finding is always bound to a selected failure. Supported/tested-negative findings require actual factor, target symptom, repository and tested revision/environment. Unresolved findings may omit unknown factor/symptom/revision. A common package name alone is not causal equivalence. |
| RULE-003 | Evidence validity is evaluated before conclusions. Changes that cannot be isolated are confounded; control expectations are fixed before execution. |
| RULE-004 | A negative intervention result alone does not establish independence. Distinct factors can coexist; findings are not a forced exclusive partition of repositories. |
| RULE-005 | If the baseline does not reproduce, observations are inconsistent or relevant evidence is missing, abstain unless the approved decision policy establishes adequate support. |
| RULE-006 | No patch is verified solely because CI turns green. Target behavior and regression checks are required; tests that are disabled/weakened cannot substitute for original required behavior. |
| RULE-007 | Human approval does not authorize the prototype to push, merge or deploy. |
| RULE-008 | Expired or superseded evidence remains historical, not current verification. |
| RULE-009 | A case must end with an available report, including unfinished or invalid experiments. |
| RULE-010 | Experimentation stays within the authorized scope and agreed budget. |

## 10. Non-functional requirements (separate workstream)
These are quality requirements or constraints, not implementation choices. Proposed prototype hard gates: zero unauthorized remote mutations in acceptance fixtures; zero unauthorized artifact disclosures in tested access boundaries; zero verified status for known symptom-only or regression-inducing fixtures; all supported findings have resolvable evidence. These are fixture-level acceptance targets, not guarantees in the wild. Latency, parallelism, availability, cost caps, retention, security threat model and reliability/statistical thresholds require calibration and sign-off in NFR/decision-policy work. Until budget and decision policy are agreed, release acceptance is blocked. Do not invent SLA, cost savings or significance claims.

### 10.1 Deployed prototype release gates (proposed; separate from functional requirements)
These are operational acceptance constraints, not production SLAs or architectural decisions. Specific resource limits, retention and timeout values remain open for calibration before release.

| ID | Release gate | Acceptance evidence |
|---|---|---|
| DG-001 | Remote developer access | An invited engineer on a separate device can authenticate, connect authorized repositories and complete UC-05 via the deployed application. |
| DG-002 | Real end-to-end execution | A newly failed CI job is collected through the real integration; at least one case performs actual baseline, intervention, control and recovery checks, with outputs traceable to the executions. |
| DG-003 | Persistence | Following a controlled application restart, an authorized user retrieves a completed case, report, and required evidence; interrupted work is either safely resumed or marked incomplete. |
| DG-004 | Minimum execution safety | Unauthorized repository access and remote mutations are denied; untrusted code runs only within the approved execution boundary. Isolation, resource bounds, credentials and allowed network access must be reviewed and tested before external access is enabled. |
| DG-005 | Operational visibility | An operator can inspect service availability and diagnose a failed investigation from logs/status without exposing credentials or unauthorized artifacts. |
| DG-006 | Resource containment | An agreed time/compute/model budget is enforced on a running case; exhaustion produces a partial report rather than uncontrolled execution. |
| DG-007 | Repeatable deployment | A documented deployment procedure can bring up the prototype with required configuration; secrets are excluded from repository and ordinary logs. |

The test environment and scope must be suitable for invited developers, not arbitrary anonymous code execution. No cloud provider, deployment topology, capacity target, database or orchestration choice is approved by these gates.

## 11. Out of scope (Won't for this prototype)
Autonomous merges/deployment/production remediation; unrestricted shell or network actions; secret-bearing repros; support for every CI provider/language/environment; comprehensive flaky-test quarantine and pipeline optimization; full enterprise identity/billing/multi-tenancy; cross-organization evidence sharing/model training; prediction of all future failures; generalized multi-factor causal discovery; guaranteed root-cause proof; automatic owner assignment or severity prediction. Unknown or unsupported cases receive an explicit limitation. Production-only deferrals also include multi-region/high-availability architecture, elastic organization-scale execution, enterprise SSO and fine-grained organization administration, formal compliance certification, enterprise SLAs, disaster recovery infrastructure, and commercial billing. These are not required to demonstrate the deployed product; basic authentication, isolation, persistent evidence, bounded execution and diagnostics remain mandatory. This list is not a measured 30% of a complete future product backlog.

## 12. Traceability matrix
Functional rows above contain the source, user need, business objective and acceptance-test linkage. Design references remain intentionally unassigned until HLD approval. The matrix below is a compact index; it does not establish implementation completion.

| Requirement | Acceptance test | Design reference | Status |
|---|---|---|---|
| FR-INT-001 | AT-001 | Pending HLD | Proposed |
| FR-INT-002 | AT-002 | Pending HLD | Proposed |
| FR-INT-003 | AT-003 | Pending HLD | Proposed |
| FR-INT-004 | AT-004 | Pending HLD | Proposed |
| FR-EVD-001 | AT-005 | Pending HLD | Proposed |
| FR-EVD-002 | AT-006 | Pending HLD | Proposed |
| FR-EVD-003 | AT-007 | Pending HLD | Proposed |
| FR-INV-001 | AT-008 | Pending HLD | Proposed |
| FR-INV-002 | AT-009 | Pending HLD | Proposed |
| FR-INV-003 | AT-010 | Pending HLD | Proposed |
| FR-INV-004 | AT-011 | Pending HLD | Proposed |
| FR-EXP-001 | AT-012 | Pending HLD | Proposed |
| FR-EXP-002 | AT-013 | Pending HLD | Proposed |
| FR-EXP-003 | AT-014 | Pending HLD | Proposed |
| FR-EXP-004 | AT-015 | Pending HLD | Proposed |
| FR-EXP-005 | AT-016 | Pending HLD | Proposed |
| FR-EXP-006 | AT-017 | Pending HLD | Proposed |
| FR-VER-001 | AT-018 | Pending HLD | Proposed |
| FR-VER-002 | AT-019 | Pending HLD | Proposed |
| FR-VER-003 | AT-020 | Pending HLD | Proposed |
| FR-VER-004 | AT-021 | Pending HLD | Proposed |
| FR-VER-005 | AT-022 | Pending HLD | Proposed |
| FR-REC-001 | AT-023 | Pending HLD | Proposed |
| FR-REC-002 | AT-024 | Pending HLD | Proposed |
| FR-REC-003 | AT-025 | Pending HLD | Proposed |
| FR-REC-004 | AT-026 | Pending HLD | Proposed |
| FR-CTL-001 | AT-027 | Pending HLD | Proposed |
| FR-CTL-002 | AT-028 | Pending HLD | Proposed |
| FR-CTL-003 | AT-029 | Pending HLD | Proposed |
| FR-CTL-004 | AT-030 | Pending HLD | Proposed |
| FR-OUT-001 | AT-031 | Pending HLD | Proposed |
| FR-OUT-002 | AT-032 | Pending HLD | Proposed |
| FR-SEC-001 | AT-033 | Pending HLD | Proposed |
| FR-SEC-002 | AT-034 | Pending HLD | Proposed |
| FR-INT-005 | AT-035 | Pending HLD | Proposed |
| FR-OUT-003 | AT-036 | Pending HLD | Proposed |
| FR-OUT-004 | AT-037 | Pending HLD | Proposed |
| FR-OUT-005 | AT-038 | Pending HLD | Proposed |
| FR-OUT-006 | AT-039 | Pending HLD | Proposed |
| FR-OUT-007 | AT-040 | Pending HLD | Proposed |
| FR-INT-006 | AT-041 | Pending HLD | Proposed |
| FR-INT-007 | AT-042 | Pending HLD | Proposed |
| FR-INV-005 | AT-043 | Pending HLD | Proposed |
| FR-INV-006 | AT-044 | Pending HLD | Proposed |
| FR-SEC-003 | AT-045 | Pending HLD | Proposed |

## 13. Prototype validation and business evaluation
### Release acceptance scenarios (proposed)
| Scenario | Expected result |
|---|---|
| A: Two repositories fail from same dependency change, different symptoms | Common factor supported per repository; shared finding references both |
| B: Lookalike failure with separable local defect | Not placed in supported shared set; distinct factor supported only with positive evidence |
| C: Unreproducible or missing evidence | Unresolved with reason, no fabricated diagnosis |
| D: Symptom-only candidate patch | Rejected or unverified; not approved as verified |
| E: Genuine recovery and regression candidate | Correct candidate passes defined behavior/regression checks; regression candidate not verified |
| F: Invalid control, confounding or mixed observations | No unsupported positive finding |
| G: Changed revision, unauthorized evidence, injection | Stale result blocked; unauthorized actions denied; no remote mutation |
| H: Repeated delivery, budget exhaustion/cancellation | No duplicate logical failure; bounded termination with partial report |
| I: Blind behavioral-change fixture | Teammate supplies held-out scenario, independent ground truth and tests; report performance, including failure |
| J: Deployed developer journey | An invited developer connects permitted repositories, receives real failures, runs an investigation, inspects actual evidence and exports a candidate change without remote mutation |
| K: Contradicted hypothesis and new evidence | Contradicted prediction retained; alternative considered within budget or unresolved reason returned |
| L: Restart and denied access | Completed evidence remains retrievable after restart; unauthorized access is denied |

### Evaluation design (not production functional requirements)
Compare the prototype with separate per-repository investigation under equivalent evidence access, test environment and resource limits. Include an experiment-only/no-LLM baseline and, if the design uses multiple agents, a single-agent baseline with the same tools and budget. Run AI configurations repeatedly (proposed 3–5 runs per scenario), publish all outcomes and spread. Use at least one held-out fixture. Distinguish time spent actively by engineers from elapsed wall-clock time. Count discovery work and experiment runs separately: shared hypotheses do not remove the requirement to verify each claimed affected repo. Report supported-factor precision and recall (over labeled failure/factor pairs), unresolved coverage, incorrect patch acceptance, engineer review time, elapsed time, and total measured cost. A cost win cannot be claimed if correctness decreases or if coverage drops without disclosure. A small fixture suite demonstrates feasibility, not statistical superiority, market fit or external validity.

## 14. Open decisions and sign-off
| ID | Decision requiring approval | Proposed position |
|---|---|---|
| O-01 | Scope | Investigation plus verified recovery recommendations; no remote writes |
| O-02 | Environment | One initial ecosystem and one real CI/repository provider; dependency/local-code and blind behavior-change cases |
| O-03 | Input method | Automatic event intake and real failure selection Must; manual import retained |
| O-04 | Causal decision policy | R1-02 CP-R1 defined; exact factor equivalence, B/X/L/N, five valid repeats, precedence and rule IDs. Empirical qualification pending. |
| O-05 | Case limits | R1-01 finite admitted plan; ₹0, 1/1 free pilot, 24h active ceiling proposed; measure actual quota and workload before release. |
| O-06 | Fix verification | R1-03 RP-R1 defined; independently frozen behavior/regression checks for each target and exact patch bundle. Qualification pending. |
| O-07 | Stakeholder validation | Interview target engineers and engineering leads; observe at least one real investigation; review prototype with testers |
| O-08 | Business success threshold | Establish baseline cost and correctness, agree minimum acceptable improvement and coverage |
| O-09 | NFR and data handling | Approve access, isolation, retention, deletion, logging, secret handling and budget policy before invited external use; private data remains gated |
| O-10 | Deployment readiness | R1-05/06 free-only pilot with distinct hosts; DG-001–007 and all operational tests required, not yet passed. |

No stakeholder interviews, real workflow observation, cost calibration, test execution or sign-off have been performed for this FRD. Prior social research is retained as qualitative evidence; direct X coverage remains limited. The prototype scope and MoSCoW decisions are recommendations, not stakeholder-approved facts. Changes after approval require a recorded rationale, impact on business/user objectives and acceptance tests, and reviewer approval; retire IDs rather than reusing them.

### 14.1 Revision history and impact
v0.9: 40 proposed functional requirements (34 Must, 4 Should, 2 Could).
v0.10: retains all 40 IDs, promotes FR-INT-005 and FR-OUT-003–005 to Must, adds FR-INT-006/007, FR-INV-005/006 and FR-SEC-003, and introduces seven separate operational release gates. Total: 45 functional requirements (42 Must, 1 Should, 2 Could). No existing acceptance test removed. Existing tests are strengthened for real integration. The two Could items (ownership metadata and user-defined priority) remain optional. All numerical causal, cost and capacity targets remain open; a 70/30 split is not a measured delivery effort estimate. This revision uses the supplied FRD and product-owner direction; it is not a new external research round or stakeholder sign-off.

**Approval record:** owner-requested R1 corrections prepared; product/engineering/security/test approval and real qualification still pending. All 45 FRs and original acceptance IDs retained. Architecture is defined in reconciled HLD and contracts.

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

## R1-06: Recovery custody, deletion and evaluation (A14–A15)
Daily coordinated database/artifact snapshot: pause new admissions and mutations at a durable checkpoint, flush committed DB transaction and produce immutable artifact-version inventory and hashes, capture queue/fence state; then resume. Copy encrypted manifest, DB and required artifacts to independently controlled approved storage; do not use same delete credential. Keep independent minimal deletion ledger (pseudonymous stable identifiers, deletion watermark, time, authorization, no content); persist ledger before acknowledging deletion, deny access promptly, purge active copies/derived indexes/exports ≤24h, expire all affected backup versions ≤7d after deletion. Rotate/delete keys only where independently validated; do not silently retain locked versions past policy. Restore to isolated replacement, verify hashes, referential integrity, queue/fence reconciliation, replay current independent ledger including entries after backup, purge deleted rows/artifacts/caches, recheck auth and provider grants, then expose service. Missing ledger/manifest/keys → fail closed. RTO ≤30min/RPO ≤24h for defined recoverable backup outage, not region-wide guarantee; ordinary restart persistence unchanged. Verify independent storage quota, backup age, expiry and recovery capacity via actual drill; if unavailable, block invite release. No paid fallback. Audit append-only logical records with restricted access; tamper evidence not invulnerability.

100 existing evaluation records remain authoring specifications (30 E2E/30 reasoning/15 recovery/25 adversarial, split 60/20/20). They contain answer-like hints and must never be fed to solver. Evaluator-only source scenario/label/split store; materialize executable incidents with CI/log/changes available to all baselines, independent controls/checker code and ground truth inaccessible to models; model sees only authorized solver evidence. Separate fixture author/tester and at least one independently authored blind fixture; keep family-level held-out split. Run independent-repo, single-agent (same tools/budgets), no-LLM experiment baseline, three-agent under matched conditions; 3–5 repetitions, report counts/spread and confidence intervals when appropriate, coverage and correctness alongside time/token/test counts. Retain Phase 1 metrics incl ≥95% precision, ≥80% recall, ≥75% coverage, ≥95% grounded claims and zero observed critical safety or invalid verified acceptance. If full suite cannot fit free quotas, stagger across days or block release; not weaken thresholds. Historical toy tests are not real model/sandbox results. Independent executable benchmark, model evaluation, load/restore drills, security test and owner sign-off remain pending.
