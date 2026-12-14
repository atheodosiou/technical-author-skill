# Technical Author

**Your voice. Verified evidence. Better technical writing.**

<p align="center">
  <a href="https://atheodosiou.github.io/technical-author-skill/">
    <img src="docs/social-preview.png"
         alt="Technical Author — Agent-agnostic skill for technical writing, fact-checking, code review and publication readiness"
         width="1000" />
  </a>
</p>

[![Beta 0.7.2](https://img.shields.io/badge/status-beta%200.7.2-orange)](https://github.com/atheodosiou/technical-author-skill/releases/tag/v0.7.2)
[![Website](https://img.shields.io/badge/website-docs%20%26%20install-a63a22)](https://atheodosiou.github.io/technical-author-skill/)
[![Claude Directory](https://img.shields.io/badge/Claude-directory-d97757)](https://claude.ai/customize/plugins/id/4eea2af3-9e5e-4f65-8c56-22c214c11d12%40anthropic-plugin-directory)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-1c1b1f)](https://www.skills.sh/atheodosiou/technical-author-skill/technical-author)
[![Validation](https://github.com/atheodosiou/technical-author-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/atheodosiou/technical-author-skill/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

An agent-agnostic [Agent Skill](https://agentskills.io/specification) for engineers, tech leads, architects and developer advocates. It drafts technical articles in **your** voice, checks claims against primary sources, reviews code examples, and tells you plainly what it could not verify.

**Documentation and install guide: [atheodosiou.github.io/technical-author-skill](https://atheodosiou.github.io/technical-author-skill/)**

> **Early beta 0.7.2.** Listed on skills.sh and published in the Claude Directory (live since 2026-12-14). Claude Code has had preliminary manual testing; Codex and Cursor are not tested. Formal acceptance testing and cross-agent compatibility are not established. See [status and limitations](https://atheodosiou.github.io/technical-author-skill/docs/roadmap/).

## Install

Pick **one** method.

**skills.sh** (fetches from this repository, not pinned to the release):

```bash
npx skills add https://github.com/atheodosiou/technical-author-skill --skill technical-author
```

**Checksummed release ZIP:** download the [standalone skill ZIP](https://github.com/atheodosiou/technical-author-skill/releases/download/v0.7.2/technical-author-0.7.2-beta-skill.zip) and [SHA256SUMS](https://github.com/atheodosiou/technical-author-skill/releases/download/v0.7.2/SHA256SUMS), verify, and copy `technical-author/` into your agent's skill folder (for example `.claude/skills/technical-author`).

**Claude Directory** (published 2026-12-14; [open the listing](https://claude.ai/customize/plugins/id/4eea2af3-9e5e-4f65-8c56-22c214c11d12%40anthropic-plugin-directory); verified with a command-line install of v0.7.2):

```text
/plugin install technical-author@anthropic-plugin-directory
```

**Claude Code plugin from this repository's own catalog** (pinned to the tag):

```text
/plugin marketplace add atheodosiou/technical-author-skill#v0.7.2
/plugin install technical-author@technical-author-marketplace
```

Paths for Claude Code, Codex and Cursor, checksum commands, updating and removal: **[installation guide](https://atheodosiou.github.io/technical-author-skill/docs/installation/)**.

## Try it

```text
Use the technical-author skill in humanize mode.
Edit only this sentence:
"This pattern may reduce allocations in some workloads."
Preserve uncertainty and technical meaning.
```

Expected: a concise edit, if needed, that keeps the conditional claim. No invented measurements, no full audit.

## What it does

- **13 modes**, from `calibrate`, `write` and `humanize` to `fact-check`, `code-review`, `review` (with Devil's Advocate) and `publish-ready`. A narrow request stays narrow. [Modes →](https://atheodosiou.github.io/technical-author-skill/docs/modes/)
- **Your voice** from samples you authorize, as a private profile you approve. No fine-tuning, no invented experience. [Author voice →](https://atheodosiou.github.io/technical-author-skill/docs/author-voice/)
- **Evidence ledger** with a status for every material claim: `verified`, `partially-verified`, `unverified`, `contradicted`, `opinion`.
- **Code records** that separate `executed` from `static-only`, so a review is never reported as a passing test.
- **Publication gate**: `draft`, `conditional`, `blocked` or `ready-for-author-review`. It never publishes for you. [Verification & quality →](https://atheodosiou.github.io/technical-author-skill/docs/verification/)

See an [illustrative example of the output](https://atheodosiou.github.io/technical-author-skill/docs/example-output/).

## Documentation

| Website | Repository |
|---|---|
| [Overview](https://atheodosiou.github.io/technical-author-skill/docs/) · [Installation](https://atheodosiou.github.io/technical-author-skill/docs/installation/) · [Modes](https://atheodosiou.github.io/technical-author-skill/docs/modes/) · [Templates](https://atheodosiou.github.io/technical-author-skill/docs/templates/) | [Requirements](docs/REQUIREMENTS.md) · [Architecture](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) |
| [Editorial workflow](https://atheodosiou.github.io/technical-author-skill/docs/workflow/) · [Verification & quality](https://atheodosiou.github.io/technical-author-skill/docs/verification/) · [Example output](https://atheodosiou.github.io/technical-author-skill/docs/example-output/) | [Distribution](docs/DISTRIBUTION.md) · [Release controls](docs/RELEASE-GATE.md) · [Changelog](CHANGELOG.md) |
| [Validation & testing](https://atheodosiou.github.io/technical-author-skill/docs/testing/) · [Privacy & security](https://atheodosiou.github.io/technical-author-skill/docs/privacy/) · [Status & roadmap](https://atheodosiou.github.io/technical-author-skill/docs/roadmap/) | [Pilot results](docs/PILOT-RESULTS.md) · [Validation status](docs/VALIDATION-STATUS.md) · [Full reference README](README-REFERENCE.md) |

## Development

```text
skills/technical-author/   # the skill: SKILL.md, references/, assets/templates/
tools/  tests/  evals/     # optional Python validation, unit tests, evaluation fixtures
docs/                      # project documents
site/                      # the website (Astro); not part of the skill package
```

```bash
python tools/validation.py all
python -m unittest discover -s tests -v
cd site && npm ci && npm run dev
```

Python 3.10+ is only needed for the optional tools. More in [Project & contributing](https://atheodosiou.github.io/technical-author-skill/docs/project/).

## Privacy, feedback and license

Keep writing samples, profiles and drafts outside this repository and the installed skill. The skill never publishes automatically or silently changes your profile. See [privacy & security](https://atheodosiou.github.io/technical-author-skill/docs/privacy/) and the [security policy](SECURITY.md).

Report reproducible issues on [GitHub](https://github.com/atheodosiou/technical-author-skill/issues) with the skill commit, agent and model, a minimal synthetic prompt, and expected vs. actual behavior. Contributions: [CONTRIBUTING.md](CONTRIBUTING.md).

Created by [Anastasios Theodosiou](https://anastasios.theodosiou.me). Licensed under [MIT](LICENSE).
