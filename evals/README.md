# Core evaluation

The JSON fixtures describe synthetic prompts and expected behavior. They are specifications, not executed results.

For each case, run a fresh session with the skill loaded and the stated capability constraints. Record agent/model/version, skill commit, date, actual response and pass/fail for each expectation with evidence. A case passes only if all expectations pass. Do not claim cross-agent support without actual installation and execution tests.

A later milestone will add automated regression tooling. Do not use private writing samples in public evaluations.

## Native evals (`claude plugin eval`)

`evals/native/` holds automated cases generated from the JSON fixtures by `python3 tools/native_evals.py --only core`. Each fixture runs twice: as a natural request, and prefixed with "Use the technical-author skill." (`explicit-` cases). Three fixtures that describe an input without supplying it (`code-static`, `gate`, `route-research`) get a small synthetic input in the generator. Each case has one LLM-judged rubric (must / must not) and a `skill-fired` check that records whether the Skill tool ran; the runner also repeats every case without the plugin and reports the difference.

```bash
claude plugin eval . --case 'explicit-*' --runs 3 -j 4 --max-cost-usd 5 --no-publish --trust-plugin --threshold 0
```

Results are judgments by a small LLM judge over 3 runs per case: indicative, not independent validation. Re-run after skill changes.

### First run, 2026-12-14 (core fixtures, v0.7.2, 3 runs per case, about $3.50 in total)

| Variant | With plugin | Without plugin | Skill fired |
|---|---|---|---|
| Natural request | 0.62 | 0.71 | 0 of 24 runs |
| Explicit "Use the technical-author skill" | 0.92 | 0.67 | 24 of 24 runs |

- The skill did not load on any of the 8 natural fixture prompts, so those scores are the baseline within noise. Those prompts are short and some may be outside the skill's scope, so this alone does not show a problem.
- When named, the skill loads every time and the pass rate rises (0.92 vs 0.67). With 3 runs per case, one run moves a case by 0.33, so treat per-case differences as noise; the without-plugin arm is also told to use a skill it does not have.
- Only 8 of the 63 fixtures are ported.

### Loading without being named (13 realistic requests, 3 runs each, about $2)

`realistic-in-*` are 10 self-contained requests in the skill's scope, `realistic-out-*` are 3 unrelated requests. Run them with `--case 'realistic-*' --ablation none`.

| Requests | Skill loaded |
|---|---|
| In scope (10) | 9 of 30 runs |
| Out of scope (3) | 0 of 9 runs |

Results were the same on every run of a prompt. It loaded for writing new material (outline, tutorial, architecture explainer) and did not load for reviewing or editing (fact-check, citations, code review, humanize, voice, devil's advocate, publish readiness), although the description already names those tasks. It never loaded on unrelated requests. So the skill under-triggers on review and editing requests in this headless setup; why is not established, and 10 prompts are a small sample.

### After rewording the skill description (same 13 requests, 2 runs each, about $1.60)

The description now opens with "Use when the user asks to check, review, or improve technical writing, even if they do not name this skill" and lists the review and editing tasks as user requests.

| Requests | Skill loaded before | Skill loaded after |
|---|---|---|
| In scope (10) | 9 of 30 runs | 19 of 20 runs |
| Out of scope (3) | 0 of 9 runs | 0 of 3 runs |

The run stopped at its cost ceiling, so only 3 of the 6 out-of-scope runs finished, and fewer runs were used than before. Loading improved on every review and editing request. Whether the answers are better once loaded is not measured here.
