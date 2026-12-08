---
name: engineering-review
description: Review a proposed LIBOTIX code change for correctness, security, architecture and evidence.
---

# engineering-review

1. Inspect the diff, task scope, acceptance IDs, AGENTS.md, SECURITY.md and relevant R1/ADR boundaries.
2. Trace correctness, authorization, failure paths, tests, dependency direction and compatibility; independently verify specific concerns where safe and authorized.
3. Report actionable findings with file and line, impact and evidence first; identify untested risks and no-findings limitations. Do not change approved contracts or security rules without owner approval.
