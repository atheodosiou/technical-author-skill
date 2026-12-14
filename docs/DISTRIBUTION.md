# Distribution — published GitHub beta

Specification review: **2026-11-30**; Claude installation commands reviewed
**2026-12-01**. The maintainer approved the limited
[0.7.3 GitHub beta pre-release](https://github.com/atheodosiou/technical-author-skill/releases/tag/v0.7.3),
now published with both ZIPs and checksums. No plugin was installed or directory
submission performed by this workflow. The maintainer later published a separate
Claude Directory bundle (see the channel checklist). The [release controls](RELEASE-GATE.md)
retain separate approval for further publication actions.

## One canonical skill

`skills/technical-author/` remains the only source of writing instructions,
references and templates. Distribution work leaves that entire tree unchanged.
The current version is **0.7.3**. It differs from **0.7.2** (tag `v0.7.2`, commit
`716dee40f018d6000078179299fa9b009beab3a6`) only in the reworded skill
`description`; the skill body is unchanged.

| File | Purpose |
|---|---|
| `plugin.json` | Portable Agent Plugins 1.0.0 identity and metadata; skills are discovered at `skills/`. |
| `.claude-plugin/plugin.json` | Claude Code adapter using the same identity, description, version, author, repository and license. |
| `.claude-plugin/marketplace.json` | Local catalog named `technical-author-marketplace`; its single `source: "./"` points to the repository root. |
| `LICENSE` | Maintainer-approved MIT license; included in both preview archives. |

The portable manifest intentionally has no client extensions, hooks, app
bindings, MCP servers, submission declarations or invented listing URLs. No
Codex compatibility overlay is needed for the portable layout. A Cursor-specific
adapter is deferred pending verification of its current requirements and runtime.

## Local checks and artifacts

From a reviewed checkout, with Python 3.10+ and no extra packages:

```sh
python tools/validation.py all
python tools/distribution.py validate
python -m unittest discover -s tests -v
python tools/package_skill.py
python -m zipfile -l dist/technical-author-preview.zip
python tools/distribution.py package
python -m zipfile -l dist/technical-author-plugin-preview.zip
python tools/uat.py validate
```

Each builder prints a SHA-256 digest, uses an explicit allowlist, fixes ZIP entry
timestamps and permissions, rejects links/reparse points in allowed paths and
refuses to overwrite an existing destination. Use `--output` with a fresh path
when repeating a build. Identical source bytes in the same Python/zlib environment
produce identical archives; line-ending or compression differences can change
digests across environments.

| Archive | Layout after extraction |
|---|---|
| `technical-author-preview.zip` | `technical-author/SKILL.md`, references, templates and `LICENSE`; for standalone folder installation. |
| `technical-author-plugin-preview.zip` | `technical-author/plugin.json`, `.claude-plugin/plugin.json`, `LICENSE`, and the canonical tree at `skills/technical-author/`. |

The marketplace catalog belongs to the repository and is excluded from the plugin
archive. Tooling, tests, evaluation records, documentation and unrelated files
are excluded from both archives. An allowlist cannot detect private information
placed inside an allowed file; inspect actual contents before sharing.

The published assets use the names `technical-author-0.7.3-beta-skill.zip` and
`technical-author-0.7.3-beta-plugin.zip`. They are the approved copies of these
preview builds. GitHub asset digests match the local approved files, including
`SHA256SUMS`; see [downloads and exact checksums](INSTALLATION.md#download-and-verify).

`tools/distribution.py validate` checks the deliberately narrow repository
profile: expected fields and types, matching metadata and skill version, MIT
heading, local skill structure/links, complete allowlisted files, and exactly one
local catalog source. Extra fields fail until deliberately reviewed and supported
in the profile. This is **not** a general Agent Plugins JSON Schema validator,
complete Agent Skills validator, host CLI validation, or marketplace acceptance
check. Unit tests inspect archive members and compare each packaged skill file
with the canonical source bytes. CI builds locally and has no publishing step.

For host discovery and behavioral checks, use [installation](INSTALLATION.md),
[testing](TESTING.md) and [UAT](UAT.md). None is implied by a successful ZIP build.

## Channel checklist

| Channel | Prepared here | Still required before public distribution |
|---|---|---|
| GitHub | 0.7.3 beta published with two ZIPs, MIT, checksums and scoped notes; asset digests verified | Separate approval for later releases or stable claims. |
| Claude Code custom marketplace | Local manifest and root-relative catalog | Installed CLI validation and isolated install/discovery/behavior tests; authorization before remote marketplace promotion. |
| Codex standalone / portable plugin | Canonical folder and portable manifest | Recorded host/version-specific discovery and behavior evidence; no install performed. |
| Cursor | Canonical skill retained | Current client format and runtime verification; no Cursor adapter, submission or compatibility claim. |
| skills.sh | Listed at [skills.sh/atheodosiou/technical-author-skill/technical-author](https://www.skills.sh/atheodosiou/technical-author-skill/technical-author) from the existing `skills/technical-author/SKILL.md` layout (checked 2026-12-01); install command documented in [installation](INSTALLATION.md#install-with-skillssh) | Recorded CLI install and discovery test per host. The CLI installs from the repository, not the checksummed release assets. Its documentation describes installation telemetry driving rankings. |
| Claude Directory | **Published** on 2026-12-14 from the separate `directory/claude-0.7.2` bundle branch (unchanged 0.7.2 skill, icon, privacy notice and README; commit c16bcc0). Auto-publish is on, so a passing commit to that branch can go live without review | Directory text policy rejected web addresses, install steps and commands in bundle files, and URLs hidden in image metadata (for example in `icon.png`); keep the bundle free of them. Keep the bundle branch, which is the published source. |
| OpenAI or Cursor public directories | Requirements research only | Separate approval and current submission checks; no submission performed or acceptance claimed. |

### Deferred submission decisions

- Confirm the intended publisher identity and any required verification in the
  chosen portal; a Git author name is not verified directory identity.
- Approve actual listing copy, supported countries, commerce declarations and
  release notes for that destination.
- Approve and verify icons and any other required assets. The existing social
  preview is not assumed to be a valid directory icon.
- Confirm actual data practices and approve applicable privacy policy and terms;
  publish and inspect real URLs where required. MIT is a source license and does
  not fill directory privacy-policy or terms-of-service URL fields. No such
  policies or legal attestations are drafted by this PR.
- For OpenAI, the current guide distinguishes skills-only packages from MCP
  plugins: its example says to omit `review` and MCP configuration for skills-only
  packages. The five positive/three negative MCP cases, recording and credentials
  are not treated as mandatory for this instruction-only bundle. Required skill
  scans, listing checks and publisher attestations still need portal verification.

No assertion is made about host data collection, retention, privacy compliance,
marketplace eligibility or legal sufficiency. Use synthetic fixtures for public
reports and keep private author material outside the repository.

## Official sources and verification limits

These are references, not automated checks or evidence of installed behavior.
Recheck them before changing formats or requesting publication.

| Source | What was verified on 2026-11-30 |
|---|---|
| [Agent Skills specification](https://agentskills.io/specification) | Required `SKILL.md` name/description and optional references/assets. Canonical frontmatter remains unchanged. |
| [Agent Plugins 1.0.0 specification](https://agent-plugins.org/specification) and [manifest schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json) | Root manifest, closed core metadata fields, fixed `skills/` discovery and contained paths. |
| [Claude manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference) | `.claude-plugin/plugin.json`, metadata and default skill layout; host validation uses `claude plugin validate`. |
| [Claude marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference) | Required name/owner/plugins and `./` source relative to marketplace root, not `.claude-plugin/`. |
| [OpenAI package guide](https://developers.openai.com/plugins/build/plugins.md) | Portable root manifest and fixed skill discovery; Codex overlay is optional. |
| [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission.md) | Skills-only packaging differs from MCP review; upload, submission and publication are distinct steps. |
| [Codex local skills](https://developers.openai.com/codex/skills.md) | Repository `.agents/skills` and user skill discovery paths. |
| [Cursor official plugin repository](https://github.com/cursor/plugins/blob/main/README.md) | Cursor's repository uses `.cursor-plugin/plugin.json`. The [plugin reference](https://cursor.com/docs/reference/plugins) redirected to an inaccessible documentation destination during this review; no new adapter is inferred from that failure. |
| [skills.sh documentation](https://skills.sh/docs) and [FAQ](https://skills.sh/docs/faq) | GitHub-based CLI installation and telemetry-driven directory ranking. The skill is now listed there; the CLI was not executed in this repository's checks. |

## Review for subsequent distribution changes

- [ ] Review metadata, MIT notice and contribution guidance.
- [ ] Confirm the canonical skill tree is unchanged in the PR diff.
- [ ] Review CI and inspect both archives and their digests.
- [ ] Preserve formal UAT and cross-agent evidence gaps and the limitations in the [completed pilot](PILOT-RESULTS.md); do not reopen the pilot.
- [ ] Keep approval scoped: the published GitHub beta is approved; further publication requires separate explicit authorization.
