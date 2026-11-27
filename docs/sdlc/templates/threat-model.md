<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

<!--
Threat model template (STRIDE per trust boundary). Store next to the spec,
e.g. docs/specs/<program>/threat-model.md. See docs/sdlc/design-and-architecture.md.
-->

# Threat Model — <Feature or Change>

- **Spec / plan:** <link>
- **Change class:** C3 <!-- or C2 when a trust boundary changes -->
- **Authors:** <names>
- **Reviewed by:** <code owner>
- **Date:** YYYY-MM-DD

## System context

<!-- What the feature does and which components take part. A small diagram helps. -->

## Assets

| Asset | Why it matters | Sensitivity |
| ----- | -------------- | ----------- |
|       |                |             |

## Actors

| Actor | Trust level | Access |
| ----- | ----------- | ------ |
|       |             |        |

## Trust boundaries and data flows

| ID  | Boundary (from → to) | Data crossing | Protocol / auth |
| --- | -------------------- | ------------- | --------------- |
| TB1 |                      |               |                 |

## Threats (STRIDE)

<!-- One row per credible threat per boundary. Category: S, T, R, I, D or E. -->

| ID  | Boundary | Category | Threat | Likelihood | Impact | Mitigation | Status |
| --- | -------- | -------- | ------ | ---------- | ------ | ---------- | ------ |
| T1  | TB1      |          |        |            |        |            | Open   |

## Security requirements

<!-- Mitigations turned into testable requirements; add them to the spec's acceptance criteria. -->

- `<ID>-AC<k>` — <requirement>

## Residual risks

| Risk | Why accepted | Accepted by | Revisit by |
| ---- | ------------ | ----------- | ---------- |
|      |              |             |            |
