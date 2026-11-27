<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Requirements and Specifications

## When a specification is required

| Class | Where requirements live                                         |
| ----- | --------------------------------------------------------------- |
| C0    | None                                                            |
| C1    | Acceptance criteria in the issue or pull request                |
| C2    | `docs/specs/<program>/` for features; the plan for non-features |
| C3    | `docs/specs/<program>/`                                         |

Start new specifications from [the template](templates/spec.md). The
Bluetooth positioning program (`docs/specs/bluetooth-positioning/`) is the
reference example of a multi-iteration program with a README index,
architecture, data contracts and one spec per iteration.

## Identifiers

Requirements and acceptance criteria need stable identifiers so tests,
commits and evidence can reference them.

- **Program prefix:** two to four upper-case letters, for example `BT` or `UX`.
- **Iteration:** `<PREFIX>-<NN>`, for example `BT-10`.
- **Functional requirement:** `<PREFIX>-<NN>-FR<k>`, for example `BT-10-FR3`.
- **Acceptance criterion:** `<PREFIX>-<NN>-AC<k>`, for example `BT-10-AC2`.

Identifiers are never reused. A withdrawn requirement keeps its identifier and
is marked `WITHDRAWN` with a reason.

## Writing good acceptance criteria

Each acceptance criterion:

- states an observable outcome, not an implementation step;
- can be checked by an automated test or a recorded observation;
- names the condition, the action and the expected result
  (_given / when / then_ works well);
- covers failure behavior as well as the happy path when the change handles
  untrusted input, permissions or degraded dependencies.

Weak: "The battery display works."
Strong: "`BT-10-AC2` — Given a tag that has never reported battery, when an
operator opens the device panel, then battery shows _Unknown_, not 0%."

## Non-functional requirements

Specifications for C2 and C3 changes state the non-functional requirements
that apply, with numbers where possible:

- **Performance:** latency, throughput or frame-rate budget, and the hardware
  it is measured on.
- **Scalability:** expected scene, camera and object counts.
- **Reliability:** behavior when MQTT, the database or a downstream service is
  unavailable.
- **Security and privacy:** authentication, authorization, data retention.
- **Compatibility:** supported deployment targets (Docker Compose, Helm),
  upgrade path from the previous release.
- **Observability:** metrics, logs and traces the feature emits.

## Spec status values

`DRAFT` → `APPROVED` → `IN PROGRESS` → `COMPLETE`, or `BLOCKED` / `WITHDRAWN`.
A spec moves to `COMPLETE` only when its evidence record shows every
acceptance criterion met (see [Traceability and evidence](traceability-and-evidence.md)).
