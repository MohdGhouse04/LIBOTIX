# LIBOTIX — Engineering conventions v1

Status: proposed for owner approval before implementation. Applies to human and AI-written code. R1, the indexed specifications and approved ADRs govern product behavior; `AGENTS.md` governs coding-agent permissions. This file defines how changes are built and reviewed, not a new architecture. A missing specification blocks dependent work.

## 1. Toolchain and reproducibility

- Adopt the Phase 4 stack: React/TypeScript/Vite, Python/FastAPI/Pydantic, SQLAlchemy/Alembic/psycopg, pytest/pytest-asyncio and Playwright. Use Ruff for Python linting and formatting, ESLint and TypeScript strict checking for web code. Proposed defaults: Pyright for Python type checking and Prettier for web formatting. Approve and qualify these defaults before adoption; do not add competing tools.
- Pin compatible supported runtimes, package managers, dependencies and container images after qualification. Commit applicable lockfiles; use frozen installs in CI. Use the same runtime versions in development, CI and images. Record dependency licenses, vulnerabilities and image digests. New dependencies require owner approval and a concrete need.
- Keep one documented verification entry point per platform (`scripts/verify.ps1`, `scripts/verify.sh`). Extend these as real checks appear; do not invent passing commands. Today they validate reference contracts and synthetic mocks only.
- Editor and optional local hooks give early feedback; CI is the merge authority once configured. No paid runners, services or mandatory paid tooling. Setup must be reproducible on Windows development and the qualified Linux deployment targets.

## 2. Repository and dependency boundaries

- Use the existing monorepo: `apps/web`, `apps/api`, `apps/investigation-worker`, `apps/execution-supervisor`. Organize implementation by domain responsibility, with explicit public module interfaces. Keep the three reasoning roles inside the worker.
- `packages/core` may hold genuinely shared domain types and pure rules; it must not import application entry points, provider SDKs, web frameworks or persistence adapters. Inject external clients at composition roots. Avoid speculative shared abstractions and circular imports.
- Only the API and worker access their authorized persistence interfaces. The supervisor remains a separate trust boundary; use the approved supervisor contract, not imports of trusted-service internals. Follow the HLD for exact component ownership and synchronous/asynchronous boundaries.
- `reference/api/contracts/` and `reference/api/schemas/` are the current authoritative wire designs. `packages/contracts/` is a reserved location for future generated bindings or approved relocation, not another handwritten source of truth. Keep generators reproducible and do not edit generated output manually.
- Co-locate focused unit tests with their owning component (Python component-local `tests/`, web tests adjacent to features where practical). Root `tests/` owns cross-component integration, end-to-end, security and performance checks. `evals/` owns evaluation tooling, not private answer labels. Keep approved prompt, policy and diagram sources under their indexed reference paths until an approved relocation.

## 3. Naming and data

Use the Phase 2 glossary and Phase 5 wire contracts rather than inventing aliases. Map external terms at adapters. The following are proposed code-level defaults; existing authoritative names win.

| Item | Convention |
|---|---|
| Python | `snake_case` modules/functions/fields; `PascalCase` classes; `UPPER_SNAKE_CASE` constants |
| TypeScript | `camelCase` variables/functions; `PascalCase` types/components; component files match component names |
| Database | plural `snake_case` table names; `snake_case` columns; `<entity>_id` references; explicit constraint names; Alembic revision plus descriptive slug |
| Identity and scope | opaque `id`, `workspace_id` and `case_id` as applicable; never introduce `tenant_id` as a synonym |
| Timestamps | UTC; `created_at`/`updated_at` for mutable records; append-only records use the specified observation/event timestamp |
| API/event/queue names | exact contract spelling and version; no independent renaming or invented event envelope |
| Configuration | `UPPER_SNAKE_CASE` environment keys, documented with nonsecret examples |
| Prompts/evals | stable versioned IDs from Phase 6; new IDs must be traceable to role and scenario |
| Logs/metrics | Phase 7 field names and OpenTelemetry conventions where applicable; no high-cardinality identifiers as metric labels |

Preserve same-scope foreign keys, immutable evidence/version records and explicit unknown/unavailable states. Do not apply blanket soft deletion to append-only data. Derive authorization scope from verified identity and grants, not an untrusted request body's workspace ID.

## 4. Code and runtime behavior

- Validate inputs at boundaries using typed schemas. Use contract-defined error bodies/status codes and correlation identifiers; never return stack traces, SQL or secrets to clients. Keep expected domain outcomes typed and distinct from infrastructure failures. Do not swallow exceptions or convert uncertainty into success.
- Centralize typed configuration validation. Fail startup for missing required configuration; inject secrets through approved mechanisms, never source code. Keep `.env.example` free of real credentials.
- Emit structured, redacted logs with service, severity, timestamp and approved request/trace correlation fields. Scope identifiers belong only in authorized telemetry; never log raw target code, prompts, tokens, credentials or personal data by default.
- Set explicit outbound deadlines, bounded backoff and cancellation. Retry only operations safe to repeat within the admitted resource plan; respect Retry-After when applicable. R1-04 defines idempotency identity and separate body fingerprint. Never add generic retries that exceed R1 budgets or repeat non-idempotent side effects.
- Separate readiness from liveness; drain or durably checkpoint work on shutdown according to lease/fence semantics. No blocking experiment execution in API request loops. Inject clocks, random sources and clients for repeatable tests.

## 5. AI, API and security changes

- Route all model calls through the worker AI Gateway. Version prompts, tool definitions, context assembly and schemas together where coupled; validate structured outputs and use only admitted retry budgets. Record approved model/prompt versions, token accounting, latency and outcome without leaking sensitive content.
- Changes to prompts, models, tool permissions, schemas or context selection require relevant evaluation evidence. Keep held-out scenarios and labels outside solver and coding-agent access. Use synthetic or explicitly approved nonsecret fixtures.
- CP-R1/RP-R1 and R1-04/05 govern experiments, recovery, access and evidence. Never weaken predicates, fresh-run requirements or isolation to make checks pass. Qualify actual execution boundaries separately from mocks.
- API changes require matching contract, authorization matrix and consumer tests. Check compatibility before changing an interface; obtain approval before modifying authoritative contracts. Use additive migrations where possible, with explicit backfill, restore/rollback and review before destructive changes.
- Auth, workspace isolation, execution supervisor, evidence integrity, prompts/guardrails, quotas, deletion, migrations and deployment are high-consequence areas. Require explicit owner review and relevant adversarial or failure-path tests; AI-only review is insufficient. Follow Phase 7 policies for secrets, retention, backup and release.

## 6. Testing and evaluation

| Change | Minimum evidence |
|---|---|
| Bug fix | Regression test reproducing the defect before the fix |
| Domain or verifier rule | Deterministic unit tests for positive, negative, boundary and unresolved outcomes |
| API or event | Schema/contract tests, authorization and cross-workspace denial tests |
| Persistence or queue | Real dependency integration tests covering transactions, fencing, idempotency and recovery as applicable |
| AI behavior | Versioned eval results against approved baselines, independent of solver labels |
| Sandbox or security | Adversarial and fail-closed qualification on the actual intended boundary |
| Migration/deployment | Restore or rollback evidence and applicable smoke/release checks |

Use descriptive scenario/expected-outcome test names, Arrange/Act/Assert where helpful, isolated fixtures, seeded randomness and injected clocks. Prefer synchronization or bounded polling over fixed sleeps. Do not hide flaky failures with blind retries or quarantine mandatory safety checks. Track flaky tests and fix their cause. Prefer risk-based coverage over invented percentage or timing targets. Distinguish unit, mock, real integration and qualification results in reports.

## 7. Git, review and AI-assisted development

- Proposed workflow: short-lived `feat/`, `fix/`, `chore/` or `docs/` branches from `main`; Conventional Commits (`feat(worker): ...`, `fix(api): ...`). One bounded task per change. Link the requirement/acceptance ID, task or issue; avoid unrelated refactors. Owner authorizes commits, pushes and deployment per `AGENTS.md`.
- Review the approach before the diff; check correctness, scope, dependency boundaries, security, tests and documentation. Separate blocking findings from suggestions. Keep changes reviewable; no artificial line limit. Use a feature flag only for a concrete rollout need, with owner and removal condition.
- Disclose material AI assistance and assumptions in change reports. The human owner remains accountable. Use independent review for consequential changes; the generating agent is not its own final approver. If qualified review is unavailable, record the blocker rather than claim sign-off.
- Record significant decisions as ADRs in the existing technology documentation area: context, alternatives, decision, consequences, status and owner approval. Update affected specs/index in the same approved change; no parallel conflicting architecture document.

## 8. Definition of done and enforcement

A task is done only when its acceptance IDs are satisfied, relevant tests/checks pass, the complete diff is reviewed, security and contract changes are approved, and relevant docs/evals/rollback notes are updated. Report actual commands and pass/fail/not-run results. Missing mandatory evidence blocks the affected task or gate; never present a reference mock as runtime proof.

| Rule | Intended enforcement | Current status |
|---|---|---|
| Formatting, lint, types, import boundaries | Ruff, ESLint, type checks, architecture tests | Pending skeleton |
| Wire contracts | Existing Python validator/mock tests; Spectral, AsyncAPI and compatibility checks | Python checks previously reported passing; other checks unverified |
| Dependency, secret and IaC safety | Scanners, lockfiles, approved provisioning | Pending |
| Authorization, isolation, verifier and eval correctness | Independent tests and release gates | Pending |
| Coding-agent permissions | `AGENTS.md`, Codex config, owner approval; additional restrictions where supported | Files exist; complete enforcement not established |
| Review and merge | Owner review, CI and protected merge controls where available | CI/merge controls pending |

## 9. Open decisions and maintenance

Owner/engineering must approve exact runtime and package-manager versions, Python type checker and web formatter, module public interfaces, physical naming/migration details, CI eligibility and budgets, and review/merge controls during qualification or skeleton work. No install, tooling change or provisioning is authorized by this document. Exceptions to blocking rules require explicit owner approval and an ADR where architecture changes; advisory style defaults may be refined with the toolchain. R1 safety and zero-incremental-cost constraints are not waived by a lint exception.

Review this file after scaffolding and when recurring review findings or incidents expose gaps. Remove stale rules, keep actual commands accurate, and promote objective rules into tooling rather than expanding agent instructions. The owner approves changes before they become binding.
