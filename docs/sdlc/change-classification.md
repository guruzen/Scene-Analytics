<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Change Classification

Every change is assigned exactly one class before planning starts. The class
scales the process: low-risk changes stay fast, high-risk changes get the
scrutiny they need.

**Rule: if any criterion of a higher class applies, the higher class wins.**
When unsure between two classes, pick the higher one and say why.

## Classes

### C0 — Trivial

No change to runtime behavior, build output or interfaces.

- Typo, wording or formatting fixes in documentation or comments.
- Prettier or indentation-only changes.
- Renaming a local variable within one function.

### C1 — Standard

A contained behavior change inside one service, with no change to any
contract another component depends on.

- Bug fix inside one service.
- Small feature behind an existing interface.
- New or improved tests.
- Internal refactor with unchanged public behavior.
- Documentation describing new or changed behavior.

### C2 — Significant

A change that crosses a boundary, alters a contract or is costly to undo.

- New feature or new service.
- Changes spanning more than one service, or to `scene_common/`.
- Any change to a public contract: REST or gRPC API, MQTT topic or JSON schema
  (`controller/src/schema/`, `tracker/schema/`), CLI flags, environment
  variables.
- Database schema or data migration.
- New or upgraded third-party dependency or base image.
- Docker Compose, Helm chart or Kubernetes manifest changes.
- Performance-sensitive paths: tracking, geometry, ingestion.
- Changes to `docs/sdlc/`, skills or agent routing files.

### C3 — Critical

A change where a defect could compromise security, lose data, break users or
break the delivery pipeline.

- Authentication, authorization, session, token or Keycloak logic.
- Secrets, certificates, TLS or cryptography handling.
- Privilege changes: root execution, capabilities, host mounts, network
  exposure, RBAC.
- Breaking changes to any public contract, or removal of a feature.
- Destructive or irreversible data operations; retention and deletion logic.
- CI/CD, release, signing or security-scanning workflows
  (`.github/workflows/`).
- Licensing, `REUSE.toml`, `LICENSES/`, `CODEOWNERS`.
- Hotfixes for production incidents (fast path, but full review afterwards;
  see [Operations and incidents](operations-and-incidents.md)).

## Required ceremony

| Requirement                           | C0  | C1              | C2                          | C3                           |
| ------------------------------------- | --- | --------------- | --------------------------- | ---------------------------- |
| Issue / ticket                        | —   | Recommended     | Required                    | Required                     |
| Acceptance criteria                   | —   | In issue or PR  | In spec                     | In spec                      |
| Specification (`docs/specs/`)         | —   | —               | Required for features       | Required                     |
| ADR (`docs/adr/`)                     | —   | —               | If a trigger applies        | If a trigger applies         |
| Threat model                          | —   | —               | If a trust boundary changes | Required                     |
| Written plan                          | —   | In PR           | `.github/plans/`            | `.github/plans/`             |
| Owner acknowledges plan before build  | —   | —               | Required                    | Required                     |
| Tests                                 | —   | Unit            | Unit + functional           | Unit + functional + negative |
| Security review skill applied         | —   | If triggered    | If triggered                | Required                     |
| Evidence record (`.github/evidence/`) | —   | —               | Required                    | Required                     |
| Human approvals                       | 1   | 1               | 1 code owner                | 2, incl. 1 code owner        |
| Rollback / disable strategy           | —   | —               | Documented                  | Documented and exercised     |
| Release-notes entry                   | —   | If user-visible | Required                    | Required                     |

ADR triggers and threat-model triggers are defined in
[Design and architecture](design-and-architecture.md). Test levels are defined
in [Verification and testing](verification-and-testing.md).

## Recording the class

- State the class and the reason in the plan and in the pull request
  description, for example: `Class: C2 — changes the detector MQTT schema`.
- If the class changes during the work (for example, a C1 fix turns out to
  need a schema change), stop, reclassify, and satisfy the higher class's
  requirements before continuing.
