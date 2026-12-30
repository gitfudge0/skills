---
name: fudge:ship-auto
description: "Only for explicit automatic squash merge requests. Implement on a task branch, open a PR and confirm squash merge into the original branch after checks and approvals. For ordinary PR delivery use fudge:ship-pr. For risk analysis use merge-risk."
---

# fudge:ship-auto

Delivery contract: **`pr-squash-current`**. Explicit invocation or an explicit automatic merge request authorizes scoped commits, push, PR creation and squash merge into the original branch. Implicit selection alone never authorizes merging. Respect protections and approvals. Finish only on confirmed merge.

Follow package-root `references/modules/shipping/guide.md` with this contract, including verification isolation. Use `shared/artifact-design.md` for standalone HTML. Resolve from the ancestor with `.fudge-package.json` or `scripts/skill-manifest.json` per `shared/locate.md`.
