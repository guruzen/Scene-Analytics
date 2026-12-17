<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

<!--
Release checklist template. Copy into the release tracking issue for each release.
See docs/sdlc/release-and-deployment.md.
-->

# Release Checklist — <version>

- **Release owner:**
- **Target date:**
- **Release branch / candidate commit:**

## Scope

- [ ] Every change in the release is listed with its change class.
- [ ] Every included spec is `COMPLETE`, or listed below as partial with its
      feature flag off by default.

| Spec / change | Class | Status | Flag default |
| ------------- | ----- | ------ | ------------ |
|               |       |        |              |

## Quality

- [ ] `make run_basic_acceptance_tests` passes on the release-candidate images.
- [ ] `make run_functional_tests` passes.
- [ ] `make run_ui_tests` passes.
- [ ] `make run_stability_tests` passes, or the deviation is accepted below.
- [ ] Performance and metric suites show no regression beyond agreed budgets.
- [ ] No test was skipped or weakened for this release without a recorded
      justification.

## Security and compliance

- [ ] CodeQL, Bandit, Gitleaks, Trivy, zizmor and ClamAV show no unaccepted
      critical or high findings.
- [ ] Every accepted finding has a triage record with an owner and revisit date.
- [ ] `reuse lint` passes.
- [ ] `third-party-programs.txt` is up to date.

## Upgrade and rollback

- [ ] Upgrade from the previous release tested with Docker Compose.
- [ ] Upgrade from the previous release tested with Helm.
- [ ] Database migrations run forward cleanly on a copy of previous-release data.
- [ ] Rollback steps for C3 changes exercised and recorded.

## Documentation

- [ ] `version.txt` and the Helm chart version are updated.
- [ ] Release notes written in `docs/user-guide/release-notes/`, breaking changes
      and upgrade steps first.
- [ ] User guide updated for every user-visible change.

## Sign-off

| Role          | Name | Date |
| ------------- | ---- | ---- |
| Release owner |      |      |
| Code owner    |      |      |
| Security      |      |      |

## Accepted deviations

-
