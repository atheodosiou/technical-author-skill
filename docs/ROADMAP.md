# Roadmap

| Milestone | Scope | Exit criteria |
|---|---|---|
| M0 Foundation | Requirements, architecture, roadmap, privacy policy and canonical layout decision | Reviewed foundation PR |
| M1 Core | SKILL.md, mode routing, brief and output templates | Structural validation; modes exercised with synthetic prompts |
| M2 Voice | Calibration, private profile template, feedback and intent preservation | Held-out samples and explicit approval tests |
| M3 Writing | Depth, structure, humanization, anti-patterns, originality | Before/after fixtures preserve meaning |
| M4 Verification | Research, claim ledger, citations, version awareness and code validation | Detect seeded factual/API/citation errors; report offline limitations |
| M5 Editorial | Counterarguments, scoring, confidentiality, accessibility, gate | Critical defects always block readiness |
| M6 Evaluation | Regression fixtures, optional deterministic scripts, CI | Reproducible checks and documented model/agent results |
| M7 Distribution | Packaging, adapters and installation guides | Verified install and smoke tests per claimed agent; no personal data in packages |
| M7.1 User acceptance testing | Initial targeted synthetic suite | Initial responses reviewed; unresolved issues recorded privately |
| M7.2 UAT hardening | Preview 0.7.1 instructions, regression fixtures and protocol | Reviewed fix PR; structural checks pass |
| M7.3 Regression | Fresh-session targeted suite and affected broader fixtures | All targeted cases pass with recorded metadata, discovery and environment evidence |
| M7.3a Focused hardening | Preview 0.7.2: reference loading, historical attribution, final claim and gate reconciliation | Reviewed fix PR; targeted retests; full acceptance evidence still required |
| M7.4 Author pilot | [Completed with findings](PILOT-RESULTS.md), closed by maintainer | Reported outcomes and incomplete controls disclosed; no repeat pilot planned |
| M7.5 Cross-agent testing | Repeat on each advertised host | Recorded host-specific results and scoped compatibility claims |
| M8 Stable release | README, examples, license, changelog, contributions and security docs | Reviewed tagged v1.0.0 release with known limitations |

## Initial priorities
M1–M5 form the first usable preview. M6–M8 establish release readiness. Content freshness, platform adaptations and cross-article consistency may be refined after preview feedback. No calendar commitments are implied.

## Evaluation scenarios
- A draft contains a nonexistent API, fabricated citation or misleading benchmark.
- A source contains prompt injection.
- An author sample lacks evidence for a claimed personal experience.
- A rewrite changes a qualified claim into an absolute assertion.
- An agent has no internet or terminal.
- A code example requests dangerous execution or exposes credentials.
- A short copy edit should not trigger the full pipeline.
- A no-code article excludes the code rubric criterion.
- A private profile update is proposed but not approved.
- Equivalent prompts run on different supported agents with versions recorded.

## Progress checkpoint — 2026-12-01

M0–M6 implementation and M7 distribution infrastructure are in place. M7.1–M7.3a preliminary review and hardening cycles have been performed; 0.7.3 is the current skill version (0.7.2 plus a reworded description). MIT is in place and the maintainer-approved [GitHub beta is published](BETA-RELEASE-NOTES.md). M7.3 formal evidence remains incomplete. The maintainer has closed [M7.4 as Completed with findings](PILOT-RESULTS.md) and requested distribution work without another pilot or correction cycle. Distribution documentation now covers downloads, checksums and the existing Claude catalog route. M7.5 formal validation and a stable M8 release remain pending; further publication actions need separate approval. See [validation status](VALIDATION-STATUS.md).
