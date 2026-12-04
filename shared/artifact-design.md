# Artifact design

Use this policy when a skill is delivering an HTML artifact. Keep the selected medium, destination, and scope. A chat answer, Markdown or tracker handoff, PR body, native host plan or review, or established project format stays in that format. Follow host delivery rules. Do not add an HTML copy, change permissions, or introduce another review or approval step just to apply a design.

## Standalone HTML documents

Use the approved open document layout in [the shared document renderer](shared/report-deck/guide.md). Lead with the result or the reader's next action. Give the reader a visible section order to follow, use tables or exhibits where they clarify the evidence, and keep decisions, supporting evidence, and applicable scope, checks, and build details visible in the reading flow. Use meaningful headings for the actual document, not a fixed set copied from a different workflow. Do not hide substantive content in accordions, collapsed code, or decision-dependent panels.

| Deliverable | Source to adapt |
|---|---|
| Implementation plan | Plan's open plan example and reading order. |
| Code review | Review's HTML example with findings, evidence, and coverage. |
| Formal test matrix or execution results | Test-plan's HTML example, preserving cases and their actual status. |
| Gap analysis | Gap-analysis's HTML template populated from its structured data. |
| Decision brief | Decision-room's HTML example, with recommendation and limits. |
| General report or other standalone analysis | The shared guide's open report example. |

Use the specialist source when the task already routes to its owner. An optional report from another skill can use the general example without importing or running a new workflow. The selected skill still owns the content, evidence, and authorization. The shared runtime owns the document UI. Do not copy or fork the styling.

## Product and design artifacts

| Deliverable | Design to preserve |
|---|---|
| Static UI mock | Match the product's visual language and target viewport or component size. Use an actual-size canvas or comparison board only when it helps assess the relevant frames. |
| Runnable UI prototype | Preserve the product styling and working interactions. Keep task, state, and reset controls usable in the original environment. |
| Design-system specimen | Preserve the project-owned tokens, components, themes, and dimensions. Follow an established product format where one exists. |

Do not restyle these artifacts as documents or change their intrinsic dimensions to fit the document column. When an already requested report uses them as evidence, preserve their appearance in the exhibit and keep the shared shell around the report itself. If a preview fits the column, keep the actual-size artifact available for inspection.
