---
name: database-workflow-engineering
description: Design or review PostgreSQL persistence, durable queues and distributed work lifecycle.
---

# database-workflow-engineering

1. Read R1-01, R1-04 to R1-06, relevant domain specs and SECURITY.md; identify approved schema, workspace scope and transaction boundaries.
2. Analyze constraints, indexes, connection management, migrations, atomic idempotency, leases/fences, retries, cancellation, crash recovery, resource admission and concurrency. Design backup/restore and deletion with independent custody and fail-closed checks.
3. Verify isolation and race/fault cases with authorized synthetic fixtures and measured query plans when tools exist. Stop if migration, dependencies or data access lack approval; report residual and untested risks.
