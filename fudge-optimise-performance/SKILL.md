---
name: fudge:optimise-performance
description: "Optimize performance through measured experiments while preserving correctness. Use to make code faster, reduce latency, memory, or resource cost, or improve throughput against a representative workload and time or cost budget. Establish a baseline before changing code; explanation-only performance diagnosis belongs to fudge:investigate."
---

# fudge:optimise-performance

## Locate guidance

Paths under `references/modules/`, `references/roots/` and `shared/` resolve from the package root: the nearest ancestor containing `.fudge-package.json`, or in a source checkout the ancestor containing `scripts/skill-manifest.json` (mapping in `shared/locate.md`). Links to this guide's own references stay relative to this file. Read only the selected guidance.

Use package-root `shared/execution.md` for scope, delegation, authorization and verification; use `shared/writing.md` for prose and `shared/artifacts.md` before writing artifacts. Read only guidance selected by the current task. Bundled roots are dependencies, not instructions to run their workflows.

For a standalone HTML measurement report when that format is selected, use package-root `shared/artifact-design.md`.

For production-writing work, read `references/modules/engineering/guide.md` for bounded discovery and `references/modules/verification/guide.md` for acceptance and regression evidence. Follow package-root `references/modules/shipping/references/pr-delivery.md` selectively for Git isolation and the selected delivery endpoint. Preserve an explicitly local endpoint; do not invoke the ship router or expand authorization. Analysis and experiments stop at their own endpoint.

## Workflow

Read and follow the authoritative measured optimization loop at `references/modules/engineering/references/performance.md` and verification’s performance evidence rules. Establish the request’s metric, workload, correctness contract and time/cost boundary before attempts; these references own harness validation, comparable measurements, attributable changes, attempt records and stopping conditions.

Return retained changes, rejected attempts, measurement scope and limitations. Inconclusive results or no improvement are valid outcomes.
