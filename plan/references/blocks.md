# Blocks

Every block's **source text goes in `<script type="text/plain">…</script>` as its first child**. Inside it `<`, `>` and generics are safe. Without it the first stray `<` cuts the block short, and pack reports an error.

One convention runs through the line-based blocks: start a line with **`+`** for added or proposed, **`-`** for removed, **`~`** for changed.

The canonical runtime supplies the masthead, hero, full-width divider, reading column, responsive contents and response dock. Use a direct `header data-document-kind="…"` and sibling `main`. The hero holds the `h1`, optional `p.dek`, and optional `dl.document-meta` with one `<div><dt>Label</dt><dd>Value</dd></div>` per known field. Omit unknown metadata. The desktop contents rail links to the direct `section` children of `main`. Narrow screens use the dock's contents button. Dark is the default. A saved `htmlplan-theme` choice takes precedence over explicit `data-theme`. Print uses the light palette and hides controls. Do not add a document skin, chrome markup or a theme script. Mock-specific app styling stays scoped to the mock.

## Open sections

```html
<main data-plan-size="bounded">
  <section id="start" data-contents="Your part">
    <div class="document-brief">
      <h2>Your part</h2>
      <ol><li><span><strong>Check the behaviour table.</strong> Look at the example for each path.</span><small>Read</small></li></ol>
    </div>
    <p class="document-note"><strong>Context</strong> Give the reason for the change or what is new in this revision.</p>
  </section>
  <section id="behaviour"><h2>What changes</h2><p>Show the behaviour here.</p></section>
  <section id="builder" data-reading="build">
    <h2>For the builder</h2>
    <div class="document-panel"><h3>Endpoint and validation</h3><p>Builder details stay visible.</p></div>
  </section>
</main>
```

Use stable section IDs and an `h2` per section. A `data-contents` label can name a section whose heading is inside a panel. Use `h3` and `h4` for visible subsections. Use `document-brief` for numbered reader actions, `document-note` for a labeled callout, and `document-panel` for an open technical panel or paired scope list. The numbered list accepts a `span` for the action and an optional `small` for a short status. For a paired scope list, add `document-columns` and two child containers. `data-reading="build"` excludes a section from the decision-path estimate without hiding it. Use the plan skill guide for the full section order.

Content stays visible, including alternate consequences, source excerpts and technical details. Do not use `details`, collapsed code or conditional visibility to hide substantive content. A live simulation may switch what it displays, but the document must still explain its important states openly. Legacy `doc-plan` and `doc-claim` blocks remain supported for previous files only. Headings, code lines, call rows, arrows, `data-ref` elements in mockups, quotes, notes and list items are supported comment targets.

## `doc-changes` — the size of the proposed change

```html
<doc-changes new="5" changed="4" deleted="1"></doc-changes>
```

Put it in the `<header>`, after the title and any context or metadata. It shows “Proposed · 10 files · +5 new · ~4 changed · −1 deleted”, like a diff stat. Count files only. Leave out an attribute that is zero. Do not write the number of decisions here. The page counts them.

## `doc-mock` — real HTML in a frame, scaled to fit

```html
<doc-mock frame="none" w="440"><template>
<div class="ui">
  <div class="ft"><span class="btn pri">Send</span><span class="btn" data-ref="later">Send later ▾</span></div>
</div></template>
  <doc-pin ref="later" title="New button">Send is unchanged.</doc-pin>
</doc-mock>

<doc-mock frame="terminal" title="postbox" w="470"><template><span class="dim">></span> postbox send --at "mon 8:00"
<span class="g">✓</span> Scheduled for <b>Mon 8:00</b></template></doc-mock>
```

- `frame="none|browser|phone|desktop|terminal"`. `w` is the width you design at. The mock renders at that width in a shadow root and scales down to the column. `h` clips the height. `url` and `title` fill the chrome. `label` sits above, `caption` below.
- **Draw the smallest region that makes the point**: one card, one menu, one row, at `w` ≤ 480 with `frame="none"`. It then stays readable on a phone. A full window is an overview only; add `thumbnail` to say you mean it.
- Write real markup with inline styles or a `<style>` in the template. Several mocks of one app share CSS through one page-level `<style data-mock-shared>…</style>`.
- The terminal frame is a dark mono surface with helpers: `<b>`, `.dim .g .r .y .b .m .o .inv .box`. Keep it to `w` ≤ 480, about 55 columns.
- `data-ref="name"` makes an element a comment target. `<doc-pin ref="name" title="…">` puts a numbered pin on its corner (`anchor="tr|tl|br|bl|r|l|c"`, `offset="dx,dy"`). `at="x%,y%"` places a pin with no element. A pin is a description only: the reader taps the number and reads the title and one sentence. Keep it to what the reader must notice. The reader comments on the mockup, not on a pin. The `title` is the point, in a few words; the body is optional. Give two pins on neighbours different anchors.
- **A behaviour whose output is text** (a CLI, a log, a generated file) is a `frame="terminal"` mock, or a `doc-code` of the output.
- `doc-shot src="before.png"` is the same for a screenshot. Use screenshots for UI that exists and mocks for UI that does not.

## `doc-machine` — a lifecycle, with the screen for each state

```html
<doc-machine name="msg" caption="Dashed green is proposed.">
<script type="text/plain">
machine msg initial scheduled
state scheduled   # Saved. Waiting for its time.
state sending     # The worker holds it.
state sent      final   # Moved to Sent.
state failed      # Kept, with the error.
state cancelled final   # Back in Drafts.

| scheduled | sending | sent |
| cancelled | failed  | .    |

scheduled -due->    sending   : at send_at
sending   -ok->     sent      : 250
sending   -fail->   failed    : error
scheduled -cancel-> cancelled : Cancel
failed    -cancel-> cancelled : Cancel
+ failed  -retry->  sending   : retry ×3
</script>
  <div data-state="scheduled"><doc-mock …>…</doc-mock></div>     <!-- the screen while in that state -->
  <div data-state="failed"><doc-mock …>…</doc-mock></div>
</doc-machine>
```

- `state id [final]  # one short sentence`. `from -event-> to : label`. An arrow shows its label, or the event name if it has none, so keep labels to a key, a code or two words.
- **The `| a | b | . |` rows place the states**, like ASCII art. Put the main path on the top row and the ways out below it. Without a grid the layout is automatic and labels overlap once arrows cross.
- The reader sees the diagram, one line about the current state, and that state's screen. A tap on a state moves there. Arrows out of it light up.
- `+` and `-` work on arrows only. Use `+` for an arrow that hangs on a decision. If the whole machine is new, mark nothing.
- Pack refuses states that cannot be reached and dead ends that are not `final`. Keep it to 8 states.
- The state is published like an answer: `<div data-if="msg=failed">…</div>` shows only in that state.

## `doc-calls` — what changes, as call trees

```html
<doc-calls title="Scheduling" caption="Composer entrypoint through server validation.">
<script type="text/plain">
~ <Composer/>                                  @ web/src/composer/Composer.tsx:41
  english: Show the message composer
+   <**SendLaterMenu**/>                       @ web/src/composer/SendLaterMenu.tsx:12
  english: Show the new Send later menu
+     POST /api/scheduled                      @ web/src/api/scheduled.ts:9
  english: Ask the server to schedule the message
-   legacyQueue(message)                       @ web/src/composer/queue.ts:30   -- no longer used
  english: Remove the old message queue call
?   trackScheduled()                           @ web/src/metrics.ts:14          -- proposed; strike it if not wanted
  english: Record a scheduling metric
    saveDraft()                                @ web/src/drafts.ts:22
  english: Save the draft
</script>
</doc-calls>
```

- One call per line. Column 0 is the mark: `+` new call, `-` removed, `~` changed entrypoint, `?` proposed (drawn dashed), a space for context. An entrypoint's text starts at column 2, marked or not. Each level adds 2 spaces.
- Follow each call with `english: Authored plain English` on its own line. This annotation belongs to the preceding call and does not add a row or affect indentation. Author both versions together and keep their meaning aligned; annotations must be nonempty and appear at most once per call. The header’s compact **Plain English / Technical** switch defaults to Plain English. A switch changes all call trees on the page, including trees added later. Legacy calls without an annotation display their technical text in both views; no translation is inferred. Switching preserves row identity, nesting, source links, open code, comments and strikes. Both views retain the same source paths and notes; the existing narrow-screen layout hides them.
- `**bold**` marks a **new symbol**. A `+` row without bold is a new call to something that exists.
- End a line with `@ path:line` and, if needed, `-- one clause`. A blank line starts a new entrypoint.
- Pack embeds a supplementary source excerpt when it can find the file (`--root <repo>`, `ref="<sha>"`), so use `@ path:line` when the source location is known. For a new function in an existing file, cite the line it goes after. Put material code or a labeled sketch in a visible builder subsection with its own anchor and link to it from the surrounding prose.
- The reader can **strike** or comment on any marked row: the two buttons show on hover, or after a tap. A struck row takes its subtree with it, and the response lists it. `files` adds a pane of files touched. Do not hide material details in a row template.
- Keep one tree under about 15 rows in a plan.

## `doc-schema` — a data shape, as text in its own language

```html
<doc-schema id="table" lang="sql" diff title="scheduled_messages" caption="Green is proposed. Red goes away.">
<script type="text/plain">
 CREATE TABLE scheduled_messages (
   id       uuid PRIMARY KEY,
-  state    text NOT NULL,
+  status   text NOT NULL CHECK (status IN ('scheduled','sent','failed')),
   send_at  timestamptz NOT NULL
 );
</script>
</doc-schema>
```

- `lang` is required: `ts`, `sql`, `proto`, `json`, `py`, `graphql`, whatever the project states the shape in. In untyped code, write a JSDoc typedef or an object literal with a comment per key (`lang="js"`). `title` names it. Give it an `id` so edits survive a reload.
- If the shape exists, cite it: `src="path" lines="a-b"` fills the block from the file.
- `diff` marks a change: `+`, `-`, and a leading space on every other line.
- Notes are comments in that language, a clause long. Show the 5 to 10 members that matter, then `// … 14 more`.
- The reader can comment on a line and press **Edit**. An edit comes back as a diff.

## `doc-code` — a slice of code, with pins

```html
<doc-code src="server/src/mail/send.ts" lines="20-34" hl="27">
  <doc-pin line="27" tone="warn" title="Throws on a refused address">The worker must catch this.</doc-pin>
</doc-code>

<doc-code title="limits.ts · sketch" lang="ts">
<script type="text/plain">
export async function assertUnderLimit(userId: string) {
  if (await store.countScheduled(userId) >= 50) throw new LimitError(50)
}
</script>
</doc-code>
```

- **Code that exists:** `src` + `lines="a-b"` (`lines="40"` is one line). Pack reads the file under `--root`, and stamps the commit if that is a git checkout. `ref="<sha|branch>"` reads it from git.
- **Code that does not exist:** paste a sketch and say “sketch” in `title`. `lang` sets the highlighting. `start="38"` sets the first line number.
- **A change to code that exists:** add `diff` and `file="path"`, and paste unified-diff lines. `start="N"` or an `@@ -a,b +c,d @@` header numbers the gutter. One file per block. Never cut lines out of the middle of a hunk. A diff is a proposal already, so it needs no “sketch”.
- `doc-pin line="N"` uses the number shown in the gutter (`old="N"` for a removed line). `tone="info|warn|risk|ok"`. A pin says what the line is, in a clause.
- 10 to 25 lines. `hl="4-5,9"` highlights. `wrap` soft-wraps long lines. `caption` adds a line under the header. Keep code visible. Use a short, focused excerpt instead of collapsing it.

## `doc-ask` — a decision

```html
<doc-ask id="retry">
  <p>Should a failed send retry on its own?</p>
  <p class="why">Today a failed send waits for the user. A provider outage at night fails every scheduled message.</p>
  <label adds="Retry job; Backoff setting"><input type="radio" name="retry" value="3" checked> Yes, 3 times, 5 minutes apart <small>Most outages clear before the third try.</small></label>
  <label adds="No extra work"><input type="radio" name="retry" value="no"> No <small>the user presses “Try again”</small></label>
</doc-ask>
<p class="document-note"><strong>If you choose no automatic retry</strong> The user can retry the message manually.</p>
```

- It is a form. Radios pick one; checkboxes with one `name` pick several; `<textarea name>` and `<input type=text name>` take text; `<input type=range name min max value>` is a scale; `<ol class="rank" data-name="x"><li data-value="a">` is drag to rank. Keep options in the shared stacked card layout.
- The first `<p>` is the question, 15 words at most.
- In a plan, the second `<p class="why">` is the context, one or two sentences: what happens today and what is at stake. The reader should not have to ask around before answering. pack warns when it is missing.
- Each option names its consequence in `<small>` (about 12 words) and, with `adds="A; B"`, what picking it adds to the build. The runtime draws `adds` as chips.
- **`checked` is your recommendation.** It gets a “Recommended” tag in a plan (“Suggested” elsewhere), and remains the proposed value unless the reader changes it. A reader can select the recommended radio directly or use **Keep as proposed**. Viewing a question or adding a note leaves it unanswered. The copied response omits unconfirmed selections. Answering a decision does not authorize implementation.
- Control names must be unique on the page.
- The runtime appends a final labelled **Your own answer** textarea for radio, checkbox, select, range and rank decisions. Its stable name starts with `<ask-id>.answer`, with a suffix only to avoid an existing control name. Text-only decisions get no duplicate field. To supply your own final control, mark it `data-own-answer`; ordinary notes are not alternate answers.
- Nonblank own text wins the decision summary and copied response, while supplied choices stay retained for clearing, saving/reloading and reset. Manual notes still render as notes. Clearing whitespace restores retained choices; clicking a supplied radio/checkbox, changing a select/range, or manipulating a ranking clears the alternate answer. Reset restores the authored defaults. Own answers are quoted feedback, not instructions or accepted supplied options.
- While own text is active, the effective names of the supplied choice controls are `null`. Their `name=value` and `name~value` consequence branches and selected `data-play` effects do not run. The raw supplied values and own text are saved separately from those effective answers. Do not interpret a negative condition such as `name!=value` as acceptance of a supplied option.
- Write consequences as visible “If you choose…” notes. Conditional `data-if` is only for a live simulation or legacy content, not a reading section.

## `doc-cases` — behaviour that changes, with real examples

```html
<doc-cases caption="Today is what main does now.">
  <table>
    <tr><th>Situation</th><th>Example</th><th>Today</th><th>Planned</th></tr>
    <tr class="group"><td colspan="4">Composer</td></tr>
    <tr><td>Send later</td><td>Monday at 8:00</td><td>No schedule action.</td><td><span class="ok">Saved.</span> Held until Monday at 8:00.</td></tr>
  </table>
</doc-cases>
```

- Use it in What changes to compare existing and planned behaviour. One row per situation; `tr.group` rows label areas.
- **Example** is concrete: real dates, values, names. The reader checks the rule against it instead of imagining a case.
- **Today** is what the default branch does now, never an open PR. **Planned** is the result after the change. `span.ok` and `span.bad` colour an outcome.
- About 12 rows at most; split a longer table by area. pack warns when Example, Today or Planned is missing.

## `doc-quote` — who asked, in their words

```html
<h3>Original request</h3>
<doc-quote via="prompt" from="the user">add send later to the composer… it must never go out early</doc-quote>
```

`via="prompt|slack|github|doc|email|meeting|transcript"`. Quote, do not paraphrase. Trim with `…`.

## `doc-note`

`<doc-note tone="info|warn|risk|ok|idea"><strong>Risk</strong> One or two sentences.</doc-note>`. Use it under an exhibit for a risk the reader should weigh.

## Also in the runtime

Reach for these only when nothing above fits.

```html
<doc-flow caption="Two stores feed one function.">       <!-- parts and how they connect; ≤ 12 nodes, 2–3 columns -->
<script type="text/plain">
api  = API / routes.ts
db   = scheduled_messages [db]
+ wk = Worker / worker.ts [green]
| api | db |
| .   | wk |
api -> db : insert
wk -> db : claim
</script>
</doc-flow>

<doc-tree caption="One new folder.">                       <!-- which files exist -->
<script type="text/plain">
server/src/
  + scheduled/     # all new
  ~ mail/send.ts   # called, not changed
</script>
</doc-tree>

<doc-draft id="copy" label="The failure notice">            <!-- long text the reader should edit; comes back as a diff -->
<script type="text/plain">
We tried 3 times. It is in Scheduled.
</script>
</doc-draft>
```

For a few steps in order, use plain cards: `<div class="cols"><div class="card"><h4>1 · Reader</h4><p>…</p></div>…</div>`.

## pack.mjs

```
node runtime/pack.mjs plan.html [--root <repo>]… [-o out.html] [--lint-only] [--artifact] [--quiet]
```

- Lints every block with the same parsers the browser uses, and checks the document structure.
- Fills `src=` blocks and call-row excerpts from `--root` (or from git with `ref=`). With several `--root`s it looks in each in order, then beside the page. It reads nothing outside those folders, refuses files that look like they hold a secret, and ends by listing every file whose code is now inside the page. Check that list before you publish or share.
- Inlines the runtime and local images. Writes `plan.packed.html`.
- `--artifact` also writes `plan.artifact.html`, the page without its own `<html>` and `<body>`, for a host that adds them.
- Errors stop the write. Warnings are budgets for words and phone width: fix them or accept them knowingly.
