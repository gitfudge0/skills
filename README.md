# Fudge skills

Fourteen public skills cover setup, shipping, design, review, planning, issue tracking and focused specialist workflows. Each installed root bundles its dependency closure and works independently; bundled guidance is loaded only when needed.

| Public skill | Purpose | Internal capabilities |
|---|---|---|
| `fudge:ship` | Implement, verify, and integrate into the current branch locally | Engineering, verification, PR delivery and review learning, gap analysis, system decomposition, interactive HTML planning, test planning, decision pressure-testing; routes to design, review, setup, ticket |
| `fudge:ship-pr` | Ship on a fresh branch and raise a PR for human review | Shared shipping workflow; base freshness gate; merge-risk output in PR description |
| `fudge:ship-auto` | Ship on a fresh branch, raise PR, automatically squash merge into the captured original branch | Shared shipping workflow; required checks and approvals; confirmed merge |
| `/merge-risk` | Assess integration risk read-only | Evidence gaps, blast radius, rollback and production detection |
| `fudge:review` | Review a PR or local diff | Findings, re-review, conventions checks |
| `fudge:design` | Decide how something should work, give it form, and test it | User research, copy, navigation, interaction behavior, accessibility, measurement, visual design, automatic and requested UI polish, design systems, mockups, component builds, design QA, and runnable UI, API, algorithm, or performance experiments |
| `fudge:setup-project` | Establish project rules and make a project runnable | Conventions setup, audit, amendment, startup readiness, project verification recipes, guidance diagnosis |
| `fudge:plan` | Create interactive HTML implementation plans | Runtime, block references, and examples; also bundled into ship |
| `fudge:investigate` | Explain behavior, cause or rationale read-only | Source, history and conditional trace forensics |
| `fudge:bug-fix` | Reproduce, diagnose and fix a bounded defect | Shared engineering, regression verification and selected delivery |
| `fudge:optimise-performance` | Improve a measured metric within a budget | Authoritative performance loop and correctness evidence |
| `fudge:visual-parity` | Preserve appearance or verify matched renderings | Controlled before/after captures, design QA and scoped verification |
| `fudge:ticket` | Draft, reconcile and update issue-tracker tickets, drafts first | User-facing story splits with platform subtasks, ticket-vs-implementation reconciliation, post-merge comments and transitions; also routed from ship |
| `fudge:retro` | Learn from a coding session and propose durable improvements | Bounded evidence, cause tracing, ranked proposals; routes application to existing owners |

Invoke `fudge:retro` explicitly to review a current or specified session. It ranks evidence-backed improvements and stops at proposals unless application is requested. Codex invocation metadata disables implicit selection; the same explicit-only rule is stated in the skill for other hosts. Inspired by [Matt Pocock's retro skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md).

Three thin shipping entry points select explicit delivery contracts and load `modules/shipping/guide.md`. The common module is a router with a task-to-guide map: focused engineering and verification modules, native PR delivery guidance, and conditional comprehensive/recovery references. Shared execution remains the single delegation and integration policy. Local shipping captures and integrates into the original branch without pushing. Both PR flows create fresh task branches using repository branch and commit conventions, fetch and integrate base changes immediately before PR creation, and include the `/merge-risk` assessment in the PR description. Both PR flows target the branch checked out at task start. Automatic delivery keeps that captured base, rechecks freshness before squash merging, and respects required approvals and branch protections; queued auto-merge remains pending. Explicit narrower and analysis endpoints remain available. Ship routes focused requests directly to their specialist without asking users to choose. Features and refactoring remain in ship. Specialists retain their analysis, artifact or selected production endpoint and never re-enter the ship router. A narrow request loads only its selected guidance. Asking for button labels does not start a mock workflow; asking what's missing before building can stop at requirements analysis. Rendering a report deck is optional. Mindmap has been removed.

## Artifact design

All fourteen skills follow the same [artifact design policy](shared/artifact-design.md) for HTML output. Plans, reviews, test matrices and results, gap analyses, decision briefs, and general reports use the open section layout, with evidence and any builder detail visible in the document. Each workflow keeps its own content and output defaults. Static mocks, runnable prototypes, and design-system specimens retain the product's visual design and scale.

The shared runtime is included in every package. Regenerate an older exported HTML document from its source to pick up the approved design. Existing exports are not rewritten.

## Install

Requires Python 3.9+ and Bash. Clone this repository, then run:

```sh
./install.sh
./install.sh -a codex -y
./install.sh -a claude -a codex --all -y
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

Supported terminals use a four-step keyboard installer: agents → roots → method → review. Use arrows to move, Space to select, Enter to continue, Esc to go back, and q to cancel. Back preserves selections. Narrow or unsupported terminals use numbered choices. Conflicts appear before applying changes. Defaults select all fourteen roots. Supported targets: Claude, Codex, Cursor, OpenCode. Non-interactive installation requires an explicit target (`-a`); it applies without a prompt. `-y` bypasses interactive confirmation. Non-interactive removal requires `-y`.

Each package includes its dependency closure, internal guides, and shared policies. Symlinks point to generated `.fudge-build` packages; copies include an installer ownership marker and can be updated by rerunning the installer.

### Extract a visual style

Ask `fudge:design` to “extract the taste of this screenshot and show it on a new settings card.” The [style study](modules/design-system/references/extract-taste.md) pairs palette and type samples with a distinctive detail and an original example. Estimates are labeled. To reuse a study, point a design request at its HTML file.

### Migration

Ask `fudge:design` to “polish this dashboard” for focused refinement. Finished visual work also gets a polish pass automatically. Applied edits reuse the project's design system or establish the missing rules, connect components to them, and leave guidance for future agents. Critiques and mock-only requests leave the project untouched.

`fudge:design` includes the former `fudge:ux` and `fudge:prototype` workflows. Install `--root design` for each target that used either skill. The installer replaces this checkout’s owned UX and Prototype entries for the selected targets. `--root ux`, `--root prototype`, and their `fudge-` and `--skill` forms select Design.

`--root hillclimb`, `--root setup`, and `--root investigation` select `optimise-performance`, `setup-project`, and `investigate` respectively. These also work with `--skill` and the `fudge-` prefix. Rerun the installer for each target to replace its installer-owned entries with the new invocation names.

`--root conventions` selects `setup-project`. Legacy `--skill` names select their owning root: for example, `--skill ui-mock` selects `design`, and `--skill gap-analysis` and `--skill system-decomposition` select `ship`. `--no-roots --skill NAME` remains a migration form. `--skill plan` selects the standalone public skill. Legacy `html-plan` and `fudge-html-plan` selections remain migration aliases for `plan`. `--skill mindmap` and explicit `write` selections report their removal.

Installation removes retired entries only when they are owned by this checkout's installer and their owning root was selected. Explicitly removed mindmap entries are also cleaned up; removed Write entries are cleaned up on default/all installations. Selecting standalone `plan` migrates owned legacy `html-plan` and `fudge-html-plan` entries to `fudge-plan`; selecting `ship` preserves them. Review lists planned cleanup before confirmation. Recognized ownership is an exact installer link target (including old dangling links), or a copy marker containing this checkout's path. Foreign directories, manual copies, and unrelated dangling links are preserved. A foreign entry at a selected public destination blocks installation without overwriting it.

## Source and package layout

```text
fudge-{ship,review,design,setup-project}/SKILL.md
fudge-{investigate,bug-fix,optimise-performance,visual-parity,ticket,retro}/SKILL.md
merge-risk/SKILL.md            # standalone /merge-risk assessment
modules/<capability>/guide.md
plan/SKILL.md                  # standalone public skill, also bundled into ship
shared/{execution.md,writing.md,artifacts.md,locate.md,working-defaults.md,artifact_path.py}
shared/report-deck/
scripts/skill-manifest.json
```

`merge-risk` installs under its own name and is invoked with `/merge-risk`. It assesses risk without running tests or changing the PR; it reports missing evidence and does not grant merge approval. Inspired by [Warp’s merge-risk skill](https://github.com/warpdotdev/common-skills/blob/main/.agents/skills/merge-risk/SKILL.md).

The manifest declares module ownership, optional source entry filenames, root dependencies, and optional package names. Existing Fudge roots keep their `fudge-` package names; standalone HTML planning installs to `fudge-plan` and is invoked with `/fudge:plan`. HTML planning reuses the standalone `plan/` source as a ship module, including its runtime, block reference, and examples; it is also available as the standalone `fudge-plan` package through `--root plan` or `--skill plan`. Node.js is required to pack HTML plans and reports. Every built root includes byte-identical canonical plan runtime assets in `shared/report-deck/runtime/`, so optional HTML reports work without a plan workflow dependency. `shared/report-deck/guide.md` routes report composition to that UI; the former independent slide styles and runtime are retired. The builder computes a closure with no recursive root copies. An installed package contains:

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
bash scripts/run-evals.sh --root design --case 'design-polish-*' --runs 1 -- --scaffold --ablation none --allow-tools Bash Edit Write
bash scripts/run-evals.sh --root ship --case 'correction-*' -- --allow-tools Bash Edit Write --max-cost-usd 5
```

`scripts/run-evals.sh` converts `tests/evals/scenarios.json` into one plugin wrapper per selected root under the gitignored `.fudge-evals/<package>/`: a copy of `.fudge-build/<package>` as the plugin's only skill plus `evals/<case>/case.yaml`. The scenario `id` (or `<root>-<index>-<prompt slug>`) is the case name for `--case`; `--root` repeats. Each invariant becomes one LLM grader over the run trace, the fixture description is appended to the agent's system prompt, and cases with a `fixture_id` get a scaffold that prepares the isolated ship or design fixture (it runs only with `--scaffold`). Arguments after `--` go to `claude plugin eval`. Running cases spends model credit (default three runs per case plus a no-plugin baseline arm); `--validate` and `--generate-only` never start an agent. Cases tagged `user-correction` encode lessons from real user corrections, anonymized.
