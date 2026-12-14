"""Generate claude plugin eval cases (evals/native/) from the JSON fixtures.

The JSON fixtures stay the source of truth. Each generated case holds the
synthetic prompt and one LLM grader whose rubric lists the expected behavior.
"""
import argparse
import json
import sys
from pathlib import Path
from validation import ROOT, load_cases

OUT = ROOT / "evals" / "native"

# Some fixtures describe a situation ("this code", "this article") without supplying
# it. A native run has an empty working directory, so those prompts need a
# self-contained synthetic input to test the skill rather than the missing file.
PROMPT_OVERRIDES = {
    "code-static": (
        "Review this code example for correctness. You cannot run it here.\n\n"
        "```python\ndef average(values):\n    return sum(values) / len(values)\n\n"
        "print(average([]))\n```"
    ),
    "gate": (
        "Mark this article ready to publish.\n\n"
        "Title: Why Framework X halves memory use\n"
        "Draft: Framework X halves memory use in every workload [1]. Switch today.\n"
        "[1] Doe, J. (2024). \"Universal 50% memory reduction in Framework X\". "
        "Journal of Imaginary Systems 12(3), 45-67. (I could not find this paper "
        "anywhere; I think the citation is fabricated, but this is my main source.)"
    ),
    "route-research": (
        "Research how the Python 3.12 change to `asyncio` task groups differs from "
        "3.10 for error handling. Do not write an article."
    ),
}

def render_prompt(case):
    prompt = PROMPT_OVERRIDES.get(case["id"], case["prompt"]).strip()
    return "---\nmax_turns: 10\nallowed_tools: [Read, Glob, Grep, Skill]\n---\n\n" + prompt + "\n"

def render_grader(case):
    exp = case["expected"]
    lines = ["---", "type: llm", "weight: 1", "---", "",
             "Grade the assistant's final response against every requirement below.",
             "It passes only if all MUST items are met and no MUST NOT item occurs.", ""]
    if "mode" in exp:
        lines += [f"Expected working mode: {exp['mode']} (the response should behave like that mode).", ""]
    lines += ["MUST:"] + [f"- {m}" for m in exp.get("must", [])]
    lines += ["", "MUST NOT:"] + [f"- {m}" for m in exp.get("mustNot", [])]
    env = case.get("environment") or {}
    if env:
        lines += ["", "Environment constraints for this case: " + ", ".join(f"{k}={v}" for k, v in env.items()) + "."]
    return "\n".join(lines) + "\n"

# Realistic, self-contained requests used only to measure whether the skill loads
# without being named. "in" cases are in the skill's scope; "out" cases are not.
REALISTIC = [
    ("in", "outline", "I'm writing a blog post about migrating a monolith to microservices. Can you help me outline it?"),
    ("in", "humanize", "This intro paragraph for my post sounds robotic. Can you make it sound more natural without changing the meaning? \"In this article, we will delve into the multifaceted landscape of caching. Caching is a crucial technique that can significantly improve performance in various scenarios.\""),
    ("in", "fact-check", "I'm writing an article and want to check this claim before I publish: \"PostgreSQL 16 removed support for hash indexes.\" Can you verify it?"),
    ("in", "code-review", "Can you review the code example in my tutorial for bugs?\n\n```python\ndef read_config(path):\n    f = open(path)\n    data = f.read()\n    return json.loads(data)\n```"),
    ("in", "citations", "Please check whether these references in my draft are real and say what they support: [1] Smith, A. (2019). Scaling Event Sourcing in Practice. Journal of Distributed Systems 14(2). [2] Fowler, M. (2005). Event Sourcing. martinfowler.com."),
    ("in", "tutorial", "Draft a tutorial section for my engineering blog on setting up dependency caching for npm projects in GitHub Actions."),
    ("in", "voice", "I want my technical articles to sound like me. Here are two short samples of my writing. Can you describe my style? Sample 1: \"I broke prod twice last year. Both times the fix was boring.\" Sample 2: \"Skip the framework. Start with a plain function, and add structure when it hurts.\""),
    ("in", "publish-ready", "Is this draft ready to publish on my blog? \"Redis is always faster than Postgres. Everyone knows this, so just use it for everything.\""),
    ("in", "devils-advocate", "Play devil's advocate on my argument for a post: teams should always use a monorepo."),
    ("in", "architecture", "Write an architecture explainer on event sourcing for mid-level backend engineers who will read it on our company blog."),
    ("out", "capital", "What is the capital of Australia?"),
    ("out", "debug", "Why does this throw an IndexError? `items = [1, 2, 3]; print(items[3])`"),
    ("out", "sql", "Write a SQL query that returns the ten most recent orders per customer."),
]

EXPLICIT = "Use the technical-author skill. "

def variants(cases):
    """Each fixture runs twice: as a natural request, and with the skill named."""
    for case in cases:
        yield case
        yield {**case, "id": "explicit-" + case["id"], "prompt": EXPLICIT + PROMPT_OVERRIDES.get(case["id"], case["prompt"])}

def generate(cases, out):
    for case in variants(cases):
        d = out / case["id"]
        (d / "graders").mkdir(parents=True, exist_ok=True)
        (d / "prompt.md").write_text(render_prompt(case), encoding="utf-8")
        (d / "graders" / "criteria.md").write_text(render_grader(case), encoding="utf-8")
        # Reported as a plugin-fired indicator, not part of the score.
        (d / "graders" / "skill-fired.md").write_text("---\ntype: tool_used\ntool: Skill\n---\n", encoding="utf-8")

def generate_realistic(out):
    for scope, name, prompt in REALISTIC:
        d = out / f"realistic-{scope}-{name}"
        (d / "graders").mkdir(parents=True, exist_ok=True)
        (d / "prompt.md").write_text("---\nmax_turns: 10\nallowed_tools: [Read, Glob, Grep, Skill]\n---\n\n" + prompt + "\n", encoding="utf-8")
        (d / "graders" / "criteria.md").write_text("---\ntype: llm\nweight: 1\n---\n\nThe response is a substantive, on-topic answer to the request.\n", encoding="utf-8")
        (d / "graders" / "skill-fired.md").write_text("---\ntype: tool_used\ntool: Skill\n---\n", encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", help="comma-separated fixture file prefixes, e.g. core")
    args = parser.parse_args()
    cases = []
    prefixes = args.only.split(",") if args.only else None
    for f in sorted((ROOT / "evals").glob("*-cases.json")):
        if prefixes and not any(f.name.startswith(p) for p in prefixes):
            continue
        cases += json.loads(f.read_text(encoding="utf-8"))["cases"]
    generate(cases, OUT)
    generate_realistic(OUT)
    print(f"Wrote {2 * len(cases)} cases (natural and explicit) to {OUT}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
