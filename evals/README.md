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

- The skill did not load on any natural request in these headless runs, so those scores are the baseline within noise. The skill description may need to match everyday phrasing better; this is the main finding.
- When named, the skill loads every time and the pass rate rises, mostly on `code-static` (static vs executed), `rewrite-qualified` and `route-research`. `gate` and the remaining cases were already handled well without it.
- Only 8 of the 63 fixtures are ported so far. The without-plugin arm is also told to use a skill it does not have, so part of the explicit gap measures instruction-following.
