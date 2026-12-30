---
name: fudge:optimise-performance
description: "Optimize or optimise code to make it faster, cut latency, reduce memory or cost, or raise throughput. Measure a baseline and verify correctness within budget. Default to local verification without committing. For diagnosis alone use fudge:investigate."
---

# fudge:optimise-performance

Use `shared/locate.md` and its common guidance from the ancestor containing `.fudge-package.json` or `scripts/skill-manifest.json`.

For a standalone HTML measurement report when that format is selected, use package-root `shared/artifact-design.md`.

Before production edits follow `references/modules/engineering/references/specialist-delivery.md` for delivery, permissions and verification.

## Workflow

Read and follow the authoritative measured optimization loop at `references/modules/engineering/references/performance.md` and verification’s performance evidence rules. Establish the request’s metric, workload, correctness contract and time/cost boundary before attempts; these references own harness validation, comparable measurements, attributable changes, attempt records and stopping conditions.

Return retained changes, rejected attempts, measurement scope and limitations. Inconclusive results or no improvement are valid outcomes.
