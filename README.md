# Fudge skills

Fourteen public skills cover setup, shipping, design, review, planning, issue tracking and focused specialist workflows. Each installed root bundles its dependency closure and works independently; bundled guidance is loaded only when needed.

## Invoke a skill

Ask for the outcome in plain language or name the public skill explicitly. For example, use `$fudge:design Polish the billing screen` in Codex where available, or `/fudge:design Polish the billing screen` on hosts that expose slash commands with these names. For the standalone risk assessment use `$merge-risk` or `/merge-risk`. Use your host's skill picker if the command spelling differs.

| Public skill | Example request | Scope |
|---|---|---|
| `fudge:ship` | Implement dark mode and commit it locally. | Local feature work and refactoring, gap analysis, technical decisions, test planning, verification and review |
| `fudge:ship-pr` | Prepare these changes and open a PR for human review. | Base freshness, CI, merge risk and review without merging |
| `fudge:ship-auto` | Implement this and automatically squash merge the PR when eligible. | Required checks, approvals and confirmed merge into the original branch |
| `merge-risk` | How risky is it to merge PR 42? | Evidence gaps, blast radius, rollback and production detection |
| `fudge:review` | Review PR 42 for bugs and missing regression coverage. | Findings, re-review, conventions checks |
| `fudge:design` | Make a clickable prototype of this checkout flow. | User research, copy, navigation, interaction behavior, accessibility, measurement, visual design, automatic and requested UI polish, design systems, mockups, component builds, design QA, and runnable UI, API, algorithm, or performance experiments |
| `fudge:setup-project` | Run this repo locally and check readiness. | Conventions setup, audit, amendment, startup readiness, project verification recipes, guidance diagnosis |
| `fudge:plan` | Plan an authentication migration without changing the code. | Implementation plans, alternatives, open decisions and verification |
| `fudge:investigate` | Explain why search got slower. | Source, history and conditional trace forensics |
| `fudge:bug-fix` | Fix the login crash and verify the regression. | Shared engineering, regression verification and selected delivery |
| `fudge:optimise-performance` | Reduce search latency against this benchmark. | Measured optimization and correctness checks |
| `fudge:visual-parity` | Compare the old and new checkout screens without editing them. | Controlled before/after captures, design QA and scoped verification |
| `fudge:ticket` | Draft Jira stories for this feature. | Drafts, subtasks, reconciliation, post-merge comments and transitions |
| `fudge:retro` | Run a retrospective on this session and propose improvements. | Session evidence, cause tracing and ranked proposals by default |

Invoke `fudge:retro` explicitly to review a current or specified session. It ranks evidence-backed improvements and stops at proposals unless application is requested. Codex invocation metadata disables implicit selection; the same explicit-only rule is stated in the skill for other hosts. Inspired by [Matt Pocock's retro skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md).

For bug fixes, performance improvements and visual parity repairs, the standalone fallback is local verification without a commit or push. Explicit instructions, a caller’s delivery contract and applicable project defaults take precedence. For example, “fix the login crash and open a PR” uses the bug-fix workflow under `fudge:ship-pr`. A comparison alone leaves code unchanged.

### Choose a delivery endpoint

The three shipping skills share [one workflow](modules/shipping/guide.md) and [one delegation policy](shared/execution.md).

- `fudge:ship` commits to the current branch and only pushes when requested.
- `fudge:ship-pr` opens a PR and stops when it is ready for human review.
- `fudge:ship-auto` squash merges after required checks and approvals. Automatic merging requires an explicit invocation or request. Codex disables implicit selection for this skill, so name it explicitly there. A queued merge is pending until the forge confirms it.

Both PR workflows create a fresh task branch using project conventions, target the branch checked out at task start, integrate base changes before opening the PR and include the `merge-risk` assessment in the description. Automatic delivery also rechecks base freshness before merging.

Ship keeps feature work and refactoring, and routes focused requests to the relevant specialist. A specialist preserves the requested scope and delivery endpoint. Asking for button labels ends with copy. Asking what's missing before building can end with requirements analysis.

## Artifact design

All fourteen skills follow the same [artifact design policy](shared/artifact-design.md) for HTML output. Plans, reviews, test matrices and results, gap analyses, decision briefs, and general reports use the open section layout, with evidence and any builder detail visible in the document. Each workflow keeps its own content and output defaults. Static mocks, runnable prototypes, and design-system specimens retain the product's visual design and scale.

The shared runtime is included in every package. Regenerate an older exported HTML document from its source to pick up the approved design. Existing exports are not rewritten.

## Install

Requires Python 3.9+ and Bash. Clone this repository, then run:

```sh
./install.sh
./install.sh -a codex -y
./install.sh -a claude -a codex --all -y
./install.sh -a codex --skill fudge:design -y
./install.sh -a codex --root ship --copy -y
./install.sh -a codex --root ship-pr -y
./install.sh -a codex --root ship-auto -y
./install.sh -a codex --root plan -y
./install.sh -a codex --root retro -y
./install.sh -a codex --root merge-risk -y
./install.sh -a codex --root bug-fix --copy -y
./install.sh list
./install.sh remove -a codex --all -y
```

Both `--root` and `--skill` accept a public name (`fudge:design`), package name (`fudge-design`) or short name (`design`) for installation and removal. Omit the chat prefix (`$` or `/`). The name `merge-risk` is the same in all three forms. The installer also accepts `optimize-performance` as an alias for `optimise-performance`. Invoke the installed skill as `fudge:optimise-performance`.

Supported terminals use a four-step keyboard installer: agents → roots → method → review. Use arrows to move, Space to select, Enter to continue, Esc to go back, and q to cancel. Back preserves selections. Narrow or unsupported terminals use numbered choices. Conflicts appear before applying changes. Defaults select all fourteen roots. Supported targets: Claude, Codex, Cursor, OpenCode. Non-interactive installation requires an explicit target (`-a`); it applies without a prompt. `-y` bypasses interactive confirmation. Non-interactive removal requires `-y`.

Each package includes its dependency closure, internal guides, and shared policies. Symlinks point to generated `.fudge-build` packages; copies include an installer ownership marker and can be updated by rerunning the installer.

### Extract a visual style

Ask `fudge:design` to “extract the taste of this screenshot and show it on a new settings card.” The [style study](modules/design-system/references/extract-taste.md) pairs palette and type samples with a distinctive detail and an original example. Estimates are labeled. To reuse a study, point a design request at its HTML file.

### Migration

Ask `fudge:design` to “polish this dashboard” for focused refinement. Finished visual work also gets a polish pass automatically. Applied edits reuse the project's design system or establish the missing rules, connect components to them, and leave guidance for future agents within the authorized scope. Changes to project instruction pointers require authorization for the specific edit. Critiques and mock-only requests leave the project untouched.

`fudge:design` includes the former `fudge:ux` and `fudge:prototype` workflows. Install `--root design` for each target that used either skill. The installer replaces this checkout’s owned UX and Prototype entries for the selected targets. `--root ux`, `--root prototype`, and their `fudge-` and `--skill` forms select Design.

`--root hillclimb`, `--root setup`, and `--root investigation` select `optimise-performance`, `setup-project`, and `investigate` respectively. These also work with `--skill` and the `fudge-` prefix. Rerun the installer for each target to replace its installer-owned entries with the new invocation names.

`--root conventions` selects `setup-project`. Legacy `--skill` names select their owning root: for example, `--skill ui-mock` selects `design`, and `--skill gap-analysis` and `--skill system-decomposition` select `ship`. `--no-roots --skill NAME` remains a migration form. `--skill plan` selects the standalone public skill. Legacy `html-plan` and `fudge-html-plan` selections remain migration aliases for `plan`. `--skill mindmap` and explicit `write` selections report their removal.

Installation removes retired entries only when they are owned by this checkout's installer and their owning root was selected. Explicitly removed mindmap entries are also cleaned up; removed Write entries are cleaned up on default/all installations. Selecting standalone `plan` migrates owned legacy `html-plan` and `fudge-html-plan` entries to `fudge-plan`; selecting `ship` preserves them. Review lists planned cleanup before confirmation. Recognized ownership is an exact installer link target (including old dangling links), or a copy marker containing this checkout's path. Foreign directories, manual copies, and unrelated dangling links are preserved. A foreign entry at a selected public destination blocks installation without overwriting it.

## Source and package layout

```text
fudge-{ship,ship-pr,ship-auto,review,design,setup-project}/SKILL.md
fudge-{investigate,bug-fix,optimise-performance,visual-parity,ticket,retro}/SKILL.md
merge-risk/SKILL.md            # standalone merge-risk assessment
modules/<capability>/guide.md
plan/SKILL.md                  # standalone public skill, also bundled into ship
shared/{execution.md,writing.md,artifacts.md,locate.md,working-defaults.md,artifact_path.py}
shared/report-deck/
scripts/skill-manifest.json
```

`merge-risk` installs under its own name. It assesses risk without running tests or changing the PR; it reports missing evidence and does not grant merge approval. Inspired by [Warp’s merge-risk skill](https://github.com/warpdotdev/common-skills/blob/main/.agents/skills/merge-risk/SKILL.md).

The manifest declares module ownership, optional source entry filenames, root dependencies, and optional package names. Existing Fudge roots keep their `fudge-` package names; standalone HTML planning installs to `fudge-plan` and uses the public name `fudge:plan`. HTML planning reuses the standalone `plan/` source as a ship module, including its runtime, block reference, and examples; it is also available as the standalone `fudge-plan` package through `--root plan` or `--skill plan`. Node.js is required to pack HTML plans and reports. Every built root includes byte-identical canonical plan runtime assets in `shared/report-deck/runtime/`, so optional HTML reports work without a plan workflow dependency. `shared/report-deck/guide.md` routes report composition to that UI; the former independent slide styles and runtime are retired. The builder computes a closure with no recursive root copies. An installed package contains:

```text
SKILL.md
references/                         # public root's native resources
references/modules/<name>/guide.md  # internal modules and their resources
references/roots/<name>/guide.md    # routed roots and their native resources
shared/
.fudge-package.json
```

Package addresses resolve from the directory containing `.fudge-package.json`; local guide resources resolve relative to that guide. In a source checkout, the manifest identifies the repository and maps package addresses to source guides. Routes to the primary root become package-root `SKILL.md`; other roots use `references/roots/<name>/guide.md`. Public roots are not copied into their own `references/roots` directory.

## Checks

```sh
bash scripts/build-root-skills.sh .fudge-build
bash tests/install-smoke.sh
```

The builder validates manifest ownership, dependency closure, package addresses, and local Markdown links before replacing generated packages. It refuses to replace unmarked output directories. Installer tests cover defaults, standalone roots, copy updates, migration, foreign-entry protection, and invalid references. Behavioral scenarios in `tests/evals/scenarios.json` define routing, scope, verification, and recovery checks against observable outcomes rather than wording. They are declarative evaluation cases; the build and smoke suite do not execute agent behavior evaluations. Ship uses cause tracing, contract-aware implementation, and risk-based verification; formal reporting and durable recovery are selected independently of engineering risk. It reuses current check and audit evidence and requires observed post-deployment checks for a deploy endpoint.

Shipping behavior fixtures and the independent evaluation protocol are in [tests/evals/ship-behavior.md](tests/evals/ship-behavior.md). Generate a fresh isolated fixture tree and run its external acceptance checks; these checks supplement transcript review and do not establish a speed benchmark.

Write is retired as a public skill. Shared prose guidance remains bundled for every skill. A default/all install removes only this checkout’s installer-owned legacy `fudge-write` entries; manual and foreign entries remain untouched.

Conditional capabilities stay with their owners: Setup Project maintains project verification recipes and diagnoses failed guidance; ship engineering handles behavior-preserving refactors; Optimise Performance reuses the authoritative engineering performance reference; verification and review check test effectiveness; verification exercises relevant retry/restart risks; durable ship runs preserve auditable attempts. These references load only for the applicable work, not for every task. Behavioral scenarios describe expected decisions; they are not executed agent evaluation results.

Standalone specialist behavior cases and their evidence protocol are in [tests/evals/specialist-behavior.md](tests/evals/specialist-behavior.md). Dependency closure may include other public guides for shared references; installation does not imply running those workflows.

### Running scenarios with `claude plugin eval`

```sh
bash scripts/build-root-skills.sh .fudge-build
bash scripts/run-evals.sh --validate                      # generate + schema-check, no agent runs
bash scripts/run-evals.sh --generate-only --root ticket   # write suites only
bash scripts/run-evals.sh --generate-only --case 'routing-*'  # competing skills
bash scripts/run-evals.sh --root design --case 'design-polish-*' --runs 1 -- --scaffold --ablation none --allow-tools Bash Edit Write
bash scripts/run-evals.sh --root ship --case 'correction-*' -- --allow-tools Bash Edit Write --max-cost-usd 5
```

`scripts/run-evals.sh` converts `tests/evals/scenarios.json` into one plugin wrapper per selected root under the gitignored `.fudge-evals/<package>/`: a copy of `.fudge-build/<package>` as the plugin's only skill plus `evals/<case>/case.yaml`. Routing cases use a separate `.fudge-evals/all-skills/` wrapper containing all public skills so they can compete for each request. Default generation includes both kinds of suite. For routing cases, `--root` filters by expected owner while leaving all skills available. The scenario `id` (or `<root>-<index>-<prompt slug>`) is the case name for `--case`; `--root` repeats. Each invariant becomes one LLM grader over the run trace, the fixture description is appended to the agent's system prompt, and cases with a `fixture_id` get a scaffold that prepares the isolated ship or design fixture (it runs only with `--scaffold`). Arguments after `--` go to `claude plugin eval`. Running cases spends model credit (default three runs per case plus a no-plugin baseline arm); `--validate` and `--generate-only` never start an agent. Cases tagged `user-correction` encode lessons from real user corrections, anonymized.
