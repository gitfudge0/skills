# Design system

Internal capability: enter through the owning public skill. For package addresses, use `shared/locate.md` at the ancestor containing `.fudge-package.json` (installed) or `scripts/skill-manifest.json` (source). This guide’s own references stay relative to it.

Turn source material into the design rules and specimens the requested work needs. Keep the source's identity, distinguish observed values from inferred choices, and stop at the requested scope.

## Discover and maintain the system

For visual design and polish, inspect project instructions, existing design docs, theme and token sources, shared components, variants and nearby screens. Trace an actual consumer to the source, including theme overrides and generated files. Prefer the owning source over generated output. Resolve conflicting conventions by product area and actual usage. Surface any consequential unresolved conflict before broad changes.

For requested UI implementation or applied polish, maintain the system as part of the edit.

1. Reuse a sound existing rule. Fix a component bypassing it at the consumer. If the shared rule itself is wrong, identify affected consumers and check them before and after. Keep narrower variants scoped when global changes would alter unrelated behavior.
2. For partial or implicit systems, consolidate demonstrated patterns in place. If none exists, establish a small working foundation in the project's native styling mechanism covering the requested UI. Define reusable values and semantic roles, component defaults and composition rules. Connect them to the rendered UI immediately. Avoid speculative scales or a token for every literal.
3. Keep reusable values in tokens, behavior and variants in shared components, and judgment such as grouping or emphasis in durable guidelines. Explain exceptional local choices at their owner. Update existing guidance in place. Without a home for reusable rules, create `DESIGN.md` and use `COMPONENTS.md` only for substantial component contracts. Reference the implementation instead of copying mutable values.
4. Make the rules discoverable for future agents. Reuse the project's instruction mechanism. Follow `shared/working-defaults.md` for governing instructions. If a pointer is missing and authorized, add a short scoped link in the existing instruction file. Otherwise propose the exact pointer and destination without editing that file or blocking the UI work. Direct UI work to read the rules, use existing tokens and components, extend their source for reusable changes and verify affected states. Preserve unrelated instructions and avoid duplicate sections on repeated runs. Confirm a future component can follow the documented path to the working definitions.

For critique or design-only outputs, keep proposed system changes in the requested deliverable. Never edit project instructions, themes or production UI for an artifact-only request.

## Choose the deliverable

| Request | Appropriate output |
|---|---|
| Audit, advice, or direction only | Findings in the requested format; no files by default. |
| Tokens or visual style | A design document or token artifact, informed by the project's existing theme where available. Add a visual specimen when seeing the values would help assess them or the user asks for one. |
| A component or bounded component set | Contracts and specimens for those components and their relevant states. Reference existing tokens where available; record proposed shared values in the design deliverable. |
| Full design system | A coherent token/rule source, component contracts, and visual specimens covering the agreed product scope. `DESIGN.md`, `DESIGN.html`, `COMPONENTS.md`, and `COMPONENTS.html` are one useful form, not a mandatory file set. |
| High-fidelity screens from a wireframe | The requested screens or board, using the applicable tokens and component rules. A full design system is not a prerequisite. |

Use the project's established artifact names and locations when present for product deliverables — `DESIGN.md`, `DESIGN.html`, `COMPONENTS.md`, `COMPONENTS.html`, and applied tokens. Review-only artifacts (style specimens, style galleries, and hi-fi screen boards) are not project deliverables; see Output location below for where they go. For a design-only request, inspect and reference the app's theme as needed; change production theme or code only when the user requests application or implementation. A new design token artifact can hold proposed values without changing the app. Do not create a second source of truth merely to fill a template. For a full system, inventory the product surfaces and reusable patterns before deciding coverage; for a narrow request, inspect only the source needed to avoid inconsistency.

## Output location

For HTML outputs, follow package-root `shared/artifact-design.md`. Specimens keep their project-owned visual design. Use the open document shell for a selected standalone report about them, not in place of the specimens or the project's established format.

Follow package-root `shared/artifacts.md` for path resolution, caller overrides, collision handling, and repository exclusions. The default artifact category is `design-system`. Product files retain their established project locations; a chat-only answer creates no artifact.

## Rules that apply at every size

1. **One authority for each value or rule.** Identify the existing theme, CSS, token file, or design document that owns implemented values. Design proposals may have their own declared authority until applied. A specimen or framework mapping references its declared source; a necessary self-contained copy is checked against it. If both `DESIGN.md` and `DESIGN.html` are made from scratch, state which owns values and which is a rendered or copied view.
2. **Evidence stays visible.** Separate exact extraction, visual estimates, normalization, and defaults. A static image cannot establish interaction states, motion, shadows, focus behavior, or a second theme. Record material assumptions beside the relevant rule or in a concise assumptions section.
3. **Coverage follows use.** Define themes, token groups, components, variants, states, and framework mappings that the request and product actually need. Add a second theme when requested or supported by the product brief or existing system. Include accessibility and reduced-motion behavior where the relevant component or motion is specified; do not invent an exhaustive catalog to complete a checklist.
4. **Verify produced outputs.** Check that referenced tokens exist, copies agree with their authority, and rendered specimens show the relevant behavior. Run conditional checks only for files and properties actually produced. A reviewer reruns checks rather than relying on a producer's claim.

## Routes

- [Extract taste](references/extract-taste.md) for a visual reference study, designing in a source’s style or reusing a saved taste canvas.
- For extracting tokens and style rules from an image, brand material, brief, or existing product, read [token extraction](references/token-extraction.md).
- For mapping chosen tokens or components into a target stack, read [framework mappings](references/framework-mappings.md). Map only when the target is known and the request needs implementation guidance.
- For reusable component coverage, read [component inventory](references/component-inventory.md). A wireframe is useful evidence, not a universal prerequisite.
- For converting an existing wireframe into high-fidelity screens, read [high-fidelity conversion](references/hifi-conversion.md). Apply 1:1 parity only when that conversion is the task.

## Verification

Inspect the actual deliverables. For HTML using copied token CSS, compare the copied block with its declared source. Check raw color values outside that block only when the artifact is meant to consume tokens exclusively; inspect CSS declarations, not documentation text or specimen labels. If a screen conversion promises parity with a wireframe, compare the actual frame IDs, labels, and actions in the relevant scope, not a raw substring count. Report observed mismatches and checks performed, without treating absent optional files as failures.

## Scope examples

**Narrow request:** “Make our error colors consistent.” Read the existing semantic tokens and affected error states. Propose or apply the requested token mapping, show one relevant specimen if useful, and verify contrast and state coverage. Do not create a component catalog or second theme without a reason.

**Full system request:** Inventory the agreed product surfaces, declare the existing token source or proposed authority, define semantic tokens and required component states, then generate specimens from that authority. A token change must reach its specimens and stack mappings; copied values must be compared with the source.
