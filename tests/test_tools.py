import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from validation import check_skill, check_links, load_cases
from article_checks import extract_code, check_citations
from evaluate import summarize, plan

CASE = {"id":"example","prompt":"Review","expected":{"must":["A"],"mustNot":["B"]}}
class ValidationTests(unittest.TestCase):
    def test_missing_skill(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(check_skill(Path(d)))
    def test_links(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/"a.md").write_text("[good](b.md) [bad](missing.md)", encoding="utf-8")
            (root/"b.md").touch()
            self.assertEqual(len(check_links(root)), 1)
    def test_skill(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)/"technical-author"
            root.mkdir()
            (root/"SKILL.md").write_text('---\nname: technical-author\ndescription: Example\nmetadata:\n  version: "0.5.0"\n---\n', encoding="utf-8")
            self.assertEqual(check_skill(root), [])
    def test_cases_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/"x-cases.json").write_text(json.dumps({"schemaVersion":1,"cases":[CASE,CASE]}))
            with self.assertRaises(ValueError):
                load_cases(root)
    def test_cases_valid(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/"x-cases.json").write_text(json.dumps({"schemaVersion":1,"cases":[CASE]}))
            self.assertEqual(load_cases(root), [CASE])
    def test_code(self):
        result = extract_code("~~~js\nconst x = 1;\n~~~~\n")
        self.assertEqual(result[0]["code"], "const x = 1;")
        self.assertTrue(result[0]["closed"])
    def test_unclosed(self):
        self.assertFalse(extract_code("```ts\nlet x = 1;")[0]["closed"])
    def test_citations(self):
        result = check_citations("[cite:A] [cite:B]\n[source:A]: https://example.com\n[source:A]: https://example.org\n```\n[cite:C]\n```")
        self.assertEqual(result["missing"], ["B"])
        self.assertEqual(result["duplicate"], ["A"])
    def test_plan_hides_expectations(self):
        self.assertNotIn("expected", plan([CASE])[0])
    def test_results(self):
        run = dict(agent="test", model="test", agent_version="1", skill_commit="abc", date="2026-11-30", results=[])
        self.assertEqual(summarize([CASE], run)["not_run"], 1)
        run["results"] = [{"id":"example","response":"observed","checks":[{"pass":True,"evidence":"A present"},{"pass":False,"evidence":"B present"}]}]
        self.assertEqual(summarize([CASE], run)["failed"], 1)
    def test_results_require_evidence(self):
        run = dict(agent="test", model="test", agent_version="1", skill_commit="abc", date="2026-11-30", results=[{"id":"example","response":"x","checks":[]}])
        with self.assertRaises(ValueError):
            summarize([CASE], run)

if __name__ == "__main__":
    unittest.main()


class NativeEvalTests(unittest.TestCase):
    def test_generated_cases_match_fixtures(self):
        from native_evals import generate, variants
        cases = [{"id": "a", "prompt": "Review", "expected": {"mode": "review", "must": ["X"], "mustNot": ["Y"]}}]
        self.assertEqual([c["id"] for c in variants(cases)], ["a", "explicit-a"])
        with tempfile.TemporaryDirectory() as d:
            generate(cases, Path(d))
            for name in ("a", "explicit-a"):
                self.assertIn("MUST NOT:\n- Y", (Path(d) / name / "graders" / "criteria.md").read_text(encoding="utf-8"))
                self.assertTrue((Path(d) / name / "prompt.md").read_text(encoding="utf-8").strip().endswith("Review"))
