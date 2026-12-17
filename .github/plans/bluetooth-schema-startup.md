<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Plan — Bluetooth schema readiness on native API upgrades

## Summary

- **Ticket / spec:** User-reported Live Scenes and Bluetooth configuration HTTP 500; [BT-16 production hardening](../../docs/specs/bluetooth-positioning/BT-16-production-hardening.md).
- **Change class:** C2 — automatically executes the existing additive database migration on API upgrades.
- **Owner:** Scene Analytics task owner, who requested the permanent migration, readiness, failure isolation and regression fix.
- **Status:** ACKNOWLEDGED

## Problem

The native Compose API starts with `serve`, while the lifecycle tool runs `migrate` only on installation or legacy cutover. An upgraded image can serve requests against a pre-Bluetooth database with missing tables. A connectivity-only health check reports ready while scene and Bluetooth requests fail.

## Acceptance criteria

- `BT-UPGRADE-AC1` — On normal API startup, create missing native tables and indexes before listening, preserve existing scenes, observations and Bluetooth records, and safely repeat the operation.
- `BT-UPGRADE-AC2` — Serialize migrations across PostgreSQL startup processes; fail startup on migration errors and report HTTP 503 from readiness if the native schema is incomplete or inaccessible.
- `BT-UPGRADE-AC3` — If the Bluetooth schema becomes unavailable at runtime, return existing vision/scene data with explicit degraded Bluetooth status; Bluetooth management requests return a schema-specific HTTP 503 instead of a raw HTTP 500.

## Scope

**In scope:** Native control API CLI, ORM schema inspection, Bluetooth schema error classification, scene bundle/live payload, Bluetooth route dependency, regression tests (SQLite and a disposable PostgreSQL smoke runner) and production runbook.

**Out of scope:** New database models, destructive or legacy-data migrations, changes to identity, MQTT contracts, Docker/Helm manifests, UI appearance or unrelated API logic.

**Services touched and guidance read:** Control API (no service-specific `Agents.md` at the reviewed revision); root agent rules and Python/testing/documentation skills.

## Approach

Reuse the current additive migration from `serve`, including its duplicate-resource guard. Use a single transaction and a PostgreSQL transaction-scoped advisory lock so existing Helm init containers and concurrent API starts cannot race. Verify mapped tables and columns rather than treating a reachable database as healthy. Keep HTTP liveness independent of readiness. Catch only missing Bluetooth table/column errors in the optional scene overlay and Bluetooth API; never silently suppress other failures.

## Alternatives considered

- Manually create the tracked-position table — leaves other tables and constraints missing.
- Run migrations from the lifecycle utility alone — misses direct Compose starts.
- Drop/reseed the database — unnecessarily risks existing data.

## Steps

| #   | Change                              | Files / services         | Proves  | Verification command                                                                       |
| --- | ----------------------------------- | ------------------------ | ------- | ------------------------------------------------------------------------------------------ |
| 1   | Add upgrade and failure regressions | Control API tests        | AC1–AC3 | `PYTHONPATH=control-api pytest -q control-api/tests/test_bluetooth_scene.py -k bt_upgrade` |
| 2   | Guard migration and readiness       | CLI, database, API       | AC1–AC2 | Same regression tests plus native API tests                                                |
| 3   | Isolate Bluetooth schema errors     | Scene and Bluetooth APIs | AC3     | Same regression tests plus Bluetooth API tests                                             |
| 4   | Document deployment and rollback    | Bluetooth runbook        | AC1–AC3 | Review and formatting                                                                      |

## Contracts and compatibility

No new tables, columns, CLI flags or configuration variables. Successful responses remain unchanged. Health becomes HTTP 503 for an incomplete/unavailable schema; Bluetooth endpoints return a structured retryable 503 for missing Bluetooth schema, and scene responses include additive status fields only in the degraded case.

## Risks

| Risk                                                            | Likelihood | Impact | Mitigation                                                                   |
| --------------------------------------------------------------- | ---------- | ------ | ---------------------------------------------------------------------------- |
| Concurrent database migrations                                  | Medium     | High   | PostgreSQL transaction advisory lock; use one connection                     |
| Existing schema has incompatible columns or duplicate resources | Low        | High   | Fail before listening with a diagnostic; never drop or rewrite data          |
| Bluetooth query fails after startup                             | Low        | Medium | Preserve vision response and expose degraded state; health remains not ready |

## Rollout and rollback

- Back up PostgreSQL, rebuild the native API/worker image, and restart. The additive migration runs automatically.
- Roll back the API image if necessary; leave the additive tables intact. Do not remove or reinitialize the database volume.

## Open questions

None affecting the design. Deployment verification requires an existing PostgreSQL-backed installation or disposable PostgreSQL test environment.

## Deviations

Repository issues are disabled (GitHub returned 410 when creating the defect
ticket). Use this plan, the user-reported defect and the BT-16 specification as
the traceable work item.
