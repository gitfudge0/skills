---
name: fudge:design
description: "Shape, review, and build designs from concrete tasks. Use for UI/UX reviews of whether a feature serves its purpose, feature behavior, research, copy, navigation, accessibility, visual design, extracting taste from visual references, designing in a reference’s style, polishing existing UI, design systems, scoped UI components, design QA, or runnable experiments."
---

# fudge:design

Use a concrete case to discover what the design needs to do. Give the idea enough form to inspect or try it, follow what happens, and revise the design in light of the evidence. Own the work through the requested endpoint.

## Choose the endpoint

Start at the level of the request. A label request can end with labels. A mock with settled requirements goes straight to the visual draft, and a named experiment goes straight to the runnable question. Move between guides when a finding changes the decision or the requested output.

| Request | Guidance and output |
|---|---|
| Polish existing UI, make it feel less generic, or resolve inconsistent visual treatment | `references/modules/visual-polish/guide.md` directly, scoped to the requested surface |
| Review whether a feature, screen, or control serves its purpose | [Feature review](references/feature-review.md) for user questions, interface evidence, and prioritized findings |
| Research what people need or understand | `references/modules/ux-research/guide.md` for discovery, task-based evaluation, or synthesis |
| Shape or review behavior across roles, states, and recovery | `references/modules/interaction-design/guide.md` for a checkable behavior contract |
| Review or write copy, navigation, and forms | `references/modules/content-architecture/guide.md` for the path and language in context |
| Assess or improve accessibility | `references/modules/accessible-ui/guide.md` for scoped guidance, audit, or fix and retest |
| Define or assess task success | `references/modules/experience-measurement/guide.md` for measurement and comparison |
| Design or critique hierarchy, layout, typography, and controls | `references/modules/design-for-recognition/guide.md` for visual direction grounded in the task |
| Design motion or microinteractions | `references/modules/design-for-recognition/guide.md` for motion across state changes and rendered review |
| Show or compare screens | `references/modules/ui-mock/guide.md` in artifact-only mode for a rendered static draft |
| Resolve an interaction, API, algorithm, or performance question empirically | `references/modules/design-experiment/guide.md` for an isolated runnable experiment and observed results |
| Extract taste, design in a reference’s style, or reuse a saved taste study | `references/modules/design-system/guide.md` → Extract taste for a style study or direct application |
| Establish tokens, theming, or reusable component rules | `references/modules/design-system/guide.md` for design systems |
| Implement specific UI components | [Component build](references/component-build.md) for the requested implementation and verification |
| Compare built UI with a chosen design | `references/modules/design-qa/guide.md` for fidelity, task completeness, and retests |
| Prepare a visual draft and durable project rules | [Design draft and project rules](references/design-package.md) |

Use feature review for a broad UI/UX critique of an existing or proposed design, including when there is no approved spec. Use the narrower route when the request names a specific comparison, accessibility criterion, wording issue, or other bounded question.

## Visual work

Before creating or refining UI, discover the applicable system with `references/modules/design-system/guide.md`. For an existing UI polish request, go straight to refinement. Infer this route from intent even without the word “polish”. Preserve settled UX and skip unrelated exploration. Apply requested edits to an editable target, including the reusable foundations they need. Respect critique-only, proposal, screenshot and mock boundaries.

For applied project UI work, check the handoff to the next agent before finishing. When no system exists, even for a small UI, establish shared styles, use them in the UI, write the reusable rules in `DESIGN.md` and link them from `AGENTS.md` (or existing equivalents). Verify the files and references on disk. A chat explanation alone leaves future work without guidance. Respect explicit file limits and report any deferred handoff.

For every finished screen, component, high-fidelity mock or visual prototype, run `references/modules/visual-polish/guide.md` on the rendered candidate before delivery, even when polish was implicit. Reuse that inspection as the visual refinement step below. Skip this for research, rough wireframes, copy alone and nonvisual experiments.

## Work the decision

1. **Start with intent and context.** Identify the person or caller, their goal, realistic input, and observable result. Use relevant evidence and constraints such as product rules, platform, language, input methods, and context of use. Follow the task from entry through completion and any interruption, error, or return that changes the design. Identify where naming, grouping, defaults, or contextual help could reduce unnecessary mental effort.
2. **Explore and choose a direction.** Ask what the person needs to know or do at the consequential moment. When the direction is materially open, compare approaches that organize the task or express its purpose in different ways. Name what each would make easier or harder and choose on the basis of the goal, context, and constraints. For visual work, let one idea guide the composition, type, color, and interaction. Use established patterns for routine decisions and bring consequential unsettled choices to the user or authorized owner while continuing settled work.
3. **Make the decision tangible.** Match fidelity to the question. Compare labels in context, render a composition with realistic content, walk a transition, observe participants, or run a technical harness. Before an experiment, name the observation that would change the choice. For each consequential interaction, make the trigger, immediate feedback, outcome, and recovery clear. Where automation matters, make its capabilities, limits, and uncertainty legible. State what it will do and when, and keep review, correction, cancellation, or recovery available where the contract supports them.
4. **Critique the result and refine it.** Check task effectiveness and, where the brief calls for visual work, creative quality on their own evidence. Use `references/modules/design-for-recognition/guide.md` to inspect rendered states and viewports, link findings to their effect on the task or chosen direction, and recheck material fixes. Deliver the requested copy, critique, contract, mock, prototype, or component. Distinguish requirements, proposals, expert inspection, participant evidence, and simulated or live results. Record durable rules only when the request or a reusable contract warrants them.

For screen designs, identify the exact screen, affected states and whether the user needs static frames or a working interaction. Resolve these from the brief and references first. Ask only about material ambiguity before building. Keep board controls separate from static frame content. Use settled sample data and leave product controls inert in static frames.

When exploring an open direction, compare rough alternatives before polishing. Use the project’s component catalogue and reference screens where available. Check every component family across variants and affected states against them, and flag gaps before introducing a new pattern.

Before presenting, state what opens by default and what the user needs to decide there. Count visible actions per task, remove repeated facts and controls, and defer secondary detail that competes with that decision. Check the requested states in the actual deliverable, including any requested motion or replay.

For user-facing mocks and UI prototypes, inspect the opening and consequential states with realistic content. When motion can clarify a change, design it alongside the state transition and verify how it behaves when interrupted and with reduced motion. Report observed behavior, rendered visual findings, and any gaps in coverage.

For component work, inspect the result in context at relevant sizes and input methods. Include keyboard and focus behavior, feedback, and consequential empty or error states as applicable. For code changes, run relevant project checks and read their raw output.

For example, an AI composer can keep the follow-up as a draft while a reply is pending or let the person queue it. Compare the effort of sending later with the risk of dispatching something unexpectedly. If the person queues a message, explain when it will send and what happens if the reply fails. Walk the pending, failure, and recovery states in the prototype. A participant task can establish whether someone understood those outcomes.

## Locate and use guidance

Resolve `references/modules/`, `references/roots/`, and `shared/` from the nearest ancestor containing `.fudge-package.json`, or from the source checkout containing `scripts/skill-manifest.json`. Use `shared/locate.md` for source mappings. Links to this guide’s own references stay relative to this file. Load only guidance that changes or verifies the selected decision.

Use `shared/execution.md` for implementation and verification, `shared/writing.md` for prose, and `shared/artifacts.md` for artifacts. When HTML is the selected deliverable, use package-root `shared/artifact-design.md` to distinguish reports from mocks, prototypes, and specimens that retain their product UI. Discuss or draft at the caller’s scope. Broader production integration and delivery use `fudge:ship`; controlled before/after appearance checks for behavior-preserving migrations use `fudge:visual-parity`. When called by shipping, honor the caller’s scope, settled decisions, and destination, and return evidence to the caller.
