---
name: fudge:bug-fix
description: "Reproduce, diagnose and repair a bounded bug, crash, regression or failing test. Verify locally without committing by default. Use fudge:investigate for explanation only and fudge:ship for features or broad refactoring."
---

# fudge:bug-fix

Use `shared/locate.md` and its common guidance from the ancestor containing `.fudge-package.json` or `scripts/skill-manifest.json`.

For a standalone HTML fix report when that format is selected, use package-root `shared/artifact-design.md`.

Before production edits follow `references/modules/engineering/references/specialist-delivery.md` for delivery, permissions and verification.

## Workflow

Read and follow the engineering guide’s authoritative bug diagnosis and regression procedure before editing, then verification’s acceptance and regression evidence rules. Keep the fix bounded to the demonstrated cause and affected contracts; retain explicit reproduction limits. For changed tests, use `shared/test-effectiveness.md`.

Return the cause, bounded change, actual acceptance/regression results and remaining limits. Complete only the selected production delivery endpoint.
