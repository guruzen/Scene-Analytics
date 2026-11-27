<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Release and Deployment

## Versioning

- The product version is the single value in
  [`version.txt`](../../version.txt).
- Versions follow `MAJOR.MINOR.PATCH`:
  - **MAJOR** for breaking changes to public contracts or removed features;
  - **MINOR** for backward-compatible features;
  - **PATCH** for backward-compatible fixes.
- The Helm chart version in `kubernetes/scenescape-chart/` moves with the
  product version unless the chart changes on its own.
- Changing `version.txt` is part of release preparation only, never of a
  feature change.

## Release readiness

A release is ready when the [release checklist](templates/release-checklist.md)
is complete. In summary:

- every change in the release met its Definition of Done;
- acceptance, functional and stability test suites pass on the release
  candidate images;
- security scanners show no unaccepted critical or high findings;
- every spec included in the release is `COMPLETE`, or explicitly listed as
  partial with its feature flag off by default;
- upgrade from the previous release is tested for Docker Compose and Helm,
  including database migrations;
- release notes are written in `docs/user-guide/release-notes/`.

## Release notes

Each user-visible change gets an entry under one of: _New_, _Changed_,
_Fixed_, _Deprecated_, _Removed_, _Security_. Breaking changes and required
upgrade steps go first. Agents draft entries; the release owner approves them.

## Rollout

- Ship risky behavior disabled by default behind configuration, and enable it
  in a later release once field evidence supports it.
- Database migrations are backward compatible for at least one release so a
  rollback of the application does not require a rollback of the schema.
- Deprecate before removing: announce in release notes, keep the old behavior
  working for at least one minor release, then remove in a release that says
  so.

## Rollback

Every C2 and C3 change documents how to undo it:

- **Disable:** which flag or value turns the behavior off;
- **Revert:** whether the code can be reverted cleanly, and which migrations or
  data changes that leaves behind;
- **Restore:** for data changes, how to recover the previous state.

C3 changes exercise the rollback before release and record the result in the
evidence record.

## Hotfixes

See [Operations and incidents](operations-and-incidents.md#hotfix-path).
