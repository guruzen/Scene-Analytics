<!--
SPDX-FileCopyrightText: (C) 2026 Intel Corporation
SPDX-License-Identifier: Apache-2.0
-->

# Security and Supply Chain

Secure coding rules are already canonical in two places, and this page does
not repeat them:

- **Always-on defaults and the AI output trust model:**
  [`.github/copilot-instructions.md`](../../.github/copilot-instructions.md).
- **On-demand review guidance and its trigger list:**
  [`.github/skills/security/SKILL.md`](../../.github/skills/security/SKILL.md).

This page defines the security activities in each lifecycle phase and the
supply-chain rules.

## Security across the lifecycle

| Phase   | Activity                                                                    | Required for                             |
| ------- | --------------------------------------------------------------------------- | ---------------------------------------- |
| Define  | State security and privacy requirements in the spec                         | C2, C3                                   |
| Design  | [Threat model](templates/threat-model.md) per new or changed trust boundary | C3, and C2 when a trust boundary changes |
| Build   | Apply always-on defaults; load the security skill when its triggers apply   | All                                      |
| Verify  | Negative and abuse-case tests; scanners green or triaged                    | C3                                       |
| Review  | Security checklist in [Code review](code-review.md)                         | All                                      |
| Release | No open critical or high findings without an accepted risk record           | All releases                             |
| Operate | Vulnerability reports handled per [`SECURITY.md`](../../SECURITY.md)        | Continuous                               |

## Automated scanning in CI

| Concern                       | Workflow                                         |
| ----------------------------- | ------------------------------------------------ |
| Static analysis               | `codeql.yml`, `bandit.yml`                       |
| Secrets in code and history   | `gitleaks.yml`                                   |
| Container and dependency CVEs | `trivy.yml` (config in `.github/resources/sdl/`) |
| Malware                       | `clamav.yml`                                     |
| Workflow security             | `zizmor.yml`                                     |
| Container runtime hardening   | `docker-bench-security.yaml`                     |
| Repository posture            | `scorecard.yml`                                  |
| License compliance            | `license.yml` (REUSE)                            |

A finding is resolved by fixing it, or by a triage record (in the pull request
or the scanner's ignore file, such as `.github/resources/sdl/.trivyignore.yaml`)
that states why it does not apply, who accepted it and when it will be
revisited. Suppressing a finding is a C3 change.

## Dependencies

- Prefer a capability already present in the standard library,
  `scene_common` or an existing dependency over adding a new one.
- A new dependency must be actively maintained, from its official source, and
  under a license compatible with Apache-2.0. Record new third-party
  components in [`third-party-programs.txt`](../../third-party-programs.txt).
- Pin exact versions in `requirements-*.txt`, `package.json` and Dockerfiles.
- Routine upgrades arrive through Renovate (`.github/renovate.json5`) and
  Dependabot (`.github/dependabot.yml`); review them as C2 changes and read the
  upstream changelog for breaking or security-relevant changes.

## Container images

- Base images are pinned by version and, where the workflow supports it, by
  digest.
- Images run as a non-root user unless a recorded justification says why not.
- No secrets in `ARG`, `ENV` or image layers; secrets arrive at runtime
  (Compose secrets, Kubernetes secrets).
- Add only the packages the service needs; remove build tools from runtime
  stages.

## CI/CD workflows

- Third-party actions are pinned to a full commit SHA with a version comment,
  as the existing workflows do.
- Workflows request the least `permissions:` they need and set
  `persist-credentials: false` on checkout unless a later step must push.
- Workflow changes are C3 and must pass `zizmor` and `actionlint`.
