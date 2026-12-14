---
title: Status & roadmap
description: Milestones, the Real Author Pilot findings and the limitations of the current beta.
order: 9
section: Project
---

Technical Author is an early beta. The skill is designed for portability, but no host runtime compatibility is certified.

## Distribution

| Channel | Status |
|---|---|
| GitHub release | 0.7.3 beta pre-release published with standalone and plugin ZIPs and `SHA256SUMS`. |
| skills.sh | [Listed](https://www.skills.sh/atheodosiou/technical-author-skill/technical-author); installs from the repository. |
| Claude Code custom catalog | Hosted in this repository; not an official directory. |
| Claude Directory | **Published** on 2026-12-14 (v0.7.2; v0.7.3 with a reworded description) from a separate bundle branch. Passing the directory checks is not a claim of formal validation. |
| OpenAI, Cursor and other directories | Not submitted. |

## Milestones

| Milestone | Status |
|---|---|
| M0–M5: Foundation and editorial capabilities | Implemented as instructions |
| M6: Evaluation tooling | Implemented; preliminary behavioral reviews performed |
| M7: Local distribution | Implemented; preliminary Claude Code installation reported |
| M7.1: User acceptance testing | Initial responses reviewed; acceptance gate pending |
| M7.2–M7.3a: Hardening and regression | Preview 0.7.2; preliminary reviews complete, formal UAT pending |
| M7.4: Real Author Pilot | Completed with findings; closed by maintainer |
| M7.5: Cross-agent testing | Pending |
| M8: Stable release | On hold pending tests and explicit approval |

## Real Author Pilot

The pilot compared three versions of the same article from one author.

| Condition | Provisional judgment |
|---|---:|
| Without skill | 54.2 / 100 |
| With skill | 69.4 / 100 |
| With skill and author profile | 75.0 / 100 |

These are qualitative judgments with 90% rubric coverage. They are **not** a statistically validated benchmark, a percentage of voice match or a general effect size. The author preferred the personalized article in this experiment.

The supplied execution report described 4/4 compiled Angular examples, 31/31 passing test assertions and 4/4 mutation checks in a mocked harness. Some passing assertions confirm defects, including an observed client-side autosave race across component recreation. The article's own publication gate remained `conditional`. Raw logs were not independently inspected.

| Capability | Maintainer's qualitative assessment |
|---|---|
| Technical writing and research workflow | Validated qualitatively in this pilot |
| Fact-checking and citation integrity | Validated with limitations |
| Code validation | Execution demonstrated according to the supplied report |
| Voice calibration | Demonstrated; independent blind holdout validation incomplete |
| Personalized writing | Preferred by the author in this experiment |
| Editorial feedback loop | Validated with findings |
| Publication readiness gates | Demonstrated; conditional article status retained |
| Privacy and scope enforcement | Partial, with known findings |
| Cross-agent compatibility | Not formally validated |

## Limitations

- External verification depends on the agent's actual research capabilities.
- Executed code checks depend on available tools, dependencies and authorization.
- Optional validators are not complete Markdown/YAML parsers or semantic judges.
- Behavioral fixtures require real responses and human review.
- Codex, Cursor and other hosts have not been tested.

Read the full [pilot results](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/docs/PILOT-RESULTS.md), [roadmap](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/docs/ROADMAP.md) and [release controls](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/docs/RELEASE-GATE.md).

## Contributing

Focused changes and synthetic bug reports are welcome. See the [contribution guide](https://github.com/atheodosiou/technical-author-skill/blob/{{tag}}/CONTRIBUTING.md). Licensed under MIT.
