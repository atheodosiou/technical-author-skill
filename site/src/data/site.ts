// Version comes from skills/technical-author/SKILL.md, read in astro.config.mjs (see site/version.mjs).
declare const __SKILL_VERSION__: string;
export const VERSION: string = __SKILL_VERSION__;
export const TAG = `v${VERSION}`;
export const AUTHOR = { name: 'Anastasios Theodosiou', url: 'https://anastasios.theodosiou.me' } as const;
export const REPO ='https://github.com/atheodosiou/technical-author-skill';
export const RELEASE = `${REPO}/releases/tag/${TAG}`;
export const DOWNLOAD = `${REPO}/releases/download/${TAG}`;
export const SKILL_ZIP = `${DOWNLOAD}/technical-author-${VERSION}-beta-skill.zip`;
export const PLUGIN_ZIP = `${DOWNLOAD}/technical-author-${VERSION}-beta-plugin.zip`;
export const SHA256SUMS = `${DOWNLOAD}/SHA256SUMS`;
export const CLAUDE_DIRECTORY = 'https://claude.ai/customize/plugins/id/4eea2af3-9e5e-4f65-8c56-22c214c11d12%40anthropic-plugin-directory';
export const SKILLS_SH = 'https://www.skills.sh/atheodosiou/technical-author-skill/technical-author';
/** Link to a file in the repository at the released tag. */
export const repoFile = (path: string) => `${REPO}/blob/${TAG}/${path}`;

/** Prefix an internal path with the configured base (GitHub Pages sub-path). */
export const url = (path = '') => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${path.replace(/^\//, '')}`;

export const features = [
  { title: 'Author voice', body: 'Calibrates tone, vocabulary, rhythm and argumentation from samples you authorize, then adapts by genre and language.', icon: 'voice' },
  { title: 'Technical writing', body: 'Plans tutorials, architecture pieces, comparisons and opinion articles at five levels of technical depth.', icon: 'pen' },
  { title: 'Humanization', body: 'Removes generic filler and repetitive patterns while keeping meaning, scope and qualifications intact.', icon: 'spark' },
  { title: 'Research & fact-checking', body: 'Inspects relevant primary evidence, extracts material claims and documents uncertainty.', icon: 'search' },
  { title: 'Citation integrity', body: 'Checks whether a cited source actually supports the statement, not merely whether its URL exists.', icon: 'quote' },
  { title: 'Code validation', body: 'Reviews syntax, API versions, security and reproducibility, and separates static review from real execution.', icon: 'code' },
  { title: "Devil's Advocate", body: "Challenges assumptions, weighs alternatives and surfaces trade-offs without changing the author's position.", icon: 'scale' },
  { title: 'Editorial review', body: 'Prioritizes findings, scores quality and coverage, and applies publication blockers.', icon: 'list' },
  { title: 'Publishing preparation', body: 'Reviews confidentiality, accessibility, freshness and optional metadata. Never publishes for you.', icon: 'shield' },
  { title: 'Feedback loop', body: 'Proposes profile improvements from approved corrections, never silently modifying personal data.', icon: 'loop' },
] as const;

export const modes = [
  { name: 'calibrate', purpose: "Learn the author's voice and propose a private profile." },
  { name: 'brainstorm', purpose: 'Find article ideas and meaningful angles.' },
  { name: 'research', purpose: 'Collect evidence without drafting an article.' },
  { name: 'outline', purpose: 'Plan thesis, structure and examples.' },
  { name: 'write', purpose: 'Draft a complete article and relevant editorial reports.' },
  { name: 'rewrite', purpose: 'Revise existing content within the requested scope.' },
  { name: 'humanize', purpose: 'Improve naturalness without semantic drift.' },
  { name: 'fact-check', purpose: 'Verify material claims and citations.' },
  { name: 'code-review', purpose: 'Review code examples and report validation limits.' },
  { name: 'review', purpose: "Prioritized editorial findings, including Devil's Advocate on request." },
  { name: 'publish-ready', purpose: 'Assess the final revision against publication gates; does not publish.' },
  { name: 'repurpose', purpose: 'Adapt content to another platform or format.' },
  { name: 'update-article', purpose: 'Identify stale claims and refresh authorized content.' },
] as const;

export const examples = [
  {
    mode: 'write',
    label: 'Write',
    prompt: `Use technical-author in write mode.

Topic: Choosing between Angular Signals and RxJS for application state
Audience: experienced Angular engineers
Depth: L4 (senior)
Language: English
Thesis: Select reactive primitives according to the problem rather than
        replacing an existing approach indiscriminately.
Target version: Angular 19.2

Use my authorized author profile if available.
Research version-specific primary sources, explain trade-offs and provide
small practical examples. Do not invent benchmarks or personal experience.
Return the Markdown article and separate verification and editorial reports.`,
    returns: 'Markdown article, evidence ledger, code validation report, editorial findings and readiness status.',
  },
  {
    mode: 'fact-check',
    label: 'Fact-check',
    prompt: `Use technical-author in fact-check mode.
Review the attached article against the applicable framework versions.
Extract material claims, inspect primary evidence and report source
support, contradictions and unresolved claims. Do not rewrite the article.`,
    returns: 'Evidence ledger with a status per claim: verified, partially-verified, unverified, contradicted or opinion.',
  },
  {
    mode: 'humanize',
    label: 'Humanize',
    prompt: `Use technical-author in humanize mode.
Improve the supplied draft's readability and match my approved profile.
Remove generic introductions and filler. Preserve technical terminology,
qualifications, quotations, links and code. Flag factual concerns separately.
Do not add personal anecdotes or change my thesis.`,
    returns: 'Edited text with meaning and qualifications preserved; factual concerns flagged separately.',
  },
  {
    mode: 'code-review',
    label: 'Code review',
    prompt: `Use technical-author in code-review mode.
Review the TypeScript examples in the supplied article.
Check imports, API compatibility, expected behavior and security.
Use static review only; do not execute code or install dependencies.
Report each snippet's status and limitations.`,
    returns: 'Per-snippet record: static-only or executed, result, reproduction steps and limitations.',
  },
  {
    mode: 'review',
    label: "Devil's Advocate",
    prompt: `Use technical-author in review mode, focusing on Devil's Advocate.
Challenge my preference for a modular monolith in a small engineering team.
Identify the strongest relevant counterargument, hidden assumptions,
alternative designs and conditions that would change the recommendation.
Return findings only; do not rewrite my position.`,
    returns: 'Counterarguments, hidden assumptions and decision conditions. Your position is left untouched.',
  },
  {
    mode: 'publish-ready',
    label: 'Publish-ready',
    prompt: `Use technical-author in publish-ready mode.
Review the latest revision, recheck changed claims and code, evaluate
the editorial rubric, and report any publication blockers.
Keep review notes separate from the article. Do not publish or upload it.`,
    returns: 'Readiness report: draft, conditional, blocked or ready-for-author-review.',
  },
] as const;

export const pipeline = [
  'Author brief',
  'Research',
  'Outline',
  'Draft',
  'Fact check',
  'Code validation',
  'Counterargument review',
  'Voice edit & humanization',
  'Reverify changed claims & code',
  'Final editorial gate',
  'Author review',
] as const;

export const claimStatuses = [
  { id: 'verified', tone: 'ok', glyph: '✓', meaning: 'Inspected evidence supports the entire claim within its stated scope.' },
  { id: 'partially-verified', tone: 'warn', glyph: '◐', meaning: 'Evidence supports only part of the wording or scope.' },
  { id: 'unverified', tone: 'muted', glyph: '?', meaning: 'Evidence is insufficient, unavailable or unresolved.' },
  { id: 'contradicted', tone: 'bad', glyph: '✗', meaning: 'Applicable credible evidence conflicts with the claim.' },
  { id: 'opinion', tone: 'muted', glyph: '“', meaning: 'Subjective position; its factual premises still need checking.' },
] as const;

export const readiness = [
  { id: 'draft', meaning: 'Content or review is incomplete.' },
  { id: 'conditional', meaning: 'Material uncertainty, missing required checks or significant issues remain.' },
  { id: 'blocked', meaning: 'An unresolved critical finding prevents readiness.' },
  { id: 'ready-for-author-review', meaning: 'Required material checks are complete; the author still decides whether to publish.' },
] as const;

export const rubric = [
  { name: 'Technical accuracy', weight: 25 },
  { name: 'Author voice', weight: 20 },
  { name: 'Code correctness', weight: 15 },
  { name: 'Practical value', weight: 10 },
  { name: 'Readability and flow', weight: 10 },
  { name: 'Source credibility', weight: 10 },
  { name: 'Originality', weight: 5 },
  { name: 'SEO and metadata', weight: 5 },
] as const;

export const pilot = [
  { label: 'Without skill', score: 54.2 },
  { label: 'With skill', score: 69.4 },
  { label: 'With skill + author profile', score: 75.0 },
] as const;

export const agents = [
  { agent: 'Claude Code', project: '.claude/skills/technical-author', user: '~/.claude/skills/technical-author', status: 'Preliminary manual testing; formal acceptance pending' },
  { agent: 'OpenAI Codex', project: '.agents/skills/technical-author', user: '~/.agents/skills/technical-author', status: 'Not tested' },
  { agent: 'Cursor', project: '.cursor/skills/technical-author', user: '~/.cursor/skills/technical-author', status: 'Not tested' },
] as const;

export const milestones = [
  { id: 'M0–M5', name: 'Foundation and editorial capabilities', status: 'Implemented as instructions', state: 'done' },
  { id: 'M6', name: 'Evaluation tooling', status: 'Implemented; preliminary behavioral reviews performed', state: 'done' },
  { id: 'M7', name: 'Local distribution', status: 'Implemented; preliminary Claude Code installation reported', state: 'done' },
  { id: 'M7.1', name: 'User acceptance testing', status: 'Initial responses reviewed; acceptance gate pending', state: 'partial' },
  { id: 'M7.2–M7.3a', name: 'Hardening and regression', status: 'Preview 0.7.2; preliminary reviews complete, formal UAT pending', state: 'partial' },
  { id: 'M7.4', name: 'Real Author Pilot', status: 'Completed with findings; closed by maintainer', state: 'done' },
  { id: 'M7.5', name: 'Cross-agent testing', status: 'Pending', state: 'pending' },
  { id: 'M8', name: 'Stable release', status: 'On hold pending tests and explicit approval', state: 'pending' },
] as const;
