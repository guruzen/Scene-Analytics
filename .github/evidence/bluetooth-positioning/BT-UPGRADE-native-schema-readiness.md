<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# BT-UPGRADE Evidence — Native schema readiness

## Status

**BLOCKED** — focused regressions and disposable PostgreSQL verification pass;
full deployment/image verification and human review remain outstanding.

- **Spec:** `docs/specs/bluetooth-positioning/BT-16-production-hardening.md`
- **Plan:** `.github/plans/bluetooth-schema-startup.md`
- **Change class:** C2
- **Baseline:** `3f30ecec62f37523ec18fc489b1e8e4a8a71075e`

## Traceability matrix

| Acceptance criterion | Proven by                                                                                                       | Result |
| -------------------- | --------------------------------------------------------------------------------------------------------------- | ------ |
| BT-UPGRADE-AC1       | `test_bt_upgrade_serve_migrates_existing_database_before_listening`, PostgreSQL smoke runner                    | PASS   |
| BT-UPGRADE-AC2       | Startup failure and incompatible-column tests; real PostgreSQL concurrent/repeated migrations; readiness checks | PASS   |
| BT-UPGRADE-AC3       | Schema-degraded scene/management tests and psycopg error-classification test; PostgreSQL smoke runner           | PASS   |

## Commands run

The original three regressions were executed against the unchanged implementation
before the patch: **3 failed**. After the patch and two additional regressions:

```bash
PYTHONPATH=control-api python -m pytest -q control-api/tests/test_bluetooth_scene.py -k bt_upgrade
```

**5 passed**, 8 deselected.

The branch's focused Bluetooth gate and native concurrency regressions:

```bash
PYTHONPATH=control-api python -m pytest -q \
  control-api/tests/test_bluetooth_*.py \
  control-api/tests/test_native_api.py::test_native_updates_require_revision_and_reject_stale_writes \
  control-api/tests/test_native_api.py::test_resource_kind_uid_unique_index_survives_migrate \
  control-api/tests/test_native_api.py::test_native_delete_requires_current_revision
```

**138 passed.**

Real PostgreSQL 16.2 smoke test, with a fresh empty local disposable
`scenescape_test_upgrade` database (PostgreSQL binaries supplied by the
test environment only; no product dependency added):

```bash
PYTHONPATH=control-api python control-api/tests/postgres_upgrade_smoke.py
```

Result: PostgreSQL schema failure is visible without losing vision data;
two separate concurrent CLI migrations both succeed, all 12 Bluetooth
tables exist, existing scene and observations remain, and a third migration
is idempotent. All three checks passed.

Broader comparison against the same pinned dependencies and source baseline:

```bash
PYTHONPATH=control-api python -m pytest -q \
  control-api/tests/test_bluetooth_*.py control-api/tests/test_native_api.py
```

- Baseline: 183 passed, 6 failed.
- Patched: 188 passed, the same 6 failed.
- The six unchanged failures concern resource/camera mutation revisions,
  scene deletion, model-library upload and sensor icon revision. They are
  outside this migration correction and were not weakened or removed.

The following repository checks passed on a tracked local snapshot of the
materialized control API sources, Helm fixtures and changed documentation
(98 tracked files). This is not an entire-repository lint result.

```bash
make prettier-check
make indent-check
reuse lint
```

REUSE reported 96/96 license-relevant files covered; the existing Python
indentation checker also passed explicitly for all seven changed/new Python
files. Full-repository lint and image build remain for the remote gate.

## Rollout / rollback

Back up PostgreSQL, rebuild the native image, restart and verify readiness,
vision scenes and Bluetooth configuration. To roll back, restore the previous
application image without deleting additive tables. Do not drop or reseed
the persistent database. See the production runbook for lifecycle commands.

## Blockers

| Criterion                  | What is blocked                                                                      | Step that closes it                                                                                                 | Owner            |
| -------------------------- | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- | ---------------- |
| C2 deployment verification | Full Compose/Helm image rollout isn't available in the source-excerpt test workspace | Rebuild images, deploy against a backed-up existing PostgreSQL database, check readiness, Live Scenes and Bluetooth | Deployment owner |
| C2 review                  | Code owner approval has not been obtained                                            | Review the commit and gate results                                                                                  | Code owner       |
| Repository issue           | Issues are disabled (410)                                                            | Track via this plan and evidence                                                                                    | Repository owner |

## Release note draft

Native API startups now reconcile existing databases before serving requests,
including Bluetooth positioning tables. Readiness detects an incomplete
schema, and missing Bluetooth schema no longer discards vision scene data.
