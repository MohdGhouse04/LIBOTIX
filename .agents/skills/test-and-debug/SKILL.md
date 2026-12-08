---
name: test-and-debug
description: Use for test-driven changes, regression investigation or reproducible debugging in LIBOTIX.
---

# test-and-debug

1. Take the authorized scope and relevant acceptance IDs from the plan; locate existing tests and available dependencies.
2. For behavior changes establish an observable failing test first; for a defect reproduce and collect sanitized evidence, compare hypotheses and isolate the cause. If reproduction or prerequisites fail, report and stop affected work.
3. Implement only authorized changes, run focused and relevant regression checks, review diff and report pass, fail and not-run. Use deterministic synthetic fixtures; never weaken tests or run untrusted target code on the host.
