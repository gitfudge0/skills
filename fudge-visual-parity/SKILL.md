---
name: fudge:visual-parity
description: "Compare screenshots or before/after renderings for visual regressions. Audit only unless asked to fix drift or preserve appearance during implementation. Verify repairs locally without committing by default. Use fudge:design for new visual direction."
---

# fudge:visual-parity

Use `shared/locate.md` and its common guidance from the ancestor containing `.fudge-package.json` or `scripts/skill-manifest.json`.

Use package-root `shared/artifact-design.md` for a requested standalone HTML comparison report. Preserve the appearance of both the reference and candidate captures.

Before production edits follow `references/modules/engineering/references/specialist-delivery.md` for delivery, permissions and verification.

## Workflow

Choose audit/verification (read-only) or the explicitly requested implementation/fix endpoint. Establish the exact before and after builds or changed states, fixtures, routes, viewport dimensions, themes and UI states. Preserve existing appearance as the reference; do not silently substitute a new design. Resolve only consequential unsettled intentional differences with the user.

Use `references/modules/design-qa/guide.md` for rendered inspection, evidence and coverage recording; parity adds a controlled before/after comparison rather than new-design approval. Stabilize random seeds, clocks, fixture content, fonts, animation, loading and capture timing where they affect rendering. Record browser/device, scaling and capture tooling. If a baseline or candidate cannot run, mark affected cells NOT TESTED; source inspection cannot establish parity.

Keep baseline captures and the comparison harness fixed for the comparison. Change either only for a separately justified correction, then establish a new attributable baseline; never regenerate a baseline or weaken checks just to make a candidate pass.

Use deterministic image comparison where tooling exists with the same capture conditions. Record the comparison method, configured tolerances, rationale and accepted intentional differences. Inspect meaningful differences as well as numerical results: alignment errors, clipping, content or missing states can be hidden by a summary score. Do not invent a blanket threshold or erase meaningful drift with oversized tolerance. When comparison tooling is absent, qualify manual visual inspection instead of claiming a pixel pass.

Record PASS, FAIL or NOT TESTED for the bounded matrix and retain baseline/candidate captures and meaningful diffs. Pixel similarity does not prove interactions or accessibility; select separate relevant verification only when requested or affected by implementation. Avoid whole-product checks by default. Audit requests do not authorize fixes. For requested implementation, use shared engineering/verification and the chosen delivery endpoint, then recapture affected cells.

Return matched and differing conditions, intentional differences, inspectable evidence and honest untested scope.
