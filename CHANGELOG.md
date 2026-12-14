# Changelog

This records the published beta and earlier development checkpoints. Earlier
checkpoint headings do not imply historical public releases or tags.

## Unreleased
- Native `claude plugin eval` cases in `evals/native/` with first recorded results (see `evals/README.md`).

## 0.7.3 Beta — 2026-12-14
- Skill `description` reworded so review and editing requests (fact-check, citations, code review, humanize, voice, devil's advocate, publication readiness) load the skill without naming it. In a local check on 13 requests, in-scope loading rose from 9 of 30 to 19 of 20 runs; out-of-scope stayed at 0 (small sample). The skill body is unchanged from 0.7.2.
- Same version published in the Claude Directory bundle (`directory/claude-0.7.2` branch, version 0.7.3).
- GitHub pre-release with standalone and plugin ZIPs and `SHA256SUMS`.

### Unreleased, carried over
- Project website and documentation at https://atheodosiou.github.io/technical-author-skill/.
- Listed on skills.sh; installation command documented.
- Published in the Claude Directory on 2026-12-14 from the `directory/claude-0.7.2` bundle (v0.7.2, commit c16bcc0).
- Short README pointing to the website; the previous long-form README is kept as `README-REFERENCE.md`.
- Public download, checksum and installation documentation for the published beta.
- Formal UAT and cross-agent evidence remain incomplete; no repeat pilot campaign
  is introduced. Stable/further publication requires separate maintainer approval.

## 0.7.2 Beta — 2026-12-01

- [GitHub pre-release](https://github.com/atheodosiou/technical-author-skill/releases/tag/v0.7.2)
  published after explicit maintainer approval, with standalone/plugin ZIPs and SHA256SUMS.
- Canonical skill unchanged by distribution; MIT notice included in both archives.
- Portable plugin manifest, local Claude catalog, contribution guidance and offline
  distribution/package checks are included in the released source.
- M7.4 closed as Completed with findings; qualitative comparison, reported execution
  and evidence limits disclosed. No private pilot tests were repeated for publication.
- Reference pilot protocol and empty private worksheets remain available for future use.

## 0.7.2 — Focused hardening
- Require scoped bundled reference loading and distinguish reading instructions from modifying files or browsing.
- Preserve historical attribution without asserting historical truth or current release status without evidence.
- Audit final prose and reviewer-introduced factual premises; reconcile unresolved material claims with the readiness gate.
- Clarify optional metadata applicability, scoring, and measurement limitations.
- Add four broader synthetic regression fixtures and strengthen affected targeted acceptance criteria.

## 0.7.1 — UAT hardening
- Standardize claim and readiness status vocabulary and precedence.
- Distinguish predicted code behavior from observed execution.
- Improve author calibration, feedback provenance, confidence and holdout limitations.
- Require structured full-workflow reports, evidence limitations, assessed score and coverage.
- Require unique session and isolation evidence for formal targeted acceptance.

## 0.7.0 — Development preview
- Canonical technical-author skill with scoped modes, voice calibration, writing, humanization, research, verification and editorial review.
- Local installation, packaging, structural validation, evaluation tools and CI.
- Initial targeted synthetic evaluation protocol.

See [validation status](docs/VALIDATION-STATUS.md) for what has actually been checked and [release gate](docs/RELEASE-GATE.md) for outstanding requirements.
