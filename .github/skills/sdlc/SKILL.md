---
name: sdlc
description: >-
  Scenescape SDLC gate for AI agents. Load BEFORE planning or implementing any
  code, configuration, test, CI or documentation change in this repository
  (skip only for read-only questions). Classifies the change (C0–C3), applies
  the agent guardrails, checks Definition of Ready, and says which spec, ADR,
  threat model, plan, tests and evidence the change needs before it counts as
  done.
---

<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# AI Agent Skill: SDLC Gate

The process itself is canonical in [`docs/sdlc/`](../../../docs/sdlc/README.md).
This skill is the procedure an agent follows to apply it. When this skill and
`docs/sdlc/` disagree, `docs/sdlc/` wins; fix this skill.

## Procedure

### Step 1 — Read the guardrails

Read [`docs/sdlc/agent-guardrails.md`](../../../docs/sdlc/agent-guardrails.md)
in full once per session. Its hard limits apply for the whole task; its
stop-and-ask triggers apply at every step below.

### Step 2 — Classify the change

Use [`docs/sdlc/change-classification.md`](../../../docs/sdlc/change-classification.md).

- Pick the highest class whose criteria apply. When unsure, pick the higher.
- Write the class and a one-line reason where the user can see it, e.g.
  `Class: C2 — adds a field to the detector MQTT schema`.
- **C3:** stop and confirm with the task owner before planning further.

### Step 3 — Gather context

1. Read `<service>/Agents.md` for every service you expect to touch.
2. Search for prior work in the area and build on it:
   - `docs/specs/` — specifications and acceptance criteria;
   - `docs/adr/` — decisions you must respect or explicitly supersede;
   - `docs/design/` — component designs;
   - `.github/plans/` — in-flight or future plans;
   - `.github/evidence/` — what is already proven or blocked.
3. Optional: `graphify-out/GRAPH_REPORT.md` summarizes the code graph (hub
   classes, clusters). With the graphify CLI installed (`pip install
   graphifyy`), `graphify explain "<symbol>"` and `graphify affected "<symbol>"`
   show dependencies and impact. The graph may be stale (its build commit is in
   the report); confirm against the code.
4. Load the language skills for the file types you will edit (routing in
   `.github/copilot-instructions.md`), and the
   [`security`](../security/SKILL.md) skill if any of its triggers apply.

### Step 4 — Check Definition of Ready

Walk the checklist for the class in
[`docs/sdlc/definition-of-ready-and-done.md`](../../../docs/sdlc/definition-of-ready-and-done.md#definition-of-ready).
For each unmet item, either produce the missing artifact (Step 5) or ask the
task owner. Do not start building with an open question that could change
the approach.

### Step 5 — Produce the required artifacts

| Class | Before building                                                                                                |
| ----- | -------------------------------------------------------------------------------------------------------------- |
| C0    | Nothing                                                                                                        |
| C1    | Acceptance criteria and a short plan (headings from the plan template) in your reply or the PR description     |
| C2    | Spec (features) or plan requirements; ADR / threat model if triggered; plan in `.github/plans/`; owner acknowledges the plan |
| C3    | All of C2, plus a threat model; owner acknowledges the plan                                                     |

Templates: [`docs/sdlc/templates/`](../../../docs/sdlc/templates/) and
[`docs/adr/template.md`](../../../docs/adr/template.md). ADR and threat-model
triggers are in
[`docs/sdlc/design-and-architecture.md`](../../../docs/sdlc/design-and-architecture.md).

For C2 and C3, present the plan and wait for the owner's acknowledgement
before writing code. If the harness has a plan mode, use it.

### Step 6 — Build

Follow [`docs/sdlc/implementation-standards.md`](../../../docs/sdlc/implementation-standards.md)
and the guardrails' _While building_ rules:

- stay within the plan's scope; report unrelated findings separately;
- tests and docs change in the same change as the code;
- record any deviation from the plan in its _Deviations_ section;
- if the work turns out to be a higher class, stop and go back to Step 2.

### Step 7 — Verify

Run the tests the class requires, per
[`docs/sdlc/verification-and-testing.md`](../../../docs/sdlc/verification-and-testing.md),
using the [`test-verification-gate`](../test-verification-gate/SKILL.md)
procedure (fresh images, narrowest command, one rerun after rebuild). Always
also run:

```bash
make prettier-check
```

```bash
make indent-check
```

```bash
reuse lint
```

For C2 and C3, create or update the evidence record from
[`docs/sdlc/templates/evidence.md`](../../../docs/sdlc/templates/evidence.md)
and the program's README ledger.

### Step 8 — Check Definition of Done and report

Walk the Definition of Done checklist for the class. Then report to the task
owner:

1. the class and reason;
2. what changed, by file or service;
3. each acceptance criterion and what proves it;
4. exact commands run and their results, including failures;
5. anything blocked or partial, with the command or step that will close it;
6. artifacts created (spec, ADR, plan, threat model, evidence).

Commit, push or open a pull request only when the owner asks or a configured
repository hook requires it. Fill in the pull request template, including the
change class.

## Quick reference

| Question                                   | Source                                                  |
| ------------------------------------------ | ------------------------------------------------------- |
| What may I never do?                       | `docs/sdlc/agent-guardrails.md` §1                      |
| When must I stop and ask?                  | `docs/sdlc/agent-guardrails.md` §2                      |
| Which class is this?                       | `docs/sdlc/change-classification.md`                    |
| Do I need an ADR or threat model?          | `docs/sdlc/design-and-architecture.md`                  |
| Which tests are required?                  | `docs/sdlc/verification-and-testing.md`                 |
| How do I run tests so results count?       | `.github/skills/test-verification-gate/SKILL.md`        |
| What goes in a commit or PR?               | `docs/sdlc/implementation-standards.md`                 |
| How do I record proof?                     | `docs/sdlc/traceability-and-evidence.md`                |
