---
name: fudge:ship-pr
description: "Implement a change or prepare existing work and open a PR for human review. Use for requested PR delivery, including fixes and performance work. Stop before merging. To review an existing diff use fudge:review."
---

# fudge:ship-pr

Delivery contract: **`pr-review`**. Scoped commits, push and a PR against the original branch are authorized. Stop when ready for human review. Never merge.

Follow package-root `references/modules/shipping/guide.md` with this contract, including verification isolation. Use `shared/artifact-design.md` for standalone HTML. Resolve from the ancestor with `.fudge-package.json` or `scripts/skill-manifest.json` per `shared/locate.md`.
