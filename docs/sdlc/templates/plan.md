<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

<!--
Implementation plan template. For C2/C3 copy to .github/plans/<slug>.md;
for C1 the same headings can go in the pull request description.
Delete guidance comments once filled in. See docs/sdlc/lifecycle.md (Plan).
-->

# Plan — <Title>

## Summary

- **Ticket / spec:** <JIRA key, issue, or docs/specs/... link>
- **Change class:** <C1 | C2 | C3> — <one-line reason>
- **Owner:** <person who acknowledges this plan>
- **Status:** DRAFT <!-- DRAFT | ACKNOWLEDGED | IN PROGRESS | DONE | ABANDONED -->

## Problem

<!-- One paragraph. -->

## Acceptance criteria

<!-- Copy IDs from the spec, or write them here for C1. -->

- `<ID>` — <criterion>

## Scope

**In scope:**

- <service / files>

**Out of scope:**

-

**Services touched and `Agents.md` read:**

- [ ] `<service>/Agents.md`

## Approach

<!-- The chosen design in a few paragraphs. Link ADR / design doc / threat model. -->

## Alternatives considered

- <option> — <why not>

## Steps

<!-- Each step should be independently verifiable and map to acceptance criteria. -->

| #   | Change | Files / services | Proves | Verification command |
| --- | ------ | ---------------- | ------ | -------------------- |
| 1   |        |                  | `<ID>` |                      |

## Contracts and compatibility

<!-- API, MQTT schema, database, config or CLI changes and how compatibility is kept. Write "None" if none. -->

## Risks

| Risk | Likelihood | Impact | Mitigation |
| ---- | ---------- | ------ | ---------- |
|      |            |        |            |

## Rollout and rollback

- **Flag / default:**
- **Rollback:**

## Open questions

<!-- Anything here blocks Definition of Ready if it could change the approach. -->

-

## Deviations

<!-- Filled in during build: what changed from this plan, why, and who agreed. -->

-
