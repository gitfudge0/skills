# Report composition

`../assets/example-report.src.html` is the editable native-runtime example; `../assets/example-report.html` is its generated offline counterpart. Copy the source rather than editing packed runtime bytes.

## Shell

Use `html lang`, UTF-8, viewport, a short document title, canonical `htmlplan.css` and deferred `htmlplan.js`. The source example links checkout assets at `../../../plan/runtime/`; installed runtime resolution is in the parent guide.

Use a direct `header data-document-kind="Report"` and a sibling `main`. Use the appropriate kind when this is a more specific report. Inside the header, put the title in `h1`, the result or scope in `p.dek`, and known sources, dates or coverage in an optional `dl.document-meta`. Group each field as `<div><dt>Label</dt><dd>Value</dd></div>`. The runtime draws the masthead, decorative mark and divider. Do not supply a second set of chrome.

Use open top-level `section id="stable-id"` blocks in `main` with a direct `h2` and any supporting `h3` and `h4`. Lead with the result, recommendation or review summary. Use a short `document-brief` list for real reader actions, a `document-note` for significant context, and a native table for useful comparisons. Follow with evidence, actual gaps and applicable scope or checks. Preserve stable IDs across refreshes. Keep proofs, rows and supporting detail visible with no expanders.

## Evidence and decisions

Choose exhibits that prove the claim: `doc-code` for recorded text/code, `doc-flow` for flows, `doc-schema` for structure, `doc-quote` for attributed source text, and `doc-shot`/`doc-mock` for visual evidence. Use plain tables for row and column comparisons. `doc-note` holds explanation beside that exhibit. Use the runtime's own components rather than adding report-specific cards, filters or slide navigation.

`span.pill` gives status with explicit text: neutral for information, `green` for completed/passed, `amber` for caution/pending and `red` for failed/blocking. The word carries meaning as well as color. Keep uncertainty labels next to the content they qualify.

Preserve recorded text as inert content. Escape prose/attributes. For `doc-code`, use `script type="text/plain"`; when text contains a closing script tag, use HTML-escaped `textarea class="src"` instead. Never execute report evidence as JavaScript. Avoid external resource dependencies in offline output.

When a genuine decision is requested, place `doc-ask id="stable-id"` in the pertinent visible section, with named native controls and a recommendation where supported by evidence. Leave settled decisions as recorded prose. Native comments and the copied response collect feedback without modifying the report's source of truth.

## Generation and fidelity

Regenerate the example from the source checkout:

```sh
node plan/runtime/pack.mjs shared/report-deck/assets/example-report.src.html -o shared/report-deck/assets/example-report.html
```

Keep the shared runtime's masthead, hero, spacing, fonts, open section layout, responsive contents, theme control, comment surfaces and response dock. Additional styling belongs only inside an exhibit that needs its own layout. Verify the source and packed report preserve IDs, citations, statuses and evidence. Packer warnings are suggestions unless they expose a real rendering or content error.
