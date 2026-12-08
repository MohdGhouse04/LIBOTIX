---
name: implementation-strategy
description: Plan a bounded LIBOTIX engineering task or review component ownership and architectural dependencies.
---

# implementation-strategy

1. Read AGENTS.md, docs/PROGRESS.md, docs/IMPLEMENTATION_PLAN.md and relevant docs/RECONCILED_BASELINE_R1.md and indexed ADRs. Identify owner-approved task, requirements, acceptance IDs, prerequisites and allowed paths.
2. Map affected component owners, contract interfaces and dependency direction; propose a small vertical slice and explicit acceptance checks. Do not add services, frameworks or alter architecture by assumption.
3. Stop affected work on missing authority, unmet prerequisites or unresolved conflicts; identify both sources. Report task card, risk, tests and approval needs. Do not start unapproved implementation.
