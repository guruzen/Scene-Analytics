<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Design and Architecture

Scenescape records architecture decisions as ADRs
([ADR 1](../adr/0001-record-architecture-decisions.md)) and detailed designs as
design documents. This page says when each is required.

## Architecture Decision Record (ADR)

Write an ADR from [the template](../adr/template.md) in
`docs/adr/NNNN-<slug>.md` (next free number) when a change:

- adds, removes, splits or merges a service;
- changes how services communicate (new topic family, protocol, broker, API
  style);
- chooses or replaces a datastore, message broker, inference runtime or other
  major dependency;
- changes a cross-cutting concern: authentication model, tenancy, retention,
  observability stack, deployment topology;
- introduces a pattern other teams are expected to follow;
- reverses or supersedes an existing ADR.

An ADR records the context, the decision, the alternatives considered and the
consequences. It starts `Proposed`, becomes `Accepted` once a code owner
approves the pull request that adds it, and is never deleted, only
`Superseded`.

## Design document

Write a design document from [the template](../design/template.md) in
`docs/design/` when the implementation is large enough that reviewers need the
shape of the solution before reading code: typically a new service, a new
pipeline or a change touching three or more modules.

## Threat model

A threat model from [the template](templates/threat-model.md) is required for
every C3 change and for any change that:

- introduces or moves a trust boundary (new network listener, new external
  input, new identity, new privilege);
- handles credentials, tokens or personal data in a new way;
- exposes a service outside the cluster or Compose network.

Store it next to the specification
(`docs/specs/<program>/threat-model.md`) or, for non-feature work, alongside
the plan. Use STRIDE per trust boundary as the minimum method.

## Design principles

These apply to every design and are checked in review:

- **Reuse `scene_common`.** Shared MQTT, REST, geometry, schema and logging
  logic belongs there, not copied into services.
- **Runtime state vs persistence.** The Scene Controller owns runtime state;
  the Manager owns persistence. Do not blur that split without an ADR.
- **Contracts are explicit.** MQTT payloads are validated against JSON schemas;
  REST and gRPC changes are documented in the API reference.
- **Backward compatibility first.** Prefer additive changes; break a contract
  only through a C3 change with a migration path.
- **Fail safe and visibly.** Degraded dependencies produce clear errors and
  metrics, never silent wrong answers.
- **Configurable, not forked.** Behavior differences between deployments go
  through configuration, with safe defaults.
- **Observable.** New paths emit the metrics and logs needed to operate them.
