# Working defaults

Per-project preferences for how far work goes and what may be written outside the repository. They live in a `## Working defaults` section of the project's governing rules: the project conventions skill (`<project>-conventions`) when one exists, otherwise `AGENTS.md` or `CLAUDE.md`.

```markdown
## Working defaults

- endpoint: pr-opened
- commit-push: ask
- external-writes: draft-first
- runtime: docker-only
```

## Keys

All keys are optional. Unknown keys are ignored.

| Key | Values | Absent means |
|---|---|---|
| `endpoint` | `merge-current` · `pr-review` · `pr-squash-current` · `verified-locally` · `pr-opened` · `pr-ready` | the selected public entry point’s contract; standalone bug fixes, optimization and parity repairs use `verified-locally` (uncommitted), other callers retain their own default |
| `commit-push` | `ask` · `allowed` | current behavior |
| `external-writes` | `draft-first` · `allowed` | `draft-first` for issue trackers and chat (for example Jira, Linear, Slack); existing behavior for PR delivery |
| `runtime` | `docker-only` · `local-ok` | follow the project's existing run docs |

## Precedence

1. An explicit instruction in the current conversation.
2. Working defaults.
3. Skill defaults.

Named shipping entry points explicitly select their contract: `fudge:ship` uses `merge-current`, `fudge:ship-pr` uses `pr-review`, and `fudge:ship-auto` uses `pr-squash-current`. An endpoint default applies only to callers without an explicit contract; it must not turn local shipping into a PR or PR review into automatic merging. Selecting an automatic endpoint explicitly authorizes its scoped merge, subject to repository/host safeguards. Legacy `pr-squash-main` is an alias for `pr-squash-current`; its old name must not select `main`. Other legacy endpoint values remain supported for callers that use them.

A conversation instruction overrides a default for that work only; it does not rewrite the recorded defaults. An explicit request to create or post specified content to a specified destination authorizes that write; an explicit request to post without a draft overrides `draft-first` for that work. A generic request to draft, review or investigate does not authorize posting. Preserve an earlier approval of the exact content and destination rather than asking again. `external-writes: allowed` removes the draft gate; it does not authorize unrelated messages or destinations.

## Draft-first

Before posting to an external system (ticket text, tracker comment, chat message, review comments), show the exact content and its destination, then wait. A later "go ahead" authorizes that shown content only; changed or additional content needs its own approval. Drafting, reading, and local files are never blocked.

## Project instructions

Within the requested scope, maintain ordinary design documentation alongside the UI. Editing governing instructions (including pointers in `AGENTS.md`, `CLAUDE.md` or equivalent project rules) requires authorization covering the concrete change. Reuse prior grants. If missing, show the proposed change and destination and leave those files untouched while completing independent work.

## Who reads and writes

- `fudge:setup-project` records and amends the section with the user's approval.
- `fudge:ship`, `fudge:ticket`, `fudge:review`, `fudge:bug-fix`, `fudge:optimise-performance` and `fudge:visual-parity` read it before choosing an endpoint, committing or pushing, starting services, or posting externally.
