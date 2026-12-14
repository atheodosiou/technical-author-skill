# Release controls

## Approved and published: 0.7.2 GitHub beta

The maintainer explicitly approved merging [PR #16](https://github.com/atheodosiou/technical-author-skill/pull/16)
and publishing **0.7.2 as a GitHub beta pre-release** with the disclosed findings.
That limited approval is recorded in the
[merge commit](https://github.com/atheodosiou/technical-author-skill/commit/716dee40f018d6000078179299fa9b009beab3a6).

The [release](https://github.com/atheodosiou/technical-author-skill/releases/tag/v0.7.2)
was published on **2026-12-01 (Europe/Athens)**. Tag `v0.7.2` points to commit
`716dee40f018d6000078179299fa9b009beab3a6`; canonical skill subtree
`92e7676e9fceb7adf784239239636290cf79f9c4` is unchanged. The two ZIPs and
`SHA256SUMS` are uploaded. GitHub's SHA-256 digests for all three assets match
the approved local artifacts. See [download and checksum instructions](INSTALLATION.md).

This publication does not turn the [completed pilot's limitations](PILOT-RESULTS.md)
into passed checks. Formal targeted UAT and cross-agent runtime compatibility
remain unestablished. The pilot is closed with findings; no new pilot or article
correction cycle is requested by this publication record.

## Approved and published: 0.7.3 GitHub beta

On **2026-12-14** the maintainer explicitly approved a full 0.7.3 release (tag,
GitHub pre-release, standalone and plugin ZIPs, `SHA256SUMS`). 0.7.3 differs from
0.7.2 only in the reworded skill `description`; the skill body is unchanged. The
release carries the same limitations as 0.7.2: formal targeted UAT and cross-agent
runtime compatibility remain unestablished.

## Claude Directory: published

The plugin was published in the Claude Directory on **2026-12-14** from the separate
`directory/claude-0.7.2` bundle branch: the unchanged 0.7.2 canonical skill with a
directory README, icon and privacy notice (published commit c16bcc0). The first
versions were refused automatically because bundle files contained web addresses and
the icon embedded metadata with URLs and email addresses; the bundle now has none.
Auto-publish is on for that branch, so a commit that passes the checks can go live
without a reviewer. That branch is not meant to be merged into `main`, and it must
be kept as the published source.

## Approval still required for other publication

The exception covers this GitHub beta only. Further tags/releases, stable-release
claims, registry uploads, official marketplace listings/submissions and publishing
automation require separate explicit maintainer authorization. Ordinary development
PRs do not provide it. No directory acceptance is claimed. The only deployment
workflow publishes the project website to GitHub Pages; it does not publish the
skill or create releases.

Before a future release decision:

- Review structural/package checks and the exact archive contents, including MIT.
- Match compatibility claims to actual host/version-specific evidence.
- Disclose behavioral failures, cases not run and evidence limitations.
- Resolve critical defects relevant to the intended scope.
- Obtain explicit approval of the concrete version, source, artifacts and destination.

Stable-release acceptance remains separate from the limited beta decision. Do not
repeat the private pilot or infer new test obligations from these documentation
updates. The tagged source is the snapshot approved before publication; this
record in subsequent documentation records the completed publication.
