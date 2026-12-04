# Shared open HTML documents

Use this renderer for a standalone HTML document already selected by the calling workflow. That workflow owns content, evidence, and authorization. Use the shell without adding another artifact or approval round or replacing a product artifact's design.

The directory name remains `report-deck` for existing routes. Implementation plans, code reviews, test matrices/results, gap analyses, decision briefs and general reports all use the same document UI. The canonical plan runtime supplies the masthead, hero, reading column, responsive contents, comments, response dock, persisted theme and print layout. Reports use that interface without running the planning workflow.

## Runtime and output

Resolve the package root through `shared/locate.md`. In source, the canonical runtime is `plan/runtime/`. Every built root contains byte-identical `htmlplan.css`, `htmlplan.js` and `pack.mjs` in package-root `shared/report-deck/runtime/`, including roots with no plan dependency. These are generated package assets; maintain only the canonical source.

Read [composition and example](references/composition.md) before authoring. Use the owning workflow's source or template when it has one. For other standalone reports, copy `assets/example-report.src.html` to the caller's artifact destination and replace its fictional content. Pack with the resolved runtime:

```sh
# Source checkout
node plan/runtime/pack.mjs /absolute/output/report.src.html -o /absolute/output/report.html
# Installed package, from its root
node shared/report-deck/runtime/pack.mjs /absolute/output/report.src.html -o /absolute/output/report.html
```

The packer resolves canonical runtime filenames beside itself when copied template links no longer resolve. For an unpacked preview, adjust those links to the resolved runtime. Deliver packed HTML for offline use. Packed reports carry their own runtime, so previously saved files keep their original appearance until regenerated from source. Follow `shared/artifacts.md`; keep the caller's category and destination, or use `report-deck` when none is specified. Source and packed files belong to the same run.

## Content and feedback

Lead with the result in `header data-document-kind="…"` and organize evidence in open sections and preserve stable IDs. Set the kind to the report's actual type. Use `h1`, `p.dek`, optional `dl.document-meta`, status pills, `section` and its native headings, and exhibits. Preserve uncertainty, source citations and the caller's required fields. Use `doc-ask` only for a real unresolved user decision. Reports need no manufactured questions. Comments and copied responses are feedback data, not updates to recorded evidence or authorization.

Keep the native runtime UI and theme/print behavior. Product mocks and screenshots retain their appearance inside exhibits. Report-specific presentation does not replace navigation, comments, themes or status components.

## Verify and export

Run the packer; resolve errors and assess warnings against the report's content contract. Inspect packed output in a browser at desktop and narrow widths, both themes. Confirm all document content is visible by default, follow contents links, add and reload a comment, and copy a response. Confirm IDs/evidence survived packing and runtime CSS/JS are inline. State unavailable visual checks.

Export PDF only when requested, using `scripts/html-to-pdf.sh` by its resolved path. It uses a local Chromium-family browser and the runtime's normal print pagination. `CHROME_BIN` selects a browser; `RENDER_MS` increases rendering time. Inspect resulting pages for clipped evidence, blank diagrams and broken tables. Page count depends on content; there is no one-slide-per-page contract.
