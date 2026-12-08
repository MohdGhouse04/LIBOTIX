---
name: supervisor-sandbox-engineering
description: Design or qualify execution supervisor trust boundaries, sandbox isolation and receipts.
---

# supervisor-sandbox-engineering

1. Read R1-05, SECURITY.md and execution-boundary specifications; identify owner-approved Q03 or I05 scope and qualified environment. Never execute target-repository code on the development host; ordinary Docker is not equivalent to qualified isolation.
2. Review signed manifests and scoped capabilities, staging/digest and archive safety, mTLS, leases/fences, attempt lifecycle, cancellation, receipts and trusted checker separation. Enforce no secrets, no sandbox network/host mounts and bounded CPU, memory, scratch and deadlines; fail closed and clean up.
3. In an explicitly authorized isolated environment use harmless fixtures to test filesystem/network boundaries, exhaustion, process cleanup, forged/stale receipts and crash recovery. Report actual evidence and unknowns; absent qualified isolation blocks target execution.
