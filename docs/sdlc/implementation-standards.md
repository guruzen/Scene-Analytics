<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Implementation Standards

## Coding standards

Coding standards live in skills, one per language. Read the skill for each
file type before editing it:

| Files                    | Skill                                                                              |
| ------------------------ | ---------------------------------------------------------------------------------- |
| Python                   | [`python`](../../.github/skills/python/SKILL.md) (2-space indentation)             |
| JavaScript / TypeScript  | [`javascript`](../../.github/skills/javascript/SKILL.md)                           |
| Shell                    | [`shell`](../../.github/skills/shell/SKILL.md)                                     |
| Makefiles                | [`makefile`](../../.github/skills/makefile/SKILL.md)                               |
| Tests                    | [`testing`](../../.github/skills/testing/SKILL.md)                                 |
| Documentation            | [`documentation-how`](../../.github/skills/documentation-how/SKILL.md)             |
| External-source adapters | [`external-source-adapter`](../../.github/skills/external-source-adapter/SKILL.md) |

Service-specific conventions are in each service's `Agents.md`.

## Branches

- Branch from the default branch (or the release branch for a hotfix).
- Name branches `<type>/<ticket-or-slug>`, where `<type>` is one of `feature`,
  `fix`, `refactor`, `docs`, `test`, `ci`, `security`, `hotfix`.
  Example: `fix/ITEP-12345-tracker-timeout`.
- Keep branches short-lived; rebase or merge from the default branch rather
  than letting them drift.

## Commits

- Subject line: imperative mood, at most 72 characters, prefixed with the
  ticket or iteration identifier when one exists. Example:
  `BT-10: normalize Battery Service level`.
- Body: what changed and why, wrapped at 72 characters. Reference requirement
  or acceptance-criterion identifiers that the commit implements.
- One logical change per commit; each commit leaves the tree buildable.
- Human authors add `Signed-off-by:` (`git commit -s`) as required by
  [`CONTRIBUTING.md`](../../CONTRIBUTING.md). Agents never add it for them.
- AI-assisted commits carry a `Co-Authored-By:` trailer naming the agent.

## Pull requests

- Use [the pull request template](../../.github/pull_request_template.md) and
  fill in every section, including the change class.
- Keep pull requests reviewable: as a guide, under 400 changed lines of
  non-generated code. Split larger work into stacked pull requests along the
  plan's steps.
- Put the ticket key in the title for internal work (for example
  `ITEP-12345`), without URLs.
- Link the spec, ADR, plan and evidence record when they exist.

## Licensing

Every new file carries the SPDX header described in
`.github/copilot-instructions.md`. Use `make add-licensing FILE=<file>`, and
run `reuse lint` before opening the pull request.

## Configuration and feature flags

- New behavior that is risky to enable everywhere ships behind a configuration
  flag with a safe default (usually off), documented with the other options of
  that service.
- Every flag has an owner and a removal condition recorded in the plan.
- Environment variables and Helm values follow the existing naming of the
  service they belong to.

## Dependencies

Adding or upgrading a dependency is at least C2. See
[Security and supply chain](security-and-supply-chain.md).
