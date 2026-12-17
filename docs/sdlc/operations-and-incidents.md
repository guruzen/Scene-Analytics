<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Operations and Incidents

## Defect severity

| Severity | Definition                                                                                            | Target response                |
| -------- | ----------------------------------------------------------------------------------------------------- | ------------------------------ |
| S1       | Security vulnerability under active exploitation, data loss, or the system is unusable for most users | Start immediately; hotfix path |
| S2       | A major feature is broken with no workaround, or a security vulnerability is confirmed                | Fix in the next patch release  |
| S3       | A feature is degraded and a workaround exists                                                         | Fix in a planned release       |
| S4       | Cosmetic issue or minor inconvenience                                                                 | Backlog                        |

Security vulnerabilities are reported and handled through
[`SECURITY.md`](../../SECURITY.md), never in a public issue.

## Defect records

A defect report states: the version (`version.txt`) and deployment type, steps
to reproduce, expected and actual behavior, and logs with secrets redacted.
The fix follows the normal lifecycle at its own change class and includes a
regression test.

## Hotfix path

For S1 defects, and S2 defects a release owner designates as urgent:

1. Branch `hotfix/<ticket>` from the affected release tag.
2. Make the smallest change that removes the impact. Include a regression test.
3. One code-owner approval is enough to merge; the change is still C3 for
   everything else.
4. Release as a PATCH version.
5. Within five working days, complete the remaining C3 obligations (second
   review, full test suites, evidence record) and merge the fix forward to the
   default branch.

## Post-incident review

Every S1, and any S2 that reached users, gets a blameless post-incident review
within ten working days, covering:

- timeline from introduction to detection to resolution;
- impact: who and what was affected, for how long;
- root cause and contributing factors;
- why existing tests, reviews or scanners did not catch it;
- actions, each with an owner and a due date. At least one action should
  strengthen a test, gate or guardrail so the same class of defect is caught
  earlier.

Store reviews where the team tracks incidents. Lessons that change process are
proposed as C2 changes to these SDLC documents.

## Observability expectations

New features expose enough to operate them without attaching a debugger:

- structured logs at service boundaries, without secrets or personal data;
- metrics for throughput, latency and errors on new paths (see the
  controller's OpenTelemetry pattern in
  [ADR 2](../adr/0002-controller-otel.md));
- health or readiness signals that reflect real dependency state.
