<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Verification and Testing

How to write tests is defined in the
[`testing`](../../.github/skills/testing/SKILL.md) skill. How to run them and
when results count is defined in
[`test-verification-gate`](../../.github/skills/test-verification-gate/SKILL.md).
This page defines **which** tests each change class needs.

## Test levels

| Level          | What it proves                                     | Typical location / target                                                         |
| -------------- | -------------------------------------------------- | --------------------------------------------------------------------------------- |
| Unit           | A function or class behaves correctly in isolation | `tests/sscape_tests/`, `make run_unit_tests`                                      |
| Functional     | A service behaves correctly in containers          | `tests/functional/`, `make run_functional_tests`                                  |
| Integration    | Services work together end to end                  | `make run_standard_tests`                                                         |
| UI             | The web UIs behave correctly in a browser          | `make run_ui_tests`                                                               |
| Acceptance     | Core user flows work on a full deployment          | `make run_basic_acceptance_tests`                                                 |
| Non-functional | Performance, stability, accuracy budgets hold      | `make run_performance_tests`, `make run_stability_tests`, `make run_metric_tests` |
| Security       | Static analysis, secrets, image and workflow scans | CI: CodeQL, Bandit, Gitleaks, Trivy, zizmor, ClamAV                               |

## Required tests by class

| Class | Minimum required before review                                                                                                                                                                         |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| C0    | Linters only (`make prettier-check`, `make indent-check`)                                                                                                                                              |
| C1    | Unit tests for the changed behavior; existing tests for the touched module pass                                                                                                                        |
| C2    | C1, plus functional tests for every affected service on freshly built images; integration tests when more than one service is affected; non-functional tests when a performance-sensitive path changed |
| C3    | C2, plus negative and abuse-case tests; security scanners green or triaged; rollback exercised                                                                                                         |

## Rules

- **New behavior needs a new test.** A bug fix includes a test that fails
  before the fix and passes after it.
- **Tests trace to criteria.** Name or mark tests with the acceptance
  criterion they prove (for example in the docstring: `Covers BT-10-AC2`).
- **Fresh images.** Container tests run against images rebuilt from the change;
  see the image freshness mapping in `test-verification-gate`.
- **No flaky acceptance.** A test that passes only on retry is a defect to fix,
  not a pass. Record it in the evidence record if it cannot be fixed in scope.
- **Deterministic data.** Use fixtures and `sample_data/`; seed randomness.
- **No weakening.** Never relax an assertion, widen a tolerance or skip a test
  to get green without an explicit, recorded justification approved in review.

## Coverage

Coverage is a guide, not a target. For C2 and C3 changes, new and changed
lines SHOULD be covered by tests; reviewers ask for justification of
significant uncovered logic, especially error handling and permission checks.

## Per-program CI gates

Programs with many iterations SHOULD add a focused CI gate workflow that runs
just their tests, as the Bluetooth (`bluetooth-*-gate.yml`) and scene
workspace (`scene-workspace-ux-gate.yml`) programs do. Gate workflows follow
the C3 rules for CI changes.
