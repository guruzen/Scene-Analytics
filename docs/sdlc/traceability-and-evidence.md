<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Traceability and Evidence

Traceability lets anyone answer, for any requirement: _where is it
implemented, how is it tested, and what proves it works?_ It is required for
C2 and C3 changes.

## The chain

```
Requirement / acceptance criterion   docs/specs/<program>/<ID>.md       BT-10-AC2
        │
        ▼
Plan step                            .github/plans/<slug>.md            Step 3 → BT-10-AC2
        │
        ▼
Commit(s)                            git log                            "BT-10: ... (BT-10-AC2)"
        │
        ▼
Test(s)                              tests/...                          "Covers BT-10-AC2"
        │
        ▼
Evidence                             .github/evidence/<program>/<ID>.md CI run, command, result
```

## Evidence records

An evidence record, started from [the template](templates/evidence.md), lives
at `.github/evidence/<program>/<ID>-<slug>.md`. Each program keeps a README
ledger listing every iteration and its status, as
`.github/evidence/bluetooth-positioning/README.md` does.

An evidence record contains:

- **Status:** `PLANNED`, `IN PROGRESS`, `COMPLETE` or `BLOCKED`, with a
  one-line reason for anything but `COMPLETE`.
- **Traceability matrix:** one row per acceptance criterion with the test or
  observation that proves it, the result, and a link to the CI run or
  artifact.
- **Commands run:** exact commands and their summary results.
- **Implementation commits:** short SHAs with one-line descriptions.
- **Blockers:** for each unmet criterion, what is blocked, why, the exact step
  that will close it and its owner.
- **Deviations:** differences from the spec or plan, and their approval.

## Rules

- Evidence is factual. Record what was run and what happened, including
  failures. Never record a result that was not observed.
- Prefer links to CI runs and committed artifacts over pasted output; when
  pasting, trim to the relevant lines and redact secrets, hosts and personal
  data.
- Screenshots go in the program's evidence folder, are referenced by relative
  path, and use synthetic data.
- A spec moves to `COMPLETE` only when its evidence record is `COMPLETE`.
