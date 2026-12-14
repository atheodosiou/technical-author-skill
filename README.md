# Technical Author

![Technical Author](.claude-plugin/icon.png)

Technical Author helps software engineers and other technical authors research,
outline, write, humanize and review engineering content while preserving the
author's voice, intent and factual qualifications. It is an instruction-based
workflow for Claude, released as an early beta under the MIT license.

## Author profiles: explicit user control

The calibration workflow can analyze only writing samples explicitly supplied or
authorized by the user. It can propose a writing-style profile; saving it requires
user approval of both the content and the private destination. A saved profile can
be reused within the user-authorized scope for future writing. This package has
no publisher backend and configures no background collection from Claude memory,
conversation history or unrelated files. These controls are instructions, not a
guarantee of host enforcement.

For directory review: this user-requested profile workflow is disclosed explicitly
so reviewers can assess it against the directory's user-profile provisions. We do
not claim that technical validation establishes policy eligibility. The skill
body is unchanged from the published beta; version 0.7.3 only rewords the skill
description so that review and editing requests load it more reliably.

## What you can do

- Plan and draft tutorials, architecture explanations, comparisons and opinion pieces.
- Calibrate writing preferences from samples you explicitly authorize, then review
  the proposed profile before approving any saved changes.
- Review claims, citations and code examples, with evidence gaps and execution
  limits reported separately from the article.
- Request a focused edit or a Devil's Advocate review without expanding every
  request into a complete editorial workflow.

## Example requests

Humanize this paragraph while preserving uncertainty and technical meaning.

Review this article's claims and citations; identify missing evidence without
rewriting or publishing the article.

Propose an author voice profile from these authorized samples. Show the proposal
for my review before saving it.

## How it works and handles your material

This bundle supplies Markdown instructions, references and empty templates. It
declares no MCP servers, lifecycle hooks, executable programs or install-time
dependencies. Claude's available tools may read authorized samples, research
external sources or review code when the task and permissions allow it. Saving a
draft or profile requires an authorized destination and scope; personal material
can be present in those files and in the conversation. Review the selected
Claude surface's data-handling settings before providing real material.

Keep private samples, profiles, drafts and transcripts outside public source
control. Nothing in this package configures automatic article publication.
Research and execution depend on the host's available capabilities; unavailable
checks must be disclosed rather than claimed as completed.

## Beta evidence and limitations

The author pilot is completed with findings. The author preferred a personalized
draft and supplied a Claude execution report for illustrative code. Some passing
assertions confirmed defects; raw logs were not independently inspected for the
public closeout. Formal targeted UAT, independent blind holdout validation and
cross-agent compatibility are not established. Treat generated claims, citations,
code and editorial judgments as material for author review, not guarantees.

The full limitations are listed in the published v0.7.2 beta release notes in the project repository.

## Privacy and intended audience

Read the [privacy notice](PRIVACY.md) for user-controlled samples and saved files,
external research requests, platform processing and support. This Claude Directory
listing is intended for users aged 18 and over; each host's account requirements
continue to apply.

## Source, support and license

This directory export uses the canonical skill from published tag v0.7.2 with a
reworded description (version 0.7.3).
Repository development tools and tests are excluded from this installable bundle.
The canonical source is maintained in the technical-author-skill project
repository on GitHub.
Use the repository's issue tracker for non-sensitive support requests; share only minimal synthetic reproductions.
The included LICENSE contains the MIT terms. Directory availability depends on
Anthropic's review and publication process; acceptance is not claimed here.
