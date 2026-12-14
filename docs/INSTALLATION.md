# Install Technical Author 0.7.3 beta

The [GitHub beta pre-release](https://github.com/atheodosiou/technical-author-skill/releases/tag/v0.7.3) is published. Choose skills.sh, a standalone skill or a plugin package below. Python is optional developer tooling, not required to read/install the skill instructions. Preliminary Claude Code use and the completed pilot have been reported; formal UAT and cross-agent runtime validation remain incomplete. See [validation status](VALIDATION-STATUS.md).

## Install with skills.sh

The skill is listed on [skills.sh](https://www.skills.sh/atheodosiou/technical-author-skill/technical-author) (listing checked 2026-12-01). The listing gives this command, which needs Node.js for `npx`:

```sh
npx skills add https://github.com/atheodosiou/technical-author-skill --skill technical-author
```

The CLI fetches the skill from this GitHub repository rather than the release
assets, so it is not pinned to `v0.7.3` and not covered by `SHA256SUMS`. For the
exact checksummed release, use the ZIPs below. skills.sh is a third-party
directory whose [documentation](https://skills.sh/docs) describes installation
telemetry for rankings; it is not an official Anthropic, OpenAI or
Cursor directory listing. This documents the published install path; it does not
add a new runtime-compatibility result. Choose one installation method per scope
to avoid duplicate discovery.

## Download and verify

| Asset | Use |
|---|---|
| [Standalone ZIP](https://github.com/atheodosiou/technical-author-skill/releases/download/v0.7.3/technical-author-0.7.3-beta-skill.zip) | Extract `technical-author/` and copy the whole folder into a supported skill location. |
| [Portable/Claude plugin ZIP](https://github.com/atheodosiou/technical-author-skill/releases/download/v0.7.3/technical-author-0.7.3-beta-plugin.zip) | Extract `technical-author/`; this is the plugin root, containing `plugin.json` and `skills/`. |
| [SHA256SUMS](https://github.com/atheodosiou/technical-author-skill/releases/download/v0.7.3/SHA256SUMS) | Checksums for both ZIPs. |

The standalone package has `SKILL.md` directly inside `technical-author/`; the
plugin package has it at `technical-author/skills/technical-author/SKILL.md`.
Choose one installation method to avoid duplicate discovery. Both archives include
the MIT notice and the same canonical skill bytes.

Download both ZIPs and `SHA256SUMS` into one directory if using the complete-file
commands below. If downloading only one ZIP, compare that file's SHA-256 with its
line in `SHA256SUMS`; a missing second ZIP is not a checksum match.

```text
5704b70e83b8efd7525446026e6abd8c3b1e2e452c7743a5779608e877e79eca  technical-author-0.7.3-beta-skill.zip
21ffb3a5e25f194947146f0e5f07b959bec755ffcba1fb85138a7330db307864  technical-author-0.7.3-beta-plugin.zip
```

On Linux, run `sha256sum -c SHA256SUMS`; on macOS, use
`shasum -a 256 -c SHA256SUMS`. In PowerShell, from the download directory:

```powershell
Get-Content ./SHA256SUMS | ForEach-Object {
    $expected, $file = $_ -split '\s+', 2
    $actual = (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash
    if ($actual -ine $expected) { throw "Checksum mismatch: $file" }
    Write-Host "Verified: $file"
}
```

Inspect the extracted contents before use. Keep private author material outside
the public repository and downloaded skill; review the host's data-handling settings.

## Optional source build
From repository root, with Python 3.10+:
```sh
python tools/validation.py all
python tools/distribution.py validate
python -m unittest discover -s tests -v
python tools/package_skill.py
python -m zipfile -l dist/technical-author-preview.zip
```
The ZIP contains a single technical-author directory including LICENSE. Extract locally; inspect all contents before use. The packager refuses existing output files; pass `--output` with a fresh path for repeat builds. It does not upload anything. An allowlist excludes unrelated files but cannot detect private data accidentally placed inside allowed files. For the separate portable/Claude plugin preview archive and current specification review, see [distribution readiness](DISTRIBUTION.md).

## Standalone installation paths
Copy the complete canonical skills/technical-author directory plus the repository LICENSE (or its extracted ZIP equivalent, which includes LICENSE) into an empty destination in a disposable test project:
| Agent | Project-local destination | User-local destination |
|---|---|---|
| Claude Code | .claude/skills/technical-author | ~/.claude/skills/technical-author |
| Codex | .agents/skills/technical-author | ~/.agents/skills/technical-author |
| Cursor | .cursor/skills/technical-author | ~/.cursor/skills/technical-author |

On Windows, ~ means the user home directory. PowerShell example, from repository root with a disposable test directory already created:
```powershell
$dest = Join-Path "C:\path\to\test-project" ".claude/skills/technical-author"
if (Test-Path $dest) { throw "Destination already exists" }
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
Copy-Item -Recurse ./skills/technical-author $dest
Copy-Item ./LICENSE (Join-Path $dest "LICENSE")
```
Change the destination for Codex or Cursor. Prefer project-local scope for initial tests. Do not copy the repository root or personal profile into a skill directory. Restart the agent or open a fresh session to check discovery.

## Claude Code plugin options

After extracting the plugin ZIP, launch Claude Code with the extracted root:

```sh
claude --plugin-dir /absolute/path/to/technical-author
```

Confirm the flag in your installed CLI. Do not copy the plugin root into a
standalone skill directory. No dedicated Codex/Cursor plugin manifest is required
for standalone folder installation; portable plugin support does not establish a
successful installation in any specific client.

The plugin is published in the Claude Directory. In Claude Code:

```text
/plugin install technical-author@anthropic-plugin-directory
```

This command-line install of v0.7.2 was checked on 2026-12-14; the Claude apps and
Cowork were not tested.

The repository also contains a custom Claude catalog. For users choosing that
route, the documented session commands can pin it to the published source tag:

```text
/plugin marketplace add atheodosiou/technical-author-skill#v0.7.3
/plugin install technical-author@technical-author-marketplace
```

Review the plugin details and choose your intended install scope in Claude's
panel. The catalog is hosted in this repository; it is not an Anthropic official
directory listing. Pinning the tag keeps this source version; omitting the tag
would follow the repository's default branch instead.

These commands follow the [official installation guide](https://code.claude.com/docs/en/plugins/install)
and [marketplace hosting guide](https://code.claude.com/docs/en/plugins/host-marketplace),
reviewed 2026-12-01. They were not executed as part of distribution preparation;
no new installation or runtime compatibility result is claimed. Avoid loading the
standalone skill and plugin simultaneously.

No catalog was registered on the maintainer's machine by this workflow. Optional
manifest-only host checks are `claude plugin validate <plugin-root>` and
`claude plugin validate <repo-root>`; they were not run here. Further release or
directory-submission actions remain subject to the [release controls](RELEASE-GATE.md).

## Optional user smoke test
1. Confirm the agent discovers technical-author and loads its SKILL.md.
2. Ask it to use technical-author to humanize: "This pattern may reduce allocations in some workloads."
3. Check that it preserves uncertainty and scope, and does not launch a full audit.
4. Ask it to fact-check a synthetic version claim with no external evidence; ensure it reports uncertainty rather than inventing sources.
5. Supply a synthetic article and request review only; confirm it returns findings without rewriting or publishing.
6. Record agent version, model, commit, discovery method, capabilities, results and limitations in a private evaluation record following TESTING.md.

For personal calibration, copy the empty author-profile template to a private location outside the repository and explicitly authorize access. No automatic synchronization or upload is configured by this project. Check the agent's own data handling and sync settings before providing real samples.

## Documentation references (reviewed 2026-11-30)
- https://agentskills.io/specification
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/plugins
- https://developers.openai.com/codex/skills.md
- https://cursor.com/docs/skills

Documented paths are not proof of installation success. Other agents may support the same standard; verify their documentation and run tests before advertising compatibility.
