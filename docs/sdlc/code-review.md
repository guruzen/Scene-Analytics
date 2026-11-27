<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Code Review

Every change merged to a protected branch is reviewed by at least one human
other than its author. Reviewers are drawn from
[`CODEOWNERS`](../../.github/CODEOWNERS).

## Approvals required

| Class | Approvals                                 |
| ----- | ----------------------------------------- |
| C0    | 1                                         |
| C1    | 1                                         |
| C2    | 1, from a code owner of the affected area |
| C3    | 2, at least 1 from a code owner           |

The person who directed an AI agent to produce a change is its author for
review purposes and cannot be its only approver.

## Before requesting review

The author confirms:

- CI is green, or each failure is explained in the pull request;
- the pull request template is complete, including the change class;
- the spec, plan, ADR and evidence record are linked where required;
- the diff contains only what the plan describes.

## Reviewer checklist

- **Correctness:** the change meets each acceptance criterion; edge cases and
  failure paths are handled.
- **Scope:** nothing unrelated is changed; no drive-by refactors.
- **Contracts:** API, schema and configuration changes are backward
  compatible or deliberately versioned, and documented.
- **Tests:** new behavior is tested; tests would fail without the change; no
  assertions were weakened.
- **Security:** inputs validated at trust boundaries, authorization enforced
  server-side, no secrets, nothing sensitive logged; the
  [`security`](../../.github/skills/security/SKILL.md) skill's triggers were
  honored.
- **Operability:** errors are visible; metrics and logs exist for new paths;
  rollback is possible.
- **Maintainability:** follows the language skill and local conventions;
  shared logic lives in `scene_common`.
- **Documentation:** user-facing docs updated where behavior changed.

## Reviewing AI-generated changes

Treat AI-generated code as untrusted draft code (see the AI Output Trust Model
in `.github/copilot-instructions.md`). In addition to the checklist:

- confirm every package, API, image and command it references exists;
- read the tests as carefully as the code: check they assert real behavior and
  were actually run (the agent's report lists the exact commands);
- look for confident-sounding comments that do not match the code;
- check that the change did not quietly widen scope, permissions or defaults.

## Review etiquette

- Mark comments as **blocking** or **non-blocking** (prefix `nit:` for the
  latter).
- The author resolves a thread by fixing it or explaining why not; the
  reviewer closes it.
- Aim to give a first review within two working days.
