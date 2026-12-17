<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Definition of Ready and Definition of Done

## Definition of Ready

Work may move from planning to building only when every item that applies to
its [change class](change-classification.md) is true. An agent that finds an
item unmet stops and asks rather than guessing.

### All classes (C1+)

- [ ] The problem is stated in one paragraph and the owner agrees with it.
- [ ] The change class is assigned, with a reason.
- [ ] Acceptance criteria exist and each one can be checked by a test or a
      recorded observation.
- [ ] Out-of-scope items are listed.
- [ ] Affected services are identified and their `Agents.md` files read.
- [ ] No open question would change the approach.

### C2 and C3 additionally

- [ ] A specification exists in `docs/specs/` (features) or the plan holds
      equivalent requirements (non-feature C2).
- [ ] Required ADR, design document or threat model is written and reviewed.
- [ ] Dependencies on other work are identified and unblocked.
- [ ] A rollback or disable strategy is described.
- [ ] The task owner has acknowledged the written plan.

## Definition of Done

A change is done only when every item that applies is true. "Code written" is
not done.

### All classes

- [ ] The change does what the acceptance criteria say, and nothing outside its
      stated scope.
- [ ] Licensing headers are present on new files and `reuse lint` passes.
- [ ] `make prettier-check` and `make indent-check` pass; language linters for
      touched code pass (`make lint-all` or the narrower target).
- [ ] No secrets, credentials or personal data were added.
- [ ] The pull request states the class, the tests run and their results.

### C1 additionally

- [ ] Tests cover the change and pass, run as required by
      [`test-verification-gate`](../../.github/skills/test-verification-gate/SKILL.md).
- [ ] User-facing documentation is updated as required by
      `.github/copilot-instructions.md` (Documentation Requirements).
- [ ] One approving review.

### C2 additionally

- [ ] Every acceptance criterion maps to a passing test or recorded
      observation in an [evidence record](templates/evidence.md).
- [ ] Functional tests for affected services pass on freshly built images.
- [ ] Contract changes are versioned or backward compatible, and documented.
- [ ] Migrations are tested forward and, where supported, backward.
- [ ] Rollback or disable strategy is documented.
- [ ] Release-notes entry drafted.
- [ ] Approval from a code owner.

### C3 additionally

- [ ] Threat model reviewed and its mitigations implemented or tracked.
- [ ] The security review skill
      ([`security`](../../.github/skills/security/SKILL.md)) was applied and its
      findings resolved.
- [ ] Negative and abuse-case tests exist (wrong role, missing token, malformed
      input, oversized payload, as relevant).
- [ ] Security scanners (CodeQL, Bandit, Trivy, Gitleaks, zizmor) are green or
      every finding is triaged with a recorded justification.
- [ ] Rollback was exercised, not just described.
- [ ] Two approvals, at least one from a code owner.

## Partial completion

When a criterion cannot be met (for example, hardware-in-the-loop is not
available), the work is **not done**. Record it as blocked in the evidence
record with: what is blocked, why, the exact command or step that will close
it, and who owns unblocking it. The existing Bluetooth evidence ledger
(`.github/evidence/bluetooth-positioning/`) is the reference example.
