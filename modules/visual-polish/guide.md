# Visual polish

Internal workflow of `fudge:design`. Resolve package addresses using `shared/locate.md`. Use this directly for existing UI refinement and on the first rendered candidate of finished visual work. Reuse evidence from the parent task. A targeted request needs only the relevant passes and affected neighbors.

## Establish the baseline

Identify what the user must notice and do. Preserve content, data, status meanings, actions, brand, layout and density unless changing them is part of the brief. Capture the affected state before edits, including viewport, theme and representative data. For a new screen use its first draft. With only a screenshot, describe visible relationships, label estimates and avoid claims about CSS, hidden behavior or other sizes.

Use the system discovery and update procedure in `references/modules/design-system/guide.md`. Compare the rendered baseline to the actual rules and peer components. For each material issue identify the visible symptom, task effect and owning layer. For example, a card with 19px padding beside peers using the existing 16px card inset needs the shared inset. Changing the global spacing scale would affect unrelated screens.

## Inspect in order

Use these as questions, not a quota for changes. Skip sound choices. Measure from rendered styles where possible and prefer the product's own visual language.

| Pass | Inspect and correct | Reusable decision |
|---|---|---|
| Spacing | Compare equivalent insets, row gaps and space between groups. Keep dense tools scannable. | Spacing scale and density rules |
| Surfaces | Remove redundant nested boundaries where grouping remains clear. Reconcile corners, elevation and backgrounds. | Surface roles and containment rules |
| Alignment | Trace common edges, baselines, navigation depth and control heights across rows. | Grid and component layout contracts |
| Icons and color | Check optical size, strokes, selection and status cues. Avoid color-only meaning and gratuitous decoration. | Icon slots and semantic color roles |
| Typography | Compare heading, label, value and metadata roles. Check contrast, numerals, wrapping and long strings. | Type roles and line heights |
| Hierarchy | Identify what draws the eye first. Restore the primary value or action and quiet competing elements. | Emphasis and action priority rules |
| Information density | Group supporting facts, remove redundant decoration and preserve exceptions, discoverability and access. | Composition and disclosure rules |

For example, keep an overdue $128 electric bill overdue with its original amount and date. Never invent chart data, replace difficult content or hide a warning to improve a comparison. Use `references/modules/design-for-recognition/guide.md` for composition and `references/modules/accessible-ui/guide.md` for accessibility questions.

## Apply and verify

For project edits, update missing reusable rules at their owner first, then consume them in the scoped UI. Verify that the project guidance points to the rules and the rules point to the implementation. For missing links follow the design-system guide, including its authorization limits. For critique, return prioritized findings and proposed corrections only. For mock-only work apply refinements inside the deliverable. Avoid product-wide migrations and edits made solely to demonstrate activity.

Render again with matching content and conditions. Compare the affected area and representative consumers of changed shared definitions. Check relevant widths, themes, focus, selection, error and empty states, wrapping, overflow, contrast and the original actions. Use `references/modules/design-qa/guide.md` for deeper inspection. Fix and recheck regressions. Stop when the original issue is resolved or the evidence supports leaving the UI unchanged.

Report the meaningful before/after differences, where reusable decisions live, what consumed them and the checks actually performed. If rendering is blocked, distinguish source checks from visual evidence and state what remains unverified.
