---
name: fudge:ship
description: "Implement a feature or refactor and commit verified changes on the current branch. No push or PR by default. Use fudge:bug-fix for a bounded repair, fudge:ship-pr for human PR review and fudge:ship-auto only for an explicit automatic merge."
---

# fudge:ship

Delivery contract: **`merge-current`**. Commit scoped changes directly on the captured branch and checkout. No task branch, push or PR by default. Honor explicit limits such as no commit.

Follow package-root `references/modules/shipping/guide.md` with this contract, including verification isolation. Use `shared/artifact-design.md` for standalone HTML. Resolve from the ancestor with `.fudge-package.json` or `scripts/skill-manifest.json` per `shared/locate.md`.
