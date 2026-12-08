---
name: operations-engineering
description: Plan or review development environments, containers, CI, deployments, observability, performance and recovery.
---

# operations-engineering

1. Read R1-01, R1-05 to R1-07, SECURITY.md and relevant gates; distinguish approved design from unqualified provider, runtime and infrastructure candidates. Do not provision, deploy, install, change global configuration or incur charges without approval.
2. Analyze reproducible Windows/Linux environments, pinned tools, container non-root/limits, health and network, CI integrity and contract checks. Docker alone does not establish execution isolation.
3. Plan redacted OpenTelemetry logs/metrics/traces, resource accounting, measured performance baselines, degraded operation, queue recovery, coordinated backups, deletion and restore drills. Report exact commands, measured evidence and pending gates; do not claim live qualification from mocks.
