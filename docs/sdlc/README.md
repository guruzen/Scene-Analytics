<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Scenescape Software Development Lifecycle (SDLC)

This directory is the canonical definition of how changes to Scenescape are
specified, designed, built, verified, reviewed, released and operated. It
applies equally to human contributors and AI coding agents.

It does not replace the existing per-topic sources; it ties them together and
says **which of them a given change needs**. Where a topic already has a
canonical home (coding standards, security review, test verification, ADRs),
these documents point to it instead of restating it.

## Who reads what

| Reader                        | Start with                                                                                        |
| ----------------------------- | ------------------------------------------------------------------------------------------------- |
| AI coding agent (any harness) | [`.github/skills/sdlc/SKILL.md`](../../.github/skills/sdlc/SKILL.md), then the documents it cites |
| New contributor               | [Lifecycle](lifecycle.md), [Change classification](change-classification.md)                      |
| Reviewer / code owner         | [Code review](code-review.md), [Definition of Ready and Done](definition-of-ready-and-done.md)    |
| Release owner                 | [Release and deployment](release-and-deployment.md)                                               |

## Documents

| Document                                                        | Purpose                                                                 |
| --------------------------------------------------------------- | ----------------------------------------------------------------------- |
| [Lifecycle](lifecycle.md)                                       | Phases, entry/exit criteria and the artifact each phase produces        |
| [Change classification](change-classification.md)               | C0–C3 risk classes and the ceremony each class requires                 |
| [Definition of Ready and Done](definition-of-ready-and-done.md) | When work may start, and when it counts as finished                     |
| [Agent guardrails](agent-guardrails.md)                         | Hard limits and stop-and-ask triggers for AI agents                     |
| [Requirements and specifications](requirements-and-specs.md)    | How requirements and acceptance criteria are written and identified     |
| [Design and architecture](design-and-architecture.md)           | When an ADR, design doc or threat model is required                     |
| [Implementation standards](implementation-standards.md)         | Branches, commits, sign-off, licensing, coding-standard routing         |
| [Verification and testing](verification-and-testing.md)         | Test levels required per change class; what counts as verified          |
| [Code review](code-review.md)                                   | Reviewer requirements, review checklist, reviewing AI-generated changes |
| [Security and supply chain](security-and-supply-chain.md)       | Security-by-design obligations, dependencies, images, scanners          |
| [Release and deployment](release-and-deployment.md)             | Versioning, release readiness, rollout and rollback                     |
| [Operations and incidents](operations-and-incidents.md)         | Defect severity, hotfix path, post-incident review                      |
| [Traceability and evidence](traceability-and-evidence.md)       | Linking requirement → code → test → evidence                            |

## Templates

| Template                                            | Use for                                       |
| --------------------------------------------------- | --------------------------------------------- |
| [Specification](templates/spec.md)                  | New features and C2/C3 changes                |
| [Implementation plan](templates/plan.md)            | Any C1+ change an agent plans before building |
| [Threat model](templates/threat-model.md)           | C3 changes and new trust boundaries           |
| [Evidence record](templates/evidence.md)            | Proof that acceptance criteria were met       |
| [Release checklist](templates/release-checklist.md) | Each tagged release                           |
| [ADR](../adr/template.md) (existing)                | Architecture decisions                        |
| [Design document](../design/template.md) (existing) | Detailed component design                     |

## Where artifacts live

| Artifact                  | Location                             |
| ------------------------- | ------------------------------------ |
| Specifications            | `docs/specs/<program>/`              |
| Architecture decisions    | `docs/adr/NNNN-<slug>.md`            |
| Design documents          | `docs/design/<slug>.md`              |
| Implementation plans      | `.github/plans/<slug>.md`            |
| Evidence ledgers          | `.github/evidence/<program>/`        |
| Coding standards          | `.github/skills/<language>/SKILL.md` |
| Service-specific guidance | `<service>/Agents.md`                |
| CI gates                  | `.github/workflows/`                 |

## Precedence

When sources disagree, apply them in this order:

1. The **hard limits** in [Agent guardrails](agent-guardrails.md) and the
   security defaults in
   [`.github/copilot-instructions.md`](../../.github/copilot-instructions.md).
   Only a maintainer can waive one, explicitly, for a named task; the waiver
   is recorded in the plan or pull request.
2. The explicit instruction of the person who owns the task.
3. The service's `Agents.md`.
4. These SDLC documents.
5. Language skills and other general guidance.

## Changing these documents

Changes to `docs/sdlc/` or `.github/skills/sdlc/` are class **C2**: they need a
pull request reviewed by a code owner, and the change must keep the routing in
`AGENTS.md`, `.github/copilot-instructions.md` and
`.cursor/rules/scenescape.mdc` accurate.
