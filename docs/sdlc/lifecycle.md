<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Lifecycle

Every change passes through the same phases. The
[change class](change-classification.md) decides how much each phase demands:
a C0 typo fix moves through all of them in minutes, a C3 change may need
written approval at several.

```
Intake → Define → Design → Plan → Build → Verify → Review → Release → Operate
                    ↑                        │
                    └──── rework loop ───────┘
```

## Phases

### 1. Intake

Capture the request and decide whether it is worth doing.

- **Entry:** an issue, ticket, user request or incident.
- **Activities:** restate the problem; identify affected services; assign a
  preliminary change class.
- **Exit:** the request has an owner, a one-paragraph problem statement and a
  preliminary class.
- **Artifact:** issue or ticket (JIRA key or GitHub issue).

### 2. Define

Turn the request into testable requirements.

- **Entry:** intake complete.
- **Activities:** write user stories and functional requirements; write
  acceptance criteria that can be checked by a test or a recorded observation;
  list what is out of scope.
- **Exit:** [Definition of Ready](definition-of-ready-and-done.md#definition-of-ready)
  met.
- **Artifact:** C0–C1: acceptance criteria in the issue or plan. C2–C3: a
  specification from [the template](templates/spec.md) in `docs/specs/`.
  See [Requirements and specifications](requirements-and-specs.md).

### 3. Design

Decide how, and record decisions that are expensive to reverse.

- **Entry:** requirements agreed.
- **Activities:** choose an approach; consider alternatives; identify new trust
  boundaries, data contracts and failure modes.
- **Exit:** design reviewed at the level the class requires.
- **Artifact:** ADR, design document and/or threat model when
  [Design and architecture](design-and-architecture.md) requires one.

### 4. Plan

Break the work into verifiable steps before writing code.

- **Entry:** design settled.
- **Activities:** list files and services to change, the tests that will prove
  each acceptance criterion, rollout and rollback, and open questions.
- **Exit:** plan written; for C2–C3, plan acknowledged by the task owner before
  build starts.
- **Artifact:** [implementation plan](templates/plan.md) in `.github/plans/`
  (C2–C3) or in the pull request description (C1).

### 5. Build

Implement the plan in small, reviewable increments.

- **Entry:** plan accepted.
- **Activities:** follow [Implementation standards](implementation-standards.md)
  and the relevant language skill; write tests alongside code; update
  documentation as required by `.github/copilot-instructions.md`.
- **Exit:** code complete, linters clean locally, plan deviations recorded.
- **Artifact:** commits on a feature branch.

### 6. Verify

Prove the change works and has not broken anything.

- **Entry:** build complete.
- **Activities:** run the tests [Verification and testing](verification-and-testing.md)
  requires for the class, against fresh images; collect evidence.
- **Exit:** every acceptance criterion maps to a passing test or recorded
  observation; failures are fixed or explicitly reported.
- **Artifact:** test results; for C2–C3, an
  [evidence record](templates/evidence.md).

### 7. Review

An independent human confirms the change is correct, safe and maintainable.

- **Entry:** verification complete and CI green.
- **Activities:** see [Code review](code-review.md).
- **Exit:** required approvals obtained; all blocking comments resolved.
- **Artifact:** approved pull request.

### 8. Release

Ship the change to users in a controlled way.

- **Entry:** merged to the release branch.
- **Activities:** see [Release and deployment](release-and-deployment.md).
- **Exit:** release checklist complete; release notes published.
- **Artifact:** tag, release notes, [release checklist](templates/release-checklist.md).

### 9. Operate

Run, observe and maintain the change in the field.

- **Entry:** released.
- **Activities:** monitor; triage defects; respond to incidents; retire
  feature flags.
- **Exit:** n/a (continuous).
- **Artifact:** incident and defect records; see
  [Operations and incidents](operations-and-incidents.md).

## Rework

If verification or review shows that a requirement or the design was wrong, go
back to the phase that owns the mistake rather than patching around it in
code. Record the change in the plan's _Deviations_ section.
