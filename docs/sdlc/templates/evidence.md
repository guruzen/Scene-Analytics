<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

<!--
Evidence record template. Copy to .github/evidence/<program>/<PREFIX>-<NN>-<slug>.md
and add a row to that program's README ledger. Record only what was observed.
See docs/sdlc/traceability-and-evidence.md.
-->

# <PREFIX>-<NN> Evidence — <Title>

## Status

**IN PROGRESS** <!-- PLANNED | IN PROGRESS | COMPLETE | BLOCKED -->

<!-- One line explaining any status other than COMPLETE. -->

- **Spec:** `docs/specs/<program>/<PREFIX>-<NN>-<slug>.md`
- **Plan:** `.github/plans/<slug>.md`
- **Change class:** <C2 | C3>

## Traceability matrix

| Acceptance criterion | Proven by (test / observation) | Result | Link |
| -------------------- | ------------------------------ | ------ | ---- |
| `<PREFIX>-<NN>-AC1`  |                                |        |      |

## Commands run

```bash
# exact command
```

Result: <e.g. 42 passed, 0 failed>

## Implementation commits

- `<short-sha>` — <one-line description>

## Non-functional results

<!-- Benchmarks, soak, accuracy, with the hardware and dataset used. Delete if none. -->

## Security

<!-- C3: threat-model mitigations verified; scanner results and triage. -->

## Rollback

<!-- C3: how rollback was exercised and what happened. -->

## Blockers

| Criterion | What is blocked | Why | Step that closes it | Owner |
| --------- | --------------- | --- | ------------------- | ----- |
|           |                 |     |                     |       |

## Deviations

<!-- Differences from spec or plan, and who approved them. -->

-
