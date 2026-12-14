---
title: Installation
description: Install the beta with skills.sh, as a checksummed standalone skill, or as a Claude Code plugin.
order: 2
section: Start
---

Choose **one** method: skills.sh, a standalone skill or a plugin package. Loading both at the same time causes duplicate discovery. Python is optional developer tooling and is not required to install or read the skill.

## Install with skills.sh

The skill is listed on [skills.sh](https://www.skills.sh/atheodosiou/technical-author-skill/technical-author). The listing gives this command, which needs Node.js for `npx`:

```bash
npx skills add https://github.com/atheodosiou/technical-author-skill --skill technical-author
```

- The CLI fetches the skill from the GitHub repository, not from the {{tag}} release ZIP, so it is **not** pinned to the release tag or covered by `SHA256SUMS`. Use the standalone ZIP below for the exact checksummed release.
- skills.sh is a third-party directory. Its [documentation](https://skills.sh/docs) describes installation telemetry used for rankings. It is not an official Anthropic, OpenAI or Cursor directory listing.
- This is a documented install path, not a new runtime-compatibility result.

## Requirements

- An agent that supports the Agent Skills format or can read the complete skill instructions and relative references.
- A downloaded beta ZIP, or Git for a source checkout.
- Python 3.10+ only for optional validation, packaging and evaluation tools.
- Research and execution capabilities if you want external fact-checking or executed code validation.

## Download and verify

| Asset | Use |
|---|---|
| [Standalone ZIP](https://github.com/atheodosiou/technical-author-skill/releases/download/{{tag}}/technical-author-{{version}}-beta-skill.zip) | Extract `technical-author/` and copy the whole folder into a supported skill location. |
| [Portable/Claude plugin ZIP](https://github.com/atheodosiou/technical-author-skill/releases/download/{{tag}}/technical-author-{{version}}-beta-plugin.zip) | Extract `technical-author/`; this is the plugin root, containing `plugin.json` and `skills/`. |
| [SHA256SUMS](https://github.com/atheodosiou/technical-author-skill/releases/download/{{tag}}/SHA256SUMS) | Checksums for both ZIPs. |

The standalone package has `SKILL.md` directly inside `technical-author/`. The plugin package has it at `technical-author/skills/technical-author/SKILL.md`. Both archives include the MIT notice and the same canonical skill bytes.

```text
5704b70e83b8efd7525446026e6abd8c3b1e2e452c7743a5779608e877e79eca  technical-author-0.7.3-beta-skill.zip
21ffb3a5e25f194947146f0e5f07b959bec755ffcba1fb85138a7330db307864  technical-author-0.7.3-beta-plugin.zip
```

Download both ZIPs and `SHA256SUMS` into one directory to use the commands below. If you download only one ZIP, compare that file's SHA-256 with its line in `SHA256SUMS`.

```bash
# Linux
sha256sum -c SHA256SUMS
# macOS
shasum -a 256 -c SHA256SUMS
```

```powershell
# Windows PowerShell, from the download directory
Get-Content ./SHA256SUMS | ForEach-Object {
    $expected, $file = $_ -split '\s+', 2
    $actual = (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash
    if ($actual -ine $expected) { throw "Checksum mismatch: $file" }
    Write-Host "Verified: $file"
}
```

Inspect the extracted contents before use.

## Standalone skill

Copy the complete folder into an **empty** destination. From a source checkout, copy the entire `skills/technical-author/` directory plus the repository `LICENSE`, not just `SKILL.md`.

| Agent | Project-local path | User-local path | Runtime status |
|---|---|---|---|
| Claude Code | `.claude/skills/technical-author` | `~/.claude/skills/technical-author` | Preliminary manual testing; formal acceptance pending |
| OpenAI Codex | `.agents/skills/technical-author` | `~/.agents/skills/technical-author` | Not tested |
| Cursor | `.cursor/skills/technical-author` | `~/.cursor/skills/technical-author` | Not tested |

Paths are relative to the intended project or your user home directory (on Windows, `~` is the user home). Prefer project-local scope and a disposable project for initial tests. Host versions and discovery rules may vary.

### macOS / Linux

```bash
target="/path/to/test-project/.claude/skills/technical-author"
if [ -e "$target" ] || [ -L "$target" ]; then
  echo "Destination already exists; inspect it first."
else
  mkdir -p "$(dirname "$target")" &&
    cp -R skills/technical-author "$target" &&
    cp LICENSE "$target/LICENSE"
fi
```

### Windows PowerShell

```powershell
$dest = Join-Path "C:\path\to\test-project" ".claude\skills\technical-author"
if (Test-Path $dest) { throw "Destination already exists" }
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
Copy-Item -Recurse ./skills/technical-author $dest
Copy-Item ./LICENSE (Join-Path $dest "LICENSE")
```

For Codex or Cursor, change the destination. Open a new agent session and check that the skill is discovered. Ask for `technical-author` explicitly in your prompt, or use the host's skill invocation UI if it has one.

## Claude Code plugin

After extracting the plugin ZIP, launch Claude Code with the extracted root:

```bash
claude --plugin-dir /absolute/path/to/technical-author
```

The plugin is published in the Claude Directory. In Claude Code, install it with:

```text
/plugin install technical-author@anthropic-plugin-directory
```

This command-line install of v0.7.2 was checked on 2026-12-14; availability in the Claude apps and Cowork was not tested. Alternatively, use the custom catalog hosted in the repository, pinned to the release tag:

```text
/plugin marketplace add atheodosiou/technical-author-skill#{{tag}}
/plugin install technical-author@technical-author-marketplace
```

This catalog is hosted in the project repository; it is separate from the Claude Directory listing above. Pinning the tag keeps this source version; omitting it follows the default branch. These commands follow the official [plugin installation](https://code.claude.com/docs/en/plugins/install) and [marketplace hosting](https://code.claude.com/docs/en/plugins/host-marketplace) guides. They are documented paths, not a runtime compatibility result.

## From source

```bash
git clone --branch {{tag}} https://github.com/atheodosiou/technical-author-skill.git
cd technical-author-skill
```

To build a local ZIP (optional, Python 3.10+):

```bash
python tools/validation.py all
python tools/distribution.py validate
python -m unittest discover -s tests -v
python tools/package_skill.py
python -m zipfile -l dist/technical-author-preview.zip
```

The archive contains a single `technical-author/` directory, including `LICENSE`; extract and inspect it before copying it into a skill folder. The packager uses an explicit allowlist, refuses to overwrite an existing archive (pass a new `--output` path to build another) and prints a SHA-256 checksum. It does not publish or upload anything.

## Smoke test

1. Confirm the agent discovers `technical-author` and loads its `SKILL.md`.
2. Ask it to humanize: *"This pattern may reduce allocations in some workloads."*
3. Check that it preserves uncertainty and scope, and does not launch a full audit.
4. Ask it to fact-check a synthetic version claim with no external evidence; it should report uncertainty rather than invent sources.
5. Supply a synthetic article and request review only; it should return findings without rewriting or publishing.

## Updating and removing

Review incoming changes before updating and record the tested commit with `git rev-parse HEAD`. Replace only the installed skill directory after backing up the previous version, and keep your private author profile separate. To uninstall, remove only the installed copy and start a fresh session. Do not delete the source repository or your private profile.
