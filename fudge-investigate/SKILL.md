---
name: fudge:investigate
description: "Explain code, trace a regression, diagnose slow performance, or find the cause of a failure or design decision without edits. For repairs use fudge:bug-fix. For measured improvements use fudge:optimise-performance."
---

# fudge:investigate

Use `shared/locate.md` and its common guidance from the ancestor containing `.fudge-package.json` or `scripts/skill-manifest.json`.

For a requested standalone HTML explanation, use package-root `shared/artifact-design.md`. The investigation stays read-only.

## Workflow

Own one named question and its evidence boundary. Inspect governing instructions, the relevant entry point, current runtime flow, owning layer, direct callers and data/external boundaries. Follow dependencies only while they can change the answer; stop when evidence answers the question or further cost exceeds its value. Simple questions need no mandatory multi-agent routine.

Use history, blame, PR discussion or decision records when the question concerns rationale or a regression. Distinguish what current code does from what historical authors intended; missing history is a limit, not permission to invent intent. Cite exact source paths/lines and revisions, and link supplied records when available.

For live or captured trace forensics, first confirm access and a safe read-only collection method. Bound the time window and request/session identity; reduce noise to relevant events, timings and errors, then map signals to source and runtime boundaries. Keep confirmed observations separate from causal hypotheses; identify confounds and the evidence that would confirm or falsify each material hypothesis. Do not claim execution from code inspection or fabricate unavailable traces.

Return the explanation or cause, cited evidence, uncertainty, and the smallest useful next diagnostic step. No unrequested fixes, prototypes, product edits or external writes. Safe local read-only checks may corroborate the answer; do not trigger mutating jobs or live traffic merely to collect evidence.
