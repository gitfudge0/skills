# Rendering

Render only the consolidated result, from memory or `findings.json` according to the root’s persistence rule, and leave out dropped findings. In orchestrated mode the root-approved set is the only source. The render pass never adds, removes, merges, splits, or reclassifies a finding.

## Layers

1. **Verdict.** One line, always, in the format from SKILL.md.
2. **List.** One line per finding: severity, ID, title, area. Add `SUSPECTED` or `pre-existing` after the title when they apply.
3. **Detail.** Cause, Impact (only when present), Fix, Rule (conventions only), Where. Where is always last. HTML uses shared open document sections with recorded evidence (see HTML below).

After the findings come two short blocks. **For the team** lists `team` findings, one line each (title, then fix), and is skipped when there are none. **Method** summarizes the recorded method (in memory or `method.md`), collapsed where the medium allows it and 2 to 4 lines in chat.

## Depth

For chat and other text media, depth depends on how many author findings you render. HTML always keeps each finding and its recorded evidence visible, including a single finding.

- **Up to 4.** Flat. Verdict, then each finding with its detail. No separate list.
- **5 to 14.** Verdict, the one-line list, then detail on demand (collapsed, threaded, or below the list).
- **15 or more.** Same as 5 to 14, plus a "Fix these first" list of the few that matter most, in order, and a "Not worth your time" note naming what the author can skip.

Grouping is a separate choice, driven by the PR's shape. One repo and one area gets no headings. One repo with several areas groups by area. A cross-repo change groups by repo. A 40-file PR with 2 findings renders flat with repo labels. A 3-file PR with 12 findings renders fully layered with no headings.

On a re-review, render only the delta, in three groups: fixed, still open, new.

## Chat

The default medium. Verdict, the one-line table when depth calls for it, detail, then Method. At 15 or more findings, give nits a table line only and add their detail when asked.

Example with the two worked findings (2 findings, so flat):

```
Mergeable after fixes — 0 blockers · 2 should-fix · 0 nits · CI: passed

🟠 R1 Admin creates staff → no invite arrives; sign-in remains blocked
Cause: the invite call is commented out, and nothing re-sends it later.
Fix: hold the UI until the follow-up lands; the follow-up backfills accounts never sent an invite.
Where: app/services/admin/create_support_staff_service.rb:28

🟠 R2 Physician enters patient's email → form says 'taken'
Cause: the check searches every account type, with no rate limit.
Impact: confirms that a person is a patient in the system.
Fix: add rate_limit; leave patient accounts out of the check.
Where: app/controllers/admin/support_staff_controller.rb (validate_email)

Method: CI passed. Read 6 files fully, skimmed 3, skipped 1 generated.
2 prior comments: 1 agree, 1 rebuttal-checked (the callback doesn't send the invite).
Not checked: mailer templates.
```

With 5 or more findings, put a table between the verdict and the detail:

```
|    | ID | Finding | Area |
|----|----|---------|------|
| 🟠 | R1 | Admin creates staff → no invite arrives; sign-in remains blocked | admin staff |
```

## Slack

Apply package-root `shared/working-defaults.md` before posting the message and thread; it owns the draft-first gate and authorization precedence.

The message holds the verdict and the one-line list, then stops. Show the area, not file paths. Slack has no collapse, so the thread holds the detail at every depth:

- one reply per blocker
- then one reply with every should-fix, then every nit, with the Method lines at the end

```
Mergeable after fixes — 0 blockers · 2 should-fix · 0 nits · CI: passed
example-org/admin-portal #61

🟠 R1 Admin creates staff → no invite arrives; sign-in remains blocked · admin staff
🟠 R2 Physician enters patient's email → form says 'taken' · admin staff

Detail in thread
```

Thread reply:

```
🟠 R1 Admin creates staff → no invite arrives; sign-in remains blocked
Cause: the invite call is commented out, and nothing re-sends it later.
Fix: hold the UI until the follow-up lands; the follow-up backfills accounts never sent an invite.
Where: create_support_staff_service.rb:28

🟠 R2 Physician enters patient's email → form says 'taken'
Cause: the check searches every account type, with no rate limit.
Impact: confirms that a person is a patient in the system.
Fix: add rate_limit; leave patient accounts out of the check.
Where: support_staff_controller.rb (validate_email)

Method: CI passed · 6 read fully, 3 skimmed · 2 prior comments checked
```

## GitHub (`pr`)

Interactive posting follows package-root `shared/working-defaults.md`. CI posting follows `ci.md` for configured authorization, markers, inline scope and re-runs.

Post one summary comment. It holds the verdict as a heading, the one-line list as a table, one `<details>` block per finding, the team section, and Method in its own `<details>` block. Then post one inline review comment per blocker, anchored to its line. The inline comment is one sentence plus a pointer to the summary. Never copy the full finding inline.

````markdown
## Mergeable after fixes — 0 blockers · 2 should-fix · 0 nits · CI: passed

|    | ID | Finding | Area |
|----|----|---------|------|
| 🟠 | R1 | Admin creates staff → no invite arrives; sign-in remains blocked | admin staff |
| 🟠 | R2 | Physician enters patient's email → form says 'taken' | admin staff |

<!-- one <details> block per finding; R1's is left out here -->
<details>
<summary>🟠 R2 Physician enters patient's email → form says 'taken'</summary>

**Cause.** The check searches every account type, with no rate limit.
**Impact.** Confirms that a person is a patient in the system.
**Fix.** Add `rate_limit`; leave patient accounts out of the check.
**Where.** `app/controllers/admin/support_staff_controller.rb` (`validate_email`)
</details>

<details>
<summary>Method</summary>

CI passed. Read 6 files fully, skimmed 3, skipped 1 generated. ...
</details>
````

An inline comment for a blocker:

```
🔴 R3: the refund is issued before the order is locked. Detail in the summary comment.
```

## HTML

Resolve the unique default review directory through package-root `shared/artifacts.md`; place `review.html` there. A caller supplies its exact destination. Preserve existing artifacts unless deliberately re-rendering the identified review.

Use the actual bundled HTML plan renderer, not a review-specific imitation. Copy `assets/example-review.src.html`, replace only its recorded review content, and pack it with the shared runtime. `assets/example-review.html` is the portable packed example, generated from that source. HTML keeps the same masthead, hero, open sections, contents rail, comment controls and response dock as HTML plans. Use only shared components; do not add custom CSS, layout overrides, separate statistics, filtering or alternate navigation.

Resolve the shared runtime from the package root:

- Source checkout: `plan/runtime/` beside `fudge-review/`.
- Installed review package: `shared/report-deck/runtime/`.
- Review bundled inside another root: the same package-root `shared/report-deck/runtime/`.

Every built root bundles all three canonical runtime files (`htmlplan.css`, `htmlplan.js`, `pack.mjs`) under the shared report directory; read package-root `shared/report-deck/guide.md` for the common report contract. Do not copy a fork of these files into review assets. The source template uses checkout-relative links `../../plan/runtime/htmlplan.css` and `../../plan/runtime/htmlplan.js`. For an unpacked installed preview or a source copied to a review output directory, replace only those two link paths with paths to the resolved shared runtime. The packer resolves linked basenames from its own runtime directory as a fallback, so it can also pack the unchanged bundled source inside an isolated installed package.

Source-checkout example:

```sh
node plan/runtime/pack.mjs fudge-review/assets/example-review.src.html -o fudge-review/assets/example-review.html
```

Installed-package example, run from the package root:

```sh
node shared/report-deck/runtime/pack.mjs assets/example-review.src.html -o /absolute/review/output/review.html
```

For a real report, pack the edited review source at its caller-resolved output location instead of overwriting the bundled example. The packed report inlines the exact shared CSS/JS and works offline. External PR links are navigation only. No reviewed repository files need to be available during rendering.

## HTML review sections

Use `header data-document-kind="Code review"`. The first heading names the review. Immediately below it, render the complete recorded subject-aware verdict line and CI qualifications in `p.dek`, then known repository, PR or local scope, round, head/base and date fields in `dl.document-meta`. Do not replace the verdict with a planning goal.

An opening “Review at a glance” section may show a linked table of recorded findings and statuses. Put the detail in the open “Findings and evidence” section and group by affected behavior, never by file or implementation step. Give each finding an `article id="R<n>"` and an `h3` that carries its stable ID, exact symptom title, severity, status and any recorded confidence/origin exceptions. Use shared `span.pill` classes: `red` for blocker, `amber` for should-fix, neutral for nit and `green` for fixed. Keep `SUSPECTED` and `pre-existing` visible; verified/introduced are implicit defaults.

Example shape:

```html
<section id="findings">
  <h2>Findings and evidence</h2>
  <article id="R2">
    <h3>R2 · Slow charge outlasts the job timeout → customer is charged twice
      <span class="pill red">blocker</span>
      <span class="pill">open · still open</span></h3>
    <p class="document-note"><strong>Fix.</strong> Recorded fix text.</p>
    <h4 id="R2-cause">Cause</h4>
    <p>Recorded cause text.</p>
    <doc-code lang="text" title="Recorded evidence · R2">
<script type="text/plain">
Recorded evidence text.
</script>
    </doc-code>
    <h4 id="R2-where">Where</h4>
    <p><code>retry-worker/src/queue-consumer.ts:41-63</code></p>
  </article>
</section>
```

Show the recorded Cause and the exact `evidence` string together. Put block source inside the shared runtime's inert `script type="text/plain"` wrapper, as the template does. Show Where last. A plain-text `doc-code` can display evidence or recorded locations without pretending those are executable source excerpts. Use a code excerpt only if it already occurs in approved evidence. Never add `src`, `ref`, source-reading `doc-calls`, fabricated code, or fresh source retrieval during packing.

Colocate the recorded Fix with the finding, including optional Impact, Rule and `status_reason` where recorded. Preserve suspected evidence and what would settle it. Finish with “For the team” (omit when empty) and “Method and coverage” sections, preserving existing content and stable IDs. For zero author findings, state “No author findings in this review” in the opening section. Do not use an empty findings section or turn report evidence into a disclosure.

Re-review keeps stable IDs and renders only the recorded delta. Label fixed / still open / new beside findings instead of creating a second status hierarchy. An open finding is new when `round_found` equals this round; status remains the recorded `open`. Keep `no-longer-applies` distinct with its recorded reason. Omit dropped findings. Counts always describe the complete recorded open author set.

## HTML comments and fidelity

Keep the shared comment buttons and response dock. Comments and copied responses are feedback data, not approval, merge readiness, or triage changes. Re-verify user feedback before changing the recorded findings. Do not add `doc-ask` planning questions, schema editing, or runnable mock controls. The shared runtime owns the persisted theme control and light print behavior. All findings and supporting sections stay in the document flow. Review does not add bespoke filters, theme scripts, or print state hooks.

Escape recorded prose and attributes. Evidence inside inert `script type="text/plain"` is raw source text, not HTML entities or executable JavaScript. If recorded evidence contains a closing script tag, use the runtime-supported `textarea class="src"` wrapper with HTML-escaped text instead; this preserves the evidence without ending the inert source wrapper or altering its characters. Validate navigation URLs. Preserve the approved IDs, content, severity, status, confidence and origin. Compare the source and packed report content and verify inline CSS/JS match the resolved shared runtime before sharing. Regenerate the packed example after source or shared runtime changes; never hand-edit the packed runtime.

## Readiness wording

Use the subject-aware, CI-aware verdict rules in the review root. A local review with any open actionable author blocker or should-fix says “Needs changes” (`needs-changes`); otherwise it says “No blocking findings” (`no-blocking-findings`). Neither mergeable label applies to local reviews. The “Mergeable after fixes” examples above illustrate PR reviews only. For PRs, use “Mergeable” only when applicable CI passes and no blocking findings remain. Failed or pending checks qualify readiness explicitly; no checks means runtime/build verification is absent. Render only recorded evidence and never imply static tracing executed the application.
