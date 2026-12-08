# LIBOTIX coding-agent skill inventory

These are development-agent workflows, not runtime Investigator, Challenger or Recovery services. `AGENTS.md`, `SECURITY.md`, R1 and owner instructions control. A skill grants no permission for architecture changes, external execution, network, dependency installation, deployment, Git mutation, phase advancement or expenditure.

Project discovery location `.agents/skills/` is documented by OpenAI. In the 2026-12-07 qualification session, Codex's supplied skill catalog listed all 14 project skill names and their `SKILL.md` paths. This confirms discovery in that session, not automatic selection or future availability. If absent in a later session, open this repository as the workspace, start a new Codex session and inspect its available-skills list. Select only the workflow needed for the current authorized task.

## Routing and capability coverage

All custom skills below are original project guidance; no upstream code is copied into them. License: repository license (`LICENSE`). Dependencies: none beyond the relevant task's already-approved tools. Security: project controls and owner approvals apply. Status: metadata and static paths checked; behavioral qualification pending. All paths are relative to `.agents/skills/`.

| Skill / entrypoint | Invoke for | Coverage and overlaps |
|---|---|---|
| `implementation-strategy/SKILL.md` | Task planning or architecture review | Implementation strategy, boundaries, dependency direction; overlaps review on architecture |
| `test-and-debug/SKILL.md` | Test-first change or defect investigation | TDD, deterministic tests, systematic debugging and verification; complements engineering-review |
| `engineering-review/SKILL.md` | Independent code review | Correctness, maintainability, architecture and evidence; use security-review for dedicated security audit |
| `frontend-engineering/SKILL.md` | React UI, accessibility or browser checks | React, TypeScript, accessibility, responsive UI, browser testing; complements ui-ux-pro-max |
| `backend-api-engineering/SKILL.md` | Python, FastAPI or contract work | Python, FastAPI, OpenAPI/AsyncAPI/JSON Schema, contract-first testing; complements database-workflow-engineering |
| `database-workflow-engineering/SKILL.md` | PostgreSQL or durable job lifecycle | Database, migrations, transactions, queue, retries, idempotency and recovery |
| `agent-gateway-engineering/SKILL.md` | Bounded orchestration, prompts or gateway | LangGraph constraints, AI gateway, prompt/context, quotas; complements ai-evaluation |
| `ai-evaluation/SKILL.md` | Evaluation or baseline design | Reproducibility, baselines, adversarial evaluation and privacy; complements causal-recovery-verification |
| `causal-recovery-verification/SKILL.md` | CP-R1 or RP-R1 deterministic verification | Fresh controls, abstention, recovery checks and human approval; separate from model reasoning |
| `supervisor-sandbox-engineering/SKILL.md` | Supervisor protocol, sandbox or qualification | Execution boundary, receipts, isolation, resource controls and authorized qualification |
| `security-review/SKILL.md` | Security audit or threat model | Security, threat modeling, AI security and supply chain; complements supervisor review |
| `operations-engineering/SKILL.md` | Environment, Docker, CI, deployment or operations | Environment, Docker, CI/CD, deployment, observability, performance and reliability |
| `phase-progress-review/SKILL.md` | Task checkpoint, handover or gate | Progress maintenance, phase evidence and owner decision |
| `ui-ux-pro-max/SKILL.md` | Visual UI/UX design or review | Upstream design databases and scripts; use alongside frontend-engineering and approved React stack |

## Upstream UI/UX Pro Max

- Source: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill, Next Level Builder; pinned commit `ad81b313fe9708039bde40a286605540bab736e9`.
- License: MIT; upstream copyright and license retained at `ui-ux-pro-max/LICENSE`. Data assets include upstream provenance and Google font license metadata; individual assets require their own applicable terms to be checked before use.
- Assets: upstream `.claude/skills/ui-ux-pro-max/` was copied intact, including its data, references, scripts and script tests. For publication, the three relevance-baseline.json, relevance-cases.json, and relevance-thresholds.json fixtures are excluded because they include held-out evaluation material; they remain local only. The copied test suite is consequently incomplete. No hooks or MCP servers are enabled by this copy. Python 3 is needed for search; upstream states no external Python dependencies for its search tool.
- Review: entrypoint, source and test side-effect patterns and catalog provenance metadata inspected; this is not a line-by-line security review or independent verification of every asset license. Offline search for `keyboard focus modal` passed and returned three results; `test_detect_page_type.py` passed (2 tests). Full suite is NOT_RUN. Some bundled tests require absent upstream repository scripts: `refresh-google-fonts.py`, `refresh-icon-catalog.py`, `evaluate-relevance.py`, and `generate-catalog-summary.py`. Other tests use subprocesses and temporary files. Run third-party scripts only with the required authorization and a reviewed scope.
- Security: some preview output references Google Fonts and may request network in a browser; persist/preview modes write files. Apply task permissions, private-data minimization and approved dependencies. Recommendations do not override project architecture or standards; do not adopt Next.js, fonts, libraries or services without required approval.

## External research and limitations

- Official Codex skill format and project location: https://developers.openai.com/codex/skills and https://developers.openai.com/api/reference/cli.
- Considered collections and guidance: https://github.com/obra/superpowers, https://github.com/addyosmani/agent-skills, https://github.com/mattpocock/skills, https://github.com/openai/skills, https://github.com/vercel-labs/agent-skills, https://github.com/vercel-labs/web-interface-guidelines, https://github.com/supabase/agent-skills, https://github.com/langchain-ai/langchain-skills, https://github.com/docker/skills. These were not vendored or revision/license-reviewed for redistribution; official Playwright, Vercel React, Supabase PostgreSQL, LangChain and Docker skill adoption remains pending detailed compatibility and supply-chain review.
- Additional relevant upstream projects: https://github.com/openai/openai-agents-python, https://github.com/openai/openai-agents-js, https://github.com/fastapi/fastapi, https://github.com/langchain-ai/langgraph, https://github.com/openai/codex-security, https://github.com/google/gvisor. A project or documentation site is not assumed to be an installable skill.
- Official technical references, consult when the authorized task requires current details: https://react.dev/, https://www.typescriptlang.org/docs/, https://www.w3.org/WAI/, https://fastapi.tiangolo.com/ai-development/, https://docs.python.org/3/, https://www.postgresql.org/docs/, https://docs.pydantic.dev/, https://docs.pytest.org/, https://gvisor.dev/docs/, https://opentelemetry.io/docs/, https://owasp.org/, https://genai.owasp.org/, https://docs.github.com/en/apps, https://docs.github.com/en/actions. Model structured output/evaluation/security and actual approved cloud-provider details remain to be researched against qualified versions and accounts.
- Repository inputs `reference/ai/prompts/` and `reference/infrastructure/policy/` were restored from the R1 support archive with entry hashes verified. The owner authorized removal of the Investigator prompt's obsolete schema claim; `docs/SOURCE_INTEGRITY_AUDIT_2026-12-08.md` records the intentional difference. Policies remain proposed and unqualified. No application, provider, sandbox, browser or deployment qualification is implied by these skills.

## Qualification review — 2026-12-07

All 14 manifests passed the built-in `quick_validate.py` metadata check, and the current Codex session catalog exposed all 14. All skills are **PARTIALLY QUALIFIED**: available metadata, descriptions and instructions were reviewed, but automatic task routing and independent behavioral validation have not been demonstrated. The upstream UI/UX package additionally has the incomplete-suite, side-effect and provenance limitations above. These statuses do not qualify application functionality or the runtime sandbox.

Representative read-only task routing was assessed manually from descriptions and instructions, not by invoking a fresh model for each scenario:

| Scenario | Expected skill |
|---|---|
| UI/UX design | `ui-ux-pro-max`, `frontend-engineering` |
| React and TypeScript | `frontend-engineering` |
| FastAPI and Python | `backend-api-engineering` |
| PostgreSQL | `database-workflow-engineering` |
| LangGraph / bounded orchestration | `agent-gateway-engineering` |
| AI evaluation | `ai-evaluation` |
| Causal verification | `causal-recovery-verification` |
| Sandbox isolation | `supervisor-sandbox-engineering` |
| Security review | `security-review` |
| Docker and infrastructure | `operations-engineering` |
| Debugging and testing | `test-and-debug` |
| Phase gates and progress | `phase-progress-review` |

Manual routing is a design review, not a measured selection pass rate. `engineering-review` and `implementation-strategy` are complementary rather than substitutes for specialist reviews.

The qualification comparison consulted Vercel's React skill (waterfall, bundle and rerender patterns), FastAPI's skill (dependency lifecycle and SSE), Supabase's Postgres skill (SQL plans, connection handling and RLS), LangChain's LangGraph guidance (graph state and checkpointing), OpenAI's Playwright skill (snapshot/action loop), and Docker's skills catalog (build and Compose workflows). These offer finer implementation detail than the local summaries. No additional upstream material was adopted: no measurable improvement has been established for the current unimplemented stack, and some upstream instructions imply unapproved frameworks, installations, cloud services or network. Relevant sources are linked above and in the qualification report. Source versions were not pinned for redistribution.

No custom skill authorizes its own deployment, dependency changes or phase advancement. The upstream UI/UX entrypoint includes optional persistence and preview behavior; those actions require applicable task authorization and may generate Google Fonts network references. This review did not independently verify every asset, execute every test, or prove that agent instructions mechanically enforce security.
