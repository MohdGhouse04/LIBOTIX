# Authorization matrix
Role codes: E engineer; R reviewer; O repository owner; L engineering lead; P operator; T tester; worker = CT-03 machine only. All grants are conditional; no role confers global repository visibility. See rule definitions in interface-design.md.
| Operation | Method and path | Roles | Rule |
|---|---|---|---|
| beginLogin | `GET /auth/github/start` | public | oauth-start |
| finishLogin | `GET /auth/github/callback` | public | oauth-callback |
| getSession | `GET /session` | E R O L P T | self |
| logout | `POST /session/logout` | E R O L P T | self |
| listWorkspaces | `GET /workspaces` | E R O L P T | membership |
| listMemberships | `GET /workspaces/{workspace_id}/memberships` | E R O L P T | self-or-operator |
| inviteMember | `POST /workspaces/{workspace_id}/memberships` | P | delegated-membership |
| getMembership | `GET /workspaces/{workspace_id}/memberships/{membership_id}` | E R O L P T | self-or-operator |
| updateMembership | `PATCH /workspaces/{workspace_id}/memberships/{membership_id}` | P | delegated-membership |
| startConnection | `POST /workspaces/{workspace_id}/source-connections/start` | E O | connection-delegated |
| completeConnection | `GET /integrations/github/installation/callback` | E O | installation-callback |
| listConnections | `GET /workspaces/{workspace_id}/source-connections` | E R O L P | connection-read |
| revokeConnection | `POST /workspaces/{workspace_id}/source-connections/{connection_id}/revoke` | O P | connection-revoke |
| listRepositories | `GET /workspaces/{workspace_id}/repositories` | E R O L T | repository |
| listGrants | `GET /workspaces/{workspace_id}/repository-grants` | E R O L P T | own-or-delegated |
| createGrant | `POST /workspaces/{workspace_id}/repository-grants` | O P | grant-delegated |
| getGrant | `GET /workspaces/{workspace_id}/repository-grants/{grant_id}` | E R O L P T | own-or-delegated |
| updateGrant | `PATCH /workspaces/{workspace_id}/repository-grants/{grant_id}` | O P | grant-delegated |
| githubWebhook | `POST /webhooks/github` | github | webhook |
| importFailure | `POST /workspaces/{workspace_id}/failures/import` | E T | repo-import |
| listFailures | `GET /workspaces/{workspace_id}/failures` | E R O L T | repository |
| getFailure | `GET /workspaces/{workspace_id}/failures/{failure_id}` | E R O L T | repository |
| setFailurePriority | `PATCH /workspaces/{workspace_id}/failures/{failure_id}` | E | repository |
| createCase | `POST /workspaces/{workspace_id}/cases` | E T | case-create |
| listCases | `GET /workspaces/{workspace_id}/cases` | E R O L T | case |
| getCase | `GET /workspaces/{workspace_id}/cases/{case_id}` | E R O L T | case |
| getCaseStatus | `GET /workspaces/{workspace_id}/cases/{case_id}/status` | E R O L P T | case-status |
| cancelCase | `POST /workspaces/{workspace_id}/cases/{case_id}/cancel` | E L P T | case-cancel |
| getOperation | `GET /workspaces/{workspace_id}/operations/{operation_id}` | E R O L P T | operation-status |
| streamCaseEvents | `GET /workspaces/{workspace_id}/cases/{case_id}/events` | E R O L T | case |
| listEvidence | `GET /workspaces/{workspace_id}/cases/{case_id}/evidence` | E R O L T | case |
| listChangeDeltas | `GET /workspaces/{workspace_id}/cases/{case_id}/change-deltas` | E R O L T | case |
| listCandidateGroups | `GET /workspaces/{workspace_id}/cases/{case_id}/candidate-groups` | E R O L T | case |
| listHypotheses | `GET /workspaces/{workspace_id}/cases/{case_id}/hypotheses` | E R O L T | case |
| listExperiments | `GET /workspaces/{workspace_id}/cases/{case_id}/experiments` | E R O L T | case |
| listAttempts | `GET /workspaces/{workspace_id}/cases/{case_id}/execution-attempts` | E R O L T | case |
| listFindings | `GET /workspaces/{workspace_id}/cases/{case_id}/findings` | E R O L T | case |
| listSharedFindings | `GET /workspaces/{workspace_id}/cases/{case_id}/shared-findings` | E R O L T | case |
| listCandidates | `GET /workspaces/{workspace_id}/cases/{case_id}/recovery-candidates` | E R O L T | case |
| listTargetSymptoms | `GET /workspaces/{workspace_id}/cases/{case_id}/target-symptoms` | E R O L T | case |
| listFactors | `GET /workspaces/{workspace_id}/cases/{case_id}/factors` | E R O L T | case |
| listEvidenceLinks | `GET /workspaces/{workspace_id}/cases/{case_id}/evidence-links` | E R O L T | case |
| getDecisionPolicy | `GET /workspaces/{workspace_id}/cases/{case_id}/decision-policies/{policy_id}` | E R O L T | case |
| getEvidence | `GET /workspaces/{workspace_id}/cases/{case_id}/evidence/{evidence_id}` | E R O L T | case |
| downloadArtifact | `GET /workspaces/{workspace_id}/cases/{case_id}/artifacts/{artifact_id}/content` | E R O L T | case |
| getCandidate | `GET /workspaces/{workspace_id}/cases/{case_id}/recovery-candidates/{candidate_id}` | E R O L T | case |
| listReviews | `GET /workspaces/{workspace_id}/cases/{case_id}/recovery-candidates/{candidate_id}/reviews` | E R O L T | case |
| recordReview | `POST /workspaces/{workspace_id}/cases/{case_id}/recovery-candidates/{candidate_id}/reviews` | R | review-current |
| getReport | `GET /workspaces/{workspace_id}/cases/{case_id}/report` | E R O L T | case |
| getUsage | `GET /workspaces/{workspace_id}/cases/{case_id}/usage` | E R L P T | usage |
| getBudget | `GET /workspaces/{workspace_id}/cases/{case_id}/budget` | E R O L P T | budget |
| updateBudget | `PATCH /workspaces/{workspace_id}/cases/{case_id}/budget` | L P | approved-budget |
| findHistoricalEvidence | `GET /workspaces/{workspace_id}/cases/{case_id}/historical-findings` | E R O L T | case |
| createExport | `POST /workspaces/{workspace_id}/cases/{case_id}/exports` | E R O L T | export |
| getExport | `GET /workspaces/{workspace_id}/cases/{case_id}/exports/{export_id}` | E R O L T | export |
| downloadExport | `GET /workspaces/{workspace_id}/cases/{case_id}/exports/{export_id}/content` | E R O L T | export |
| listAudit | `GET /workspaces/{workspace_id}/audit-events` | E R O L P T | audit |
| requestDeletion | `POST /workspaces/{workspace_id}/deletion-requests` | E O L T | deletion |
| getDeletion | `GET /workspaces/{workspace_id}/deletion-requests/{deletion_id}` | E O L P T | deletion-status |
| getOperationalHealth | `GET /workspaces/{workspace_id}/operations-health` | P | operator-metadata |
| listEvaluationExamples | `GET /workspaces/{workspace_id}/evaluation-examples` | T | tester |
| createEvaluationExample | `POST /workspaces/{workspace_id}/evaluation-examples` | T | tester |
| startEvaluation | `POST /workspaces/{workspace_id}/evaluation-runs` | T | tester |
| getEvaluationRun | `GET /workspaces/{workspace_id}/evaluation-runs/{evaluation_run_id}` | T | tester |
| stageAttemptInput | `PUT /attempts/{attempt_id}/inputs/{digest}` | worker | supervisor |
| launchAttempt | `PUT /attempts/{attempt_id}` | worker | supervisor |
| getAttemptReceipt | `GET /attempts/{attempt_id}` | worker | supervisor |
| cancelAttempt | `POST /attempts/{attempt_id}/cancel` | worker | supervisor |
| downloadAttemptOutput | `GET /attempts/{attempt_id}/outputs/{digest}` | worker | supervisor |
