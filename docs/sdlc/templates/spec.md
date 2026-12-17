<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

<!--
Specification template. Copy to docs/specs/<program>/<PREFIX>-<NN>-<slug>.md.
Delete guidance comments once filled in. See docs/sdlc/requirements-and-specs.md.
-->

# <PREFIX>-<NN> — <Title>

**Status:** DRAFT <!-- DRAFT | APPROVED | IN PROGRESS | COMPLETE | BLOCKED | WITHDRAWN -->
**Change class:** C2 <!-- C2 | C3, with reason -->
**Owner:** <name or team>
**Dependencies:** <other iterations or specs, or "None">
**Program:** <program name>

## Objective

<!-- One paragraph: the problem and the outcome, not the implementation. -->

## User stories

- As a <role>, I want <capability> so that <benefit>.

## Functional requirements

1. `<PREFIX>-<NN>-FR1` — <requirement>.
2. `<PREFIX>-<NN>-FR2` — <requirement>.

## Non-functional requirements

<!-- Delete rows that do not apply; give numbers where possible. -->

| Area          | Requirement |
| ------------- | ----------- |
| Performance   |             |
| Scalability   |             |
| Reliability   |             |
| Security      |             |
| Privacy       |             |
| Compatibility |             |
| Observability |             |

## Implementation design

<!-- Summary of the approach. Link an ADR or design doc for anything larger. -->

## API, data and events

<!-- REST/gRPC endpoints, MQTT topics and schemas, database changes, configuration. -->

## UX and operational behavior

## Security, privacy and failure handling

<!-- Trust boundaries, authorization, data retention, degraded-dependency behavior.
Link the threat model for C3. -->

## Acceptance criteria

- [ ] `<PREFIX>-<NN>-AC1` — Given <context>, when <action>, then <observable result>.
- [ ] `<PREFIX>-<NN>-AC2` — Given <context>, when <action>, then <observable result>.

## Required tests

- [ ] <test level and what it proves> — covers `<PREFIX>-<NN>-AC1`.

## Evidence required

- [ ] <CI run, benchmark output, screenshot, measurement>.

## Out of scope

-

## Rollback / disable strategy

<!-- Flag or setting that disables it; whether code and migrations revert cleanly. -->

## Implementation record

<!-- Filled in during build: link the plan, pull requests and evidence record. -->

- Plan:
- Pull requests:
- Evidence: `.github/evidence/<program>/<PREFIX>-<NN>-<slug>.md`
