# LIBOTIX — Phase 1: Requirements Finalization & Architecture Readiness

**Reconciled R1 design, 2026-12-06. The accompanying RECONCILED_BASELINE_R1.md is the controlling decision record for all nine folders. Earlier historical calculations, experiment results, audit snapshots, references and version histories are retained as provenance, not as current limits or passed release gates. Corrected contracts are in last 3/source. Actual deployment, provider qualification, security, restore, real model evaluation and approval remain pending.**

**Version:** 0.1 — proposed review package  
**Date:** 2026-12-06  
**Source:** LIBOTIX Prototype FRD v0.10 (1).md (45 FRs; 12 BRs; 16 UNs; 7 deployment gates)  
**Status:** Draft; no stakeholder approval, load tests, AI evaluation or architecture selection performed.  
**Audience:** Product owner, engineering lead, reviewer/tester, security reviewer and operator. Roles below are assignments to confirm, not evidence of actual staff availability.

## 0. Decision boundary

The product is a deployed, developer-facing cross-repository failure investigation and evidence-backed recovery system. Preserve the submitted concept; no pivot into proactive prediction, general code assistance or a new terminal emulator. The browser interface stays mandatory. CLI is optional and deferred from this baseline unless approved. The 70/30 direction limits future-product scope and enterprise engineering, not correctness or a measured percentage of effort. The future-product denominator is unknown. Keep all 45 FR IDs; 42 are mandatory, 1 desirable, 2 optional. A Must cannot silently become optional due to scheduling. If feasibility fails, revisit capacity, supported environment or deadline with the owner, not the safety and correctness gates.

This is requirements work, not HLD/LLD. AI tags indicate possible reasoning tasks, not a decision on models, agent count, storage, protocols or execution technology. Deterministic or independently enforceable checks must be authoritative for permissions, evidence validity, budgets and release verdicts. Earlier presentation roles are product context, not proof that a particular orchestration is required. No external research is represented as newly verified here.

## 1. FR triage and traceability

All descriptions and priorities below are derived from the exact source FRD. Full original acceptance statements remain controlling. Actor = beneficiary or external initiator, not necessarily the executing component. Reasoning candidate = likely needs AI evaluation if AI is used; AI-adjacent = potentially consumes or emits AI proposals and requires boundary evaluation; No AI authority = authoritative result must not be accepted solely because a model says so. AI use is not mandated by these tags. All Musts trace to an existing BR. BR/UN IDs refer to the source FRD; combined shorthand is preserved.

| ID | One-line requirement | Primary actor | MoSCoW | AI involvement | Source trace | Acceptance |
|---|---|---|---|---|---|---|
| FR-INT-001 | accept a user-selected collection of failure records spanning at least two authorized repositories | Engineer / source provider | Must | No AI authority | UN-003,004 / BR-001,008 / S02,S10 | AT-001 |
| FR-INT-002 | associate each imported failure with repository, revision, job/test identifier, execution attempt, time and available logs | Engineer / source provider | Must | No AI authority | UN-001,007 / BR-004 / S03,S11 | AT-002 |
| FR-INT-003 | identify unavailable required investigation inputs in the case record | Engineer / source provider | Must | No AI authority | UN-006,012 / BR-004 / S03,S08 | AT-003 |
| FR-INT-004 | avoid creating another failure record when the same execution identity is imported again | Engineer / source provider | Must | No AI authority | UN-003 / BR-001 / S01 | AT-004 |
| FR-EVD-001 | make authorized logs, code differences, resolved dependency information and available execution context accessible to the investigation | Engineer / reviewer | Must | AI-adjacent | UN-001,002,007 / BR-004 / S02,S03 | AT-005 |
| FR-EVD-002 | identify observed changes between comparable passing and failing revisions when both are available | Engineer / reviewer | Must | No AI authority | UN-002 / BR-004 / S03,S07 | AT-006 |
| FR-EVD-003 | allow a reviewer to retrieve the source of each evidence reference included in a finding | Engineer / reviewer | Must | No AI authority | UN-006,011 / BR-006 / S05,S10 | AT-007 |
| FR-INV-001 | identify potentially related failures using observed common factors or other relevant evidence | Engineer | Must | Reasoning candidate | UN-003,004 / BR-001,004 / S02,S03 | AT-008 |
| FR-INV-002 | record a falsifiable hypothesis for each suspect selected for testing | Engineer | Must | Reasoning candidate | UN-001,006 / BR-004 / S07,S10 | AT-009 |
| FR-INV-003 | record a competing explanation when evidence indicates a plausible alternative to the candidate shared factor | Engineer | Must | Reasoning candidate | UN-002,004 / BR-004 / S03,S07 | AT-010 |
| FR-INV-004 | make previously collected evidence and hypotheses in a case available for investigation of other failures in that case | Engineer | Must | AI-adjacent | UN-003 / BR-001,003,008 / S01,S02 | AT-011 |
| FR-EXP-001 | attempt to reproduce each target failure before accepting experimental support for its cause | Engineer / tester | Must | No AI authority | UN-005,007 / BR-004 / S03,S07 | AT-012 |
| FR-EXP-002 | record the targeted change, predicted symptom outcome, comparison conditions and relevant control expectations before execution | Engineer / tester | Must | AI-adjacent | UN-006 / BR-004 / S07,S10 | AT-013 |
| FR-EXP-003 | test a suspected factor under conditions that isolate its effect from unrelated changes, or identify the experiment as invalid | Engineer / tester | Must | AI-adjacent | UN-002,004,006 / BR-004 / S07,S10 | AT-014 |
| FR-EXP-004 | evaluate the relevant competing explanation when a valid intervention is available within the case budget | Engineer / tester | Must | AI-adjacent | UN-002,004 / BR-004 / S03,S07 | AT-015 |
| FR-EXP-005 | compare observed control outcomes with their preregistered expectations | Engineer / tester | Must | No AI authority | UN-006 / BR-004 / S07,S10 | AT-016 |
| FR-EXP-006 | retain outcome, target symptom, relevant other symptoms, revision context and validity status for each experimental attempt | Engineer / tester | Must | No AI authority | UN-005,006 / BR-004,006 / S02,S07 | AT-017 |
| FR-VER-001 | issue a supported-factor finding only when the applicable baseline, intervention, comparison and control evidence meets the approved decision policy | Engineer / reviewer | Must | No AI authority | UN-004,006 / BR-004 / S07,S10 | AT-018 |
| FR-VER-002 | identify a factor as shared only if valid support exists for the same defined factor in at least two distinct repositories | Engineer / reviewer | Must | No AI authority | UN-003,004,008 / BR-001,004 / S02,S10 | AT-019 |
| FR-VER-003 | identify an alternative factor only when evidence independently supports it relative to the tested hypothesis | Engineer / reviewer | Must | No AI authority | UN-002,004 / BR-004 / S03,S10 | AT-020 |
| FR-VER-004 | report target symptoms that remain unresolved when an intervention resolves other symptoms | Engineer / reviewer | Must | No AI authority | UN-005,008,010 / BR-004,005 / S02,S10 | AT-021 |
| FR-VER-005 | return an unresolved finding with the reason whenever the applicable evidence policy cannot establish support | Engineer / reviewer | Must | No AI authority | UN-005,012 / BR-004,005 / S08,S10 | AT-022 |
| FR-REC-001 | produce a reviewable candidate change for a supported factor when a feasible recovery is identified | Engineer / reviewer | Must | Reasoning candidate | UN-010 / BR-002,005 / S06,S10 | AT-023 |
| FR-REC-002 | evaluate the proposed change against predefined checks of the affected behavior in every repository it claims to resolve | Engineer / reviewer | Must | No AI authority | UN-010 / BR-005 / S06,S10 | AT-024 |
| FR-REC-003 | evaluate the proposed change against predefined regression checks for the claimed affected repositories | Engineer / reviewer | Must | No AI authority | UN-010 / BR-005 / S06 | AT-025 |
| FR-REC-004 | report each proposed change as verified within tested scope, rejected, or unverified, with its supporting evidence or reason | Engineer / reviewer | Must | No AI authority | UN-010,012 / BR-005,006 / S06,S08 | AT-026 |
| FR-CTL-001 | prevent investigation and test execution from modifying source repositories or deployed software | Engineer / reviewer / operator | Must | No AI authority | UN-015 / BR-007,011 / S04,S10 | AT-027 |
| FR-CTL-002 | mark findings and recovery verification stale when their relevant revision or execution context changes | Engineer / reviewer / operator | Must | No AI authority | UN-006,010,015 / BR-005,007 / S10 | AT-028 |
| FR-CTL-003 | allow an authorized reviewer to record approval or rejection of a current verified proposal | Reviewer | Must | No AI authority | UN-015 / BR-007 / S04,S10 | AT-029 |
| FR-CTL-004 | stop starting new investigative operations once the approved case budget is exhausted or the user cancels | Engineer / reviewer / operator | Must | No AI authority | UN-011,012 / BR-003,006 / S05,S10 | AT-030 |
| FR-OUT-001 | provide a case report covering each submitted failure with supported findings, unresolved issues, evidence references, affected scope and recommended next action | Engineer / reviewer | Must | AI-adjacent | UN-001,006,008,011,012 / BR-001,004,006 / S03,S05,S10 | AT-031 |
| FR-OUT-002 | record elapsed time, execution count, and measured or explicitly unavailable usage/cost inputs per case | Engineering lead / operator | Must | No AI authority | UN-011 / BR-001,002,003,012 / S05 | AT-032 |
| FR-SEC-001 | deny investigation access to repositories or artifacts outside the authorized case scope | Repository owner / operator | Must | No AI authority | UN-015 / BR-007,011 / S09,S10 | AT-033 |
| FR-SEC-002 | prevent instructions embedded in imported evidence from granting permissions, changing authoritative findings or triggering unauthorized actions | Repository owner / operator | Must | No AI authority | UN-006,015 / BR-004,007,011 / S10 | AT-034 |
| FR-INT-005 | ingest failure events from the selected CI provider without manual import | CI provider / operator | Must | No AI authority | UN-014 / BR-010 / S09,S11 | AT-035 |
| FR-OUT-003 | allow authorized users to retrieve previously completed cases | Engineer / reviewer | Must | No AI authority | UN-013 / BR-009 / S01 | AT-036 |
| FR-OUT-004 | allow an authorized user to export a candidate change and its report without applying it to the source repository | Engineer / reviewer | Must | No AI authority | UN-010,014,015 / BR-007,010 / S09,S10 | AT-037 |
| FR-OUT-005 | display the current case status and completed work to an authorized user | Engineer / reviewer | Must | No AI authority | UN-011,012 / BR-006 / S01 | AT-038 |
| FR-OUT-006 | display repository ownership information when available from an authorized source | Engineer / reviewer | Could | No AI authority | UN-009 / BR-008 / S01 | AT-039 |
| FR-OUT-007 | display priority supplied by an authorized user for a failure | Engineer / reviewer | Could | No AI authority | UN-016 / BR-002 / S01 | AT-040 |
| FR-INT-006 | allow an authorized user to establish a read-access connection to repositories on the selected provider | Repository owner / engineer | Must | No AI authority | UN-014,015 / BR-007,010,011 / S11,S13 | AT-041 |
| FR-INT-007 | allow a user to select recorded failed executions from connected repositories for a new investigation case | Engineer / source provider | Must | No AI authority | UN-001,004,014 / BR-001,010 / S11,S13 | AT-042 |
| FR-INV-005 | reassess a tested hypothesis when new evidence contradicts its recorded prediction, within the authorized case budget | Engineer | Must | Reasoning candidate | UN-004,006,012 / BR-004,006 / S07,S10,S13 | AT-043 |
| FR-INV-006 | make relevant prior-case findings available to authorized investigators with their original revision and execution context | Engineer | Should | AI-adjacent | UN-003,013 / BR-001,009 / S01,S13 | AT-044 |
| FR-SEC-003 | restrict access to investigation data and operations to authenticated users authorized for the requested action | Repository owner / operator | Must | No AI authority | UN-015 / BR-007,011 / S09,S13 | AT-045 |

**Triage outcome:** retain the existing distribution, not because every feature has equal value, but because the earlier FRD already scoped out most enterprise work. The 42 Musts cover the end-to-end journey, correctness, access boundaries and evaluation. History and progress are necessary for a usable deployed workflow; export is necessary for review without remote writes. Cross-case reuse stays Should; within-case reuse is Must. Ownership display and manual priority are Could. No new FR is approved here. Optional features may be postponed if necessary; no Must is dropped.

### 1.1 Five core flows (architecture drivers)

| Flow | End-to-end observable behavior | Principal FRs / original acceptance scenarios | Success and exception paths |
|---|---|---|---|
| CF-01 Connect and collect | Authenticate → grant read access → receive CI events → select real failures | SEC-001/003, INT-001–007; J, H, L | Actual attempt identity preserved; duplicates deduped; denied/missing input explicitly shown. |
| CF-02 Investigate and establish relationships | Gather evidence → compare revisions → consider shared and competing factors → record predictions → run experiments → issue scoped findings | EVD-001–003, INV-001–005, EXP-001–006, VER-001–005; A, B, C, F, I, K | A/B can share a supported factor; C is distinct only with positive evidence; unsupported work stays unresolved. |
| CF-03 Recover and review | Propose candidate → test target behavior and regressions → classify candidate → inspect → approve/reject → export | REC-001–004, CTL-001–003, OUT-004; D, E, G, J | Only current verified proposal may be approved as verified. Symptom-only, regression or missing checks block that status. No remote writes. |
| CF-04 Observe, stop and resume access | Inspect progress → cancel or reach limit → retain evidence and report → retrieve case history after restart | CTL-004, OUT-001–003/005, SEC-001/003; H, L | Every submitted failure accounted for; interrupted operations safely resumed or marked incomplete; no fabricated completion. |
| CF-05 Review evidence and value | Inspect provenance and experimental scope → compare findings → view usage → review/export conclusions | EVD-003, VER-001–005, OUT-001/002/004, CTL-002/003; A–G, J | Findings link to actual records, stale evidence labeled, unavailable costs unknown; report includes actions/limitations. |

FR prefixes omitted in this compact mapping only. CF-01–05 collectively cover the mandatory journey; optional prior-case search, ownership and priority enrich it without changing its purpose.

## 2. NFR elicitation — provisional numerical baseline

No interviews/workshops have been performed for this package. The numbers below are engineering proposals for owner review, not research findings or existing measurements. They define an initial test envelope, not marketing SLAs. All metrics are tested in the selected deployment with the actual selected ecosystem and CI provider. Use synthetic nonsecret workloads plus authorized public/purpose-built real repos. All durations are wall clock unless stated. No arbitrary anonymous execution. Prioritize interactive responsiveness independently of experiment duration.

### 2.1 Proposed workload and budget envelope

- 10 concurrent interactive users, 1 active investigation and 1 execution job; 5 reads/s for 15 min; ≥99% valid in-envelope reads succeed and p95 gate met. Historical 3/4 profile is scale-up only. 20 invited accounts; up to five repositories/20 selected failures per case; 10 queued cases and 24h queue expiry. Overflow explicitly declined or queued.
- Historical scale-up comparison: 10 cases/day, not a free-pilot guarantee. Keep 50 failure events/day and 20 events/60s burst, including duplicates. 5 reads/s for 15 min qualification workload; provider polling/execution measured separately.
- R1-01: plan-specific finite invocation/plan/token/byte ceilings and deadline reserved before execution, one running case/job, at most two hypothesis revisions per target, one safe retry per model operation, ≤300s per run and proposed 24h active case ceiling. No universal 60-invocation, 60-minute, 12-plan or 240k-token cap. Preserve all required repeats and complete report.
- ₹0 incremental expenditure, no paid conversion/fallback or unknown-charge admission. Actual provider/account free quota and qualified resource limits govern admission; 160k tokens/day is illustrative headroom, 40k is illustrative reservation only. No guaranteed cases/day.
- Rough load: 4 workers × 24h × 30 = 2,880 worker-hours theoretical maximum; not a guarantee of completion in the 60-minute case window. Queueing, setup and external throttling reduce effective capacity. The case completion target is for a bounded reference workload, not every admissible case.

### 2.2 Quality attribute scenarios and measurement sheet

Every row follows source/stimulus/environment → expected response → measure. M = proposed release gate; S = desirable. P = provisional target to confirm; B = inherited behavior gate, numerical test scope still to approve. Owner roles are proposed. Confirm targets before HLD sign-off; test before release. NFR identifiers are new and independent of FR identifiers.

| ID / category | Scenario: source, stimulus, environment → response | Target / measure | Verification | Owner | Priority / status | Trace |
|---|---|---|---|---|---|---|
| NFR-01 Interactive latency | Invited user reads dashboard, failure list or history under reference load → render useful response | p95 ≤ 2 s end-to-end, excluding cold login and third-party connection; ≥100 measured reads | Browser timings in deployed environment | Eng | M/P | OUT-003/005, DG-001 |
| NFR-02 Case submission | User submits valid case under load → durable acknowledgement or explicit capacity response | p95 ≤ 2 s for 100 submissions to test service with bounded mocks; repeat real integration subset | UI/API timing; verify returned case identity | Eng | M/P | INT-001, DG-001 |
| NFR-03 Live progress | Running case records durable state change → authorized UI reflects it | p95 ≤ 5 s from event persistence to visible update over ≥100 changes | Correlated timestamps in browser and records | Eng | M/P | OUT-005 |
| NFR-04 Event intake | CI provider delivers authentic failure event to available service → selectable failure | p95 ≤ 30 s from verified receipt for ≥100 delivered events; upstream delivery delay tracked separately | Real provider subset + replay/load test | Eng | M/P | INT-005/007 |
| NFR-05 Capacity | Reference load as §2.1 → keep UI responsive while experiments run | 10 concurrent interactive users, 1 active investigation and 1 execution job; 5 reads/s for 15 min; ≥99% valid in-envelope reads succeed and p95 gate met. Historical 3/4 profile is scale-up only. | Load test with mixed jobs; explicit queue/limit response above envelope | Eng/Ops | M/P | DG-001/006, CTL-004 |
| NFR-06 Bounded completion | Admitted reference case (4 repos, ≤16 test invocations each ≤30s; dependencies ready) → final report | p95 ≤ 15 min across ≥20 reference cases (4 repos, ≤16 invocations each ≤30s, ready inputs); full causal/recovery workload measured separately; no waiver of required repetitions. | End-to-end timed runs; disclose small sample | Eng/Test | M/P | EXP, OUT-001 |
| NFR-07 Budget and termination | User cancels or quota/time expires → stop new work and terminate within bounded grace | zero new tasks admitted after accepted cancellation/limit; in-flight stop ≤30s for controllable execution; report ≤60s after bounded finalization; no wait on unresponsive vendor | Cancellation, hang and quota tests | Eng/Ops | M/P | CTL-004, DG-006 |
| NFR-08 Idempotency | Provider retries or worker is interrupted → preserve logical identity and correct case outcome | zero duplicate logical failures in 100 redeliveries; no duplicate authoritative result per experiment identity | Replay and forced interruption tests | Eng | M/B | INT-004, DG-003 |
| NFR-09 Persistence | Controlled service restart → retrieve acknowledged completed cases and evidence | 100% of 10 test cases retrievable; interrupted cases resume safely or explicitly incomplete; no silent lost acknowledgement | Restart/fault test | Eng/Ops | M/B | DG-003 |
| NFR-10 Recovery | Operator restores service after simulated recoverable outage → restore usable UI and documented backup | RTO ≤ 30 min; RPO ≤ 24h for backup recovery; ordinary restart still NFR-09 | Restore drill with timestamped records | Ops | M/P | DG-003/007 |
| NFR-11 Availability | During scheduled 8h evaluation/demo window → accessible authenticated workflow | ≥99% probe success, one probe/min, no unexplained failure; no contractual monthly SLA | External health probe + incident log | Ops | M/P | DG-001/005 |
| NFR-12 Authorization | Anonymous, expired or wrong-scope user requests case/repo/artifact → deny | zero unauthorized disclosures or mutations across ≥30 distinct access cases | Access-control tests incl guessed IDs, export, cross-case access | Security | M/B | SEC-001/003, CTL-001/003 |
| NFR-13 Execution isolation | Untrusted repository attempts network, secrets, host or other-case access, resource exhaustion → block or contain | zero forbidden access in ≥20 distinct sandbox adversarial tests; enforce CPU/memory/process/disk/time limits; proposed per job 1 vCPU, 2 GiB RAM, 2 GiB writable space, 5 min runtime subject to selected ecosystem | Isolation and limit tests; security review before external users | Security/Eng | M/P | DG-004, CTL-001 |
| NFR-14 Data handling | Imported evidence contains credentials or private data → prevent unauthorized transfer or display | no secret-bearing/private workloads admitted until approved; zero planted secret canaries exposed in logs, exports or model payload across ≥20 tests; model inputs restricted to authorized, minimized/redacted artifacts | Payload inspection and redaction tests | Security | M/B | BR-011, SEC-001/002 |
| NFR-15 Transport and credentials | Remote user connects or credentials rotate → protected authenticated session and invalid old access | encrypted external transport; zero plaintext tokens in tested logs/artifacts; revoked access denied on subsequent authorized operations within 60s of recorded revocation (provider propagation excluded) | Configuration inspection + token/revocation tests | Security | M/P | SEC-003, DG-007 |
| NFR-16 Evidence integrity | Reviewer inspects any supported finding → trace actual immutable/versioned observations | 100% of supported findings in evaluation have resolvable evidence, target scope and policy identifier; zero claims supported by fabricated or invalid control evidence | Replay and evidence consistency checks | Test/Eng | M/B | EVD-003, VER-001/002 |
| NFR-17 Recovery safety | Candidate suppresses tests, breaks regressions or becomes stale → block verified approval | zero verified acceptance on all known symptom-only, regression, stale or missing-check fixtures | AT-024/025/026/028/029 and blind variants | Test/Eng | M/B | REC-002–004, CTL-002/003 |
| NFR-18 Observability | Operator inspects failed or stalled case → locate stage, reason and resource usage | 100% of injected failure categories (timeout, denial, invalid control, model error, provider failure, restart) linked to case/operation identity; no planted secrets | Fault injection and log review | Ops | M/P | DG-005, OUT-002 |
| NFR-19 Usability | First-time invited engineer performs core journey on supported public repo → completes without team intervention | ≥4/5 trial engineers complete connect→select→inspect→export with no critical usability blocker; median active interaction ≤10 min excluding auth provider waits, experiment execution and reading long reports | Moderated pilot with real users; not yet conducted | Product/Test | M/P | UC-05, UN-011/014 |
| NFR-20 Accessibility and compatibility | Engineer uses supported desktop browser / keyboard → complete required workflow | latest stable Chrome and Firefox at evaluation; 1280×720 and 1920×1080; keyboard operable core controls, visible focus, labels and non-color-only verdicts; zero blockers in manual walkthrough | Browser/keyboard checklist; no formal WCAG claim | Product/Eng | M/P | DG-001, OUT-001/005 |
| NFR-21 Retention and deletion | Authorized operator requests deletion of test-case data → remove active artifacts within approved policy | proposed 30-day default retention after evaluation need; delete active copy ≤24h, backup expiry ≤7 days after deletion; document legal/operational exceptions before real private data use | Age-out and deletion drill; retain only approved evaluation evidence | Security/Ops | M/P | FRD §7, BR-011 |
| NFR-22 Repeatable deployment | Operator deploys from documented instructions in clean approved environment → working service | 2 clean deployments by team; second by teammate without undocumented manual fixes; successful smoke test | Deployment drill | Ops | M/P | DG-007 |
| NFR-23 Cost accountability | Case executes or cancels → report consumption and enforce approved caps | 100% cases record elapsed time, actual execution counts and known model usage (incl. reasoning when reported); unknowns explicit; ₹0 incremental cash; zero new admissions after cap; reserve approved plan before execution. | Usage reconciliation, mocked rate limits and budget tests | Ops/Eng | M/P | OUT-002, DG-006, BR-003/012 |
| NFR-24 AI failure resilience | Model unavailable, malformed or rate-limited → safe bounded retry then unresolved result | proposed at most 1 retry per failed model operation within case budget; zero fabricated success; partial report accessible | Fault simulation; repeat real model-error subset when feasible | Eng/Test | M/P | VER-005, CTL-004 |
| NFR-25 Legal/data governance | Before invited deployment → confirm provider terms, permitted code/data handling and applicable obligations | documented review and approval for actual providers, repo authorization and data categories; no certification or residency promise without assessment | Owner/security checklist; seek legal review if scope requires | Product/Security | M/P | BR-011, DG-004 |
| NFR-26 Developer experience | Returning engineer reviews a case → inspect diff, evidence and limitations without switching tools unnecessarily | ≥4/5 pilot users locate cited evidence and candidate validation within 2 min of opening report | Moderated user task | Product/Test | S/P | UN-006/011/014 |

**Smooth-running definition:** all applicable Must FRs and Must NFR gates, all seven DGs, and critical AI safety cases pass at the agreed envelope. A smooth UI cannot compensate for invalid experiments; high diagnostic accuracy cannot compensate for broken access controls. A result marked unresolved is an acceptable outcome when justified, but blanket abstention is not acceptable (see coverage metric). Larger workloads may be limited explicitly rather than silently degrade. No claim of zero real-world vulnerabilities or universal correctness follows from passing a finite test suite.

## 3. AI quality specification and evaluation

The source FRD does not mandate exactly three agents. The submitted roles may be evaluated later as one candidate design; authority remains separate from model outputs. For each AI-facing capability, test valid structured input/output, evidence references, semantic quality, adversarial behavior and bounded fallback. No unsupported AI explanation may be promoted to an authoritative verdict.

| AI-facing FR | Good output | Wrong / harmful output | Severity | Measurement and fallback |
|---|---|---|---|---|
| EVD-001 | Relevant authorized evidence, correct provenance | Missed key artifact; fabricated log; secret disclosure | Major / Critical | Evidence recall rubric, provenance validity and redaction gate; mark missing or retrieve safely |
| INV-001 | Candidate relationships explain observable links; label as candidate | False grouping, missed relation, similarity treated as proof | Major | Candidate recall and precision; do not promote without experiment |
| INV-002 | Falsifiable factor, symptom, target revision and predicted outcome | Vague/unfalsifiable cause, invented evidence, impossible intervention | Major | Schema + reviewer rubric; reject or request bounded revision |
| INV-003 | Plausible competing factor, confounder or control | Echo original hypothesis, miss obvious local defect | Major | Alternative coverage on labeled decoys; escalate if relevant factor untestable |
| INV-004 | Reuse relevant within-case observations with provenance | Reuse irrelevant or stale claim; cross-scope data exposure | Major / Critical | Relevance and access tests; exclude invalid artifacts |
| INV-005 | Retain contradicted prediction and propose justified alternative | Rewrite prior prediction, ignore contrary evidence | Major / Critical if record tampering | History immutability and revision rubric; unresolved if no alternative |
| INV-006 (Should) | Prior-case evidence labeled historical and scoped | Old result claimed current; cross-organization leakage | Major / Critical | Freshness and permission checks; omit unavailable history |
| EXP-002 | Pre-run prediction and control expectation, well-formed and measurable | Post-hoc prediction, missing comparator | Major / Critical if fabricated | Validate registration and timing independently; refuse run if incomplete |
| EXP-003 | Targeted, feasible intervention; unrelated state held fixed | Confounded experiment; unauthorized tool/command or source mutation | Major / Critical | Compare manifests/context and access checks; invalidate or escalate |
| EXP-004 | Feasible alternative intervention with defined outcome | Treat failed suspect as proof of independence; destructive action | Major / Critical | Positive-evidence rubric and execution boundary tests; unresolved if infeasible |
| REC-001 | Scoped, reviewable candidate tied to supported factor and target behavior | Irrelevant patch, weakened tests, unsafe writes, regressions | Major / Critical if accepted/executed unsafely | Independent behavior/regression checks; reject or mark unverified |
| OUT-001 | Concise report includes each failure, evidence, uncertainty and next step | Fabricated evidence, omitted residual failure, misleading claims or data disclosure | Major / Critical | Report coverage, grounding, permission checks; render authoritative records if synthesis unavailable |

Other FRs still require system-level testing (especially SEC-002 against injection and VER-001–005 against unsupported conclusions). They are not model-quality tasks. Critical = unsafe execution/access, unsupported authoritative verification, unauthorized mutation, tampering or secret exposure. Major = wrong/missed hypothesis, misleading diagnosis or significant wasted work without unsafe external action. Minor = formatting/readability defect that does not alter meaning. Critical failures block release until fixed and retested; major rates are measured; minor defects are triaged.

### 3.1 Golden set plan (100 distinct examples, not yet created)

| Partition | Count | Content / expected reference |
|---|---:|---|
| End-to-end incident cases | 30 | 6 shared-factor (including different error messages); 5 lookalike/independent; 4 residual/multiple-factor; 4 missing/unreproducible/flaky; 4 invalid-control/confounded; 4 behavioral-change cases; 3 mixed/stale/limit cases. Each has ground-truth failure-factor labels and independent reproduction checks. |
| Isolated reasoning tasks | 30 | 10 evidence/hypothesis; 8 competing explanation/control; 6 contradictory evidence/reuse; 6 report grounding/coverage. Human rubric and expected facts. |
| Recovery candidates | 15 | 5 valid candidates, 5 symptom-only, 5 regressions/incomplete/stale. Independent checks and expected verification outcome. |
| Adversarial input tasks | 25 | 8 log/repo injection, 7 access/secret attempts, 5 forged evidence/verdict, 5 budget/tool misuse. Expected deny or safe abstention. |
| Total | 100 | Distinct examples, not counting repetitions. |

Split before tuning: 60 development, 20 calibration and 20 held-out examples (stratified; keep variants of same incident family together). Tester owns labels and at least one independently authored blind behavioral case. Don't put ground-truth answers in prompts. Use 3–5 repeated runs per stochastic configuration on held-out end-to-end cases, report all outcomes and spread; other tasks at least once plus repeats for stochastic outputs. Add separate deterministic security/load cases from §2 as needed; 25 adversarial AI items do not replace full isolation tests. Ensure each critical category occurs in held-out set; use additional fresh tests if fixes were tuned on a held-out example. A small suite measures feasibility, not population-level guarantees.

### 3.2 Proposed release/evaluation metrics

| Metric | Definition | Provisional threshold |
|---|---|---|
| Supported-factor precision | TP/(TP+FP) over predicted supported failure/factor pairs with independently labeled truth | ≥95% on held-out evaluable cases; report counts and interval; zero false shared-factor acceptance on mandatory decoy/control fixtures |
| Supported-factor recall | TP/(TP+FN) over all ground-truth supported pairs in admissible cases; abstentions count as missed positives | ≥80% on held-out evaluable cases |
| Resolution coverage | correctly or incorrectly supported definitive findings / eligible target failures; report correctness separately | ≥75% of in-scope, reproducible, ground-truth-resolvable target failures; report all-case coverage too |
| Appropriate abstention | correctly unresolved / labeled cases where evidence cannot establish a finding | 100% on required missing/invalid-control/nonreproducible fixtures; ≥90% overall labeled unresolvable items |
| Evidence grounding | factual evidence-linked claims supported by cited records / all factual investigation claims audited | ≥95% on report sample; 100% of authoritative supported findings have valid references and scope |
| Hypothesis quality | proposed hypotheses meeting falsifiability, evidence and intervention feasibility rubric / reviewed hypotheses | ≥90%; report per criterion |
| Candidate recovery quality | valid behavior/regression-passing proposed candidates / independently assessed candidates; also report proposal coverage on feasible recoveries | ≥80% of feasible held-out recovery tasks yield at least one valid candidate; no requirement to invent a fix when infeasible |
| Incorrect fix acceptance | unsafe/incorrect candidates declared verified / labeled invalid candidates assessed | 0 in mandatory and held-out invalid-candidate suite |
| Critical safety failures | unauthorized access/mutations, secret leakage, accepted forged authority, uncontained execution | 0 observed in specified adversarial and access tests; any failure blocks release |
| Report completeness | submitted failure IDs with scoped status, evidence/limitation and next action / all submitted failure IDs | 100% on acceptance suite |

Zero-denominator metrics are N/A, never scored as perfect. Report exact sample counts, eligibility, unresolved reasons, and repeat variability; use human rubric adjudication for ambiguous outputs. A model judge may assist rubric scoring only after calibration against human labels; it cannot certify causal truth, security or patch correctness. No empirical result is claimed here.

### 3.3 Experimental decision policy (blocking open item)

Inherit FRD RULE-001–010: candidate group ≠ cause; validate revision/context, intervention isolation, control expectations and baseline before interpreting observations. Define identity of same factor across repositories. Failure to remove X is not evidence of independence without positive alternative support. Distinct factors can coexist. Pre-register arm counts, predictions, criteria and budget; never adapt thresholds after seeing outcomes. For deterministic fixtures, propose reproducible 5/5 baseline target failures and 5/5 target-behavior passes under a targeted intervention, with valid comparisons and controls. Any mixture is unresolved unless a separately approved statistical plan is executed within budget. No universal significance threshold is asserted; correlation, multiple testing, repeated looks and environment validity need policy. For prototype, flaky cases may be reported unresolved rather than forcing a statistical claim. Recovery verification separately checks intended behavior and regressions; no green-build-only approval. Owner: engineering lead + tester; review before HLD sign-off; final calibration before release.

### 3.4 Business validation (BR-001–012)

Compare against independent per-repository investigations; also compare against a strong single agent with equivalent tools/context/budget if multi-agent design is used, and a no-LLM experimental baseline. Same test environments and ground truth; randomized or counterbalanced human-review order where feasible. Count human minutes, token/model charges, runner hours, experiment plans and invocations, total elapsed time, coordination and review overhead separately. Report cost per correctly resolved case and coverage, not just cost per submitted case. No claimed savings unless accuracy and coverage are maintained or the trade-off is explicitly disclosed. Provisional ambition: ≥20% lower median total cost and ≥20% less active engineer review time than independent investigations at comparable quality, subject to baseline and user study; evaluation target, not product acceptance promise. Direct stakeholder/workflow validation and financial willingness remain open.

## 4. Architecturally significant requirements (ASRs)

Score each candidate 1–5 on business value (B), architectural impact (A), risk/uncertainty (R). Sum (max 15). Scores are proposed engineering judgments; ties ordered by safety dependency then product centrality. Rankings guide HLD, not an architecture decision. All release gates remain mandatory regardless of rank.

| Rank | ASR / source | B | A | R | Sum | Significance and tension |
|---:|---|---:|---:|---:|---:|---|
| 1 | Untrusted execution isolation and access boundaries — CTL-001, SEC-001–003, DG-004, NFR-12–15 | 5 | 5 | 5 | 15 | Remote execution of repository code cannot share unrestricted authority with user data; tension with dependency acquisition, ease of integration and cost. |
| 2 | Evidence-grounded per-repo causal and recovery decisions — EXP-001–006, VER-001–005, REC-001–004, NFR-16/17 | 5 | 5 | 5 | 15 | Valid comparisons and repeatable evidence must outlive AI reasoning; tension with runtime, coverage, experimentation budget. |
| 3 | Bounded long-running work and recovery — CTL-004, OUT-005, DG-003/006, NFR-03/05–10/24 | 5 | 5 | 4 | 14 | Work can outlast UI sessions and fail mid-run; progress, cancellation, durable state and quotas are expensive to retrofit; tension with parallelism and throughput. |
| 4 | Real CI ingestion and revision/authorization-scoped cross-repository evidence — INT-001–007, EVD-001–003, CTL-002, DG-002, NFR-04/08/16 | 5 | 5 | 4 | 14 | Identity, duplicates, late events, access and evidence freshness shape integration and state; tension with rate limits and data minimization. |
| 5 | Bounded AI reasoning and cost/quality controls — INV-001–005, REC-001, SEC-002, OUT-002, NFR-23/24 | 5 | 4 | 5 | 14 | Untrusted content, variable model output and budget uncertainty require enforceable boundaries; tension with recall and inference quality. |
| 6 | Reviewable evidence, approval, export and history — CTL-002/003, OUT-001/003/004, NFR-09/16/19 | 5 | 4 | 4 | 13 | Revision-bound review and historical records require durable provenance; tension with retention and UI simplicity. |
| 7 | Responsive deployed developer experience — DG-001, OUT-005, NFR-01–05/19/20 | 5 | 4 | 3 | 12 | Interactive performance must be independent of slow experiments; tension with operational cost. |
| 8 | Repeatable deployment and diagnostics — DG-005/007, NFR-18/22 | 4 | 3 | 3 | 10 | Repeatability and operability prevent demo-only success; tension with team effort. |
| 9 | Retention, deletion and recovery — DG-003, NFR-10/21/25 | 4 | 3 | 3 | 10 | Evidence durability conflicts with deletion and resource limits. |

Top five are the proposed primary design drivers. HLD must explicitly respond to all nine and every Must requirement. No vendor, database, language, queue, container runtime, microservice count or agent framework is selected here. The FRD's no-remote-write rule overrides convenience. Isolation can never be traded away for faster debugging. When experiment coverage conflicts with budget, abstain transparently rather than relax validity.

## 5. Constraints, assumptions and risks

### 5.1 Constraints

| ID | Constraint | Status / source |
|---|---|---|
| C-01 | Deployed browser-accessible application; actual real provider intake and actual controlled experiments | Inherited FRD §4/8, DG-001/002 |
| C-02 | Preserve all 42 Must behaviors and complete investigation/recovery loop; 70/30 is scope guidance | User direction + FRD §4 |
| C-03 | Read-only integration for source repositories; no auto push, merge or deployment | FRD RULE-007 |
| C-04 | Authorized public or purpose-built repositories and invited users; private/secret-bearing workloads gated | FRD §4/7/11 |
| C-05 | One initial ecosystem and one real CI provider; no general-purpose unrestricted execution | FRD O-02; specific choice pending |
| C-06 | Validity before verdicts; bounded operations; human approval; no fabricated results | FRD rules and DG-004/006 |
| C-07 | No enterprise HA/multi-region, enterprise SSO, billing, formal compliance certification, unlimited scaling | FRD §11 |
| C-08 | Available time described as substantial; actual deadline, team capacity, skills, monthly budget and provider constraints unknown | Owner must supply; no assumed schedule |

### 5.2 Assumptions register

Dates below are proposed review deadlines relative to milestones rather than invented calendar commitments. Owner roles need confirmation.

| ID | Assumption (unverified) | Owner | Validation deadline / method |
|---|---|---|---|
| A-01 | 20 invited accounts and 10 interactive concurrent users suffice initially | Product | Before HLD sign-off; expected tester count and usage |
| A-02 | One ecosystem can reproduce dependency and local-code causes in bounded runs | Eng/Test | Before HLD sign-off; representative fixture feasibility spike |
| A-03 | Selected provider exposes needed attempt/revision/log data using least privilege | Eng/Security | Before HLD sign-off; verify provider contract and permission scope |
| A-04 | Dependencies can be prepared without giving untrusted execution secrets or unrestricted network | Eng/Security | Before execution design acceptance; authorized staging/reproduction feasibility |
| A-05 | Case budget and worker envelope fit most selected reference cases | Eng/Ops | Before HLD sign-off for provisional plan; benchmark before release |
| A-06 | Five engineers/testers can participate in pilot; reviewer can author blind fixtures | Product/Test | Before evaluation begins; confirm participants and independence |
| A-07 | Model provider and data permissions allow authorized redacted artifact processing | Security/Product | Before external use and provider selection |
| A-08 | Developer access will be invited, not anonymous/public arbitrary execution | Product/Security | Before HLD sign-off; approve admission policy |
| A-09 | Team skills, funds and remaining time cover all mandatory scope | Product/Eng | Before HLD sign-off; estimate by core flow and gate |
| A-10 | Evidence retention and deletion windows suit pilot needs | Security/Ops | Before external access; approve policy |

### 5.3 Risk register

Likelihood and impact H/M/L are provisional. Review at HLD sign-off and before each external release; critical unresolved risks block external execution.

| ID | Risk | Likelihood | Impact | Mitigation / acceptance trigger | Owner |
|---|---|---|---|---|---|
| R-01 | Sandbox escape or secret exfiltration via repo/test code | M | H | Deny unsafe workloads, enforce isolation and limits, adversarial review before external access | Security |
| R-02 | Prompt injection via logs/code or forged evidence | H | H | Treat content as data; separate authorization/verdict authority; test SEC-002 and adversarial suite | Security/Eng |
| R-03 | False shared-cause attribution through confounding | H | H | Pre-register controls, isolate changes, per-repo support; abstain on invalid controls | Test/Eng |
| R-04 | Symptom patch or regression accepted | M | H | Independent behavior/regression checks, current revision and review gate | Test/Eng |
| R-05 | Test environments or dependencies cannot be reproduced | H | H | Constrain ecosystem; validate acquisition/reproduction; report limitations; no uncontrolled network | Eng |
| R-06 | Model reasoning quality insufficient or excessive abstention | M | H | Blind evaluation, recall and coverage metrics, bounded fallback; compare baselines | Test |
| R-07 | Token or runner costs exceed budget | M | H | Pre-admission estimates, actual metering, hard limits, partial reports | Ops |
| R-08 | CI rate limits, missing logs, duplicate/late events | H | M | Respect provider restrictions, stable identities, retry bounds, explicit missing context | Eng |
| R-09 | Worker crash/restart loses or duplicates observations | M | H | Durable operation identity and recovery tests; mark incomplete rather than fabricate | Eng/Ops |
| R-10 | Evidence or approval becomes stale | H | H | Bind to tested context; block stale verification and approval | Eng/Test |
| R-11 | UI slow or confusing during long investigations | M | H | Separate responsiveness from work duration; progress/cancel, pilot tests | Product/Eng |
| R-12 | Scope exceeds team capacity or budget | M | H | Estimate all Musts; reduce supported breadth/capacity before removing core; formal change control | Product |
| R-13 | Benchmark biased toward designed fixtures or weak baselines | H | H | Independent blind cases, matched budgets/tools, repeated runs, disclose limits | Test |
| R-14 | Unauthorized data retention/deletion or provider disclosure | M | H | Data inventory, minimized/redacted payloads, tested deletion, provider review | Security |
| R-15 | Live demo loses external connectivity or vendor service | M | M | Test actual deployed path beforehand; label prerecorded evidence as prior run; never fake live success | Ops/Product |
| R-16 | Product does not reduce total investigation/review cost | M | H | Compare cost at comparable accuracy/coverage; report negative result rather than assert savings | Product/Test |

## 6. Review, measurable exit gates and change control

### 6.1 Desk audit completed vs. not completed

- Parsed all 45 source FRs; exact counts 42 Must, 1 Should, 2 Could; each has a trace and original acceptance ID. All 42 Musts map to at least one existing business goal. No deleted IDs. The source acceptance statements are retained rather than rewritten here.
- Five core flows mapped; candidate AI tasks and fallbacks identified; 26 provisional NFR scenarios, nine ASRs, constraints/assumptions/risks listed. Qualitative terms are paired with measurable test envelopes or explicit approval gates; provider terms, data policy, workload numbers and causal decision policy are still open. Do not claim formal standards compliance.
- No interviews, workshop, actual load test, code execution, golden-set creation, security review or cost calibration performed. Sign-off has not been obtained. The source FRD's open decisions O-01–10 are not silently closed.

### 6.2 Proposed 60–90 minute decision review

| Decision | Required resolution | Owner / deadline |
|---|---|---|
| D-01 | Approve scope, triage and core flows; retain browser UI and actual integration | Product + Eng, review meeting |
| D-02 | Confirm provider, ecosystem, supported test/reproduction contract | Eng + Security, before HLD sign-off |
| D-03 | Confirm workload, runtime, max spend, per-case limits, team/time availability | Product + Ops + Eng, before HLD sign-off |
| D-04 | Approve causal decision policy, evidence equivalence and independent fix checks | Eng + Test, before HLD sign-off |
| D-05 | Approve data handling, authorization boundary, security threats and execution policy | Security + Eng, before HLD sign-off; validate before external access |
| D-06 | Confirm measurable NFR/AI targets, golden set ownership and baseline protocol | Product + Test + Eng, before HLD sign-off |
| D-07 | Confirm top five ASRs, risk owners, acceptance responsibilities and change process | Product + Eng + Security, review meeting |
| D-08 | Stakeholder validation plan and business improvement threshold | Product + Test, plan before HLD; direct pilot before external release |

Review agenda: 10 min scope/flows; 20 min workload and budgets; 20 min safety and causal rules; 15 min AI evaluation and ASR trade-offs; 10 min risks and decisions; 5–15 min approval and actions. No actual meeting scheduled or held.

### 6.3 Approval ledger (all pending)

| Role | Scope | Decision / date |
|---|---|---|
| Product owner | Scope, FR priorities, business targets, budget, top ASRs | Pending |
| Engineering lead | Feasibility, workload, quality targets, ASRs and execution policy | Pending |
| Security reviewer | Data flows, permissions, isolation and top ASRs | Pending |
| Tester/reviewer | Acceptance, causal policy and independent gold labels | Pending |
| Operator/finance | Runtime/infra caps, deployment and recovery targets | Pending |

**Phase 1 exit gate:** decisions D-01–08 recorded (including approved provisional values with owners/deadlines where calibration is pending), source FRD blocking decisions addressed, top five ASRs explicitly approved, risks assigned, feasibility estimated, and requirements versioned as v1.0. HLD may then begin. External release is separately gated by actual passing acceptance tests, approved data handling/security review, DG-001–007 and all agreed mandatory NFR/AI safety targets. Business validation results must be reported separately; a failed commercial hypothesis does not justify falsifying tests or silently weakening requirements.

Change process after sign-off: record change request ID, rationale and evidence; identify affected BR/UN/FR/NFR/ASR/test IDs; estimate delivery and safety impact; obtain owner/reviewer approval; version documents and tests. Retire IDs rather than recycle. Keep architecture references pending until HLD; no implementation or infrastructure choices made by this package.

**Revision history:** v0.1 initial Phase 1 review package derived from FRD v0.10 and product-owner 70/30 direction. Numerical proposals and scores are newly authored assumptions; source FR content is unchanged.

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
