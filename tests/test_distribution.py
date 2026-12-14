import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import distribution
from package_skill import FILES, ROOT, build as build_skill, read_entries


class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        for name in (*distribution.PLUGIN_FILES, ".claude-plugin/marketplace.json"):
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        self.output = Path(self.temp.name) / "plugin.zip"

    def change(self, name, key, value):
        path = self.root / name
        data = json.loads(path.read_text(encoding="utf-8"))
        data[key] = value
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_profile(self):
        self.assertEqual(distribution.validate(self.root)["name"], "technical-author")

    def test_metadata_drift(self):
        for key, value in (("version", "9.9.9"), ("description", "Changed"), ("license", "Apache-2.0")):
            with self.subTest(key=key):
                path = self.root / "plugin.json"
                original = path.read_bytes()
                self.change("plugin.json", key, value)
                with self.assertRaises(ValueError):
                    distribution.build(self.root, self.output)
                self.assertFalse(self.output.exists())
                path.write_bytes(original)

    def test_skill_version_drift(self):
        for name in ("plugin.json", ".claude-plugin/plugin.json"):
            self.change(name, "version", "9.9.9")
        with self.assertRaisesRegex(ValueError, "Skill and plugin"):
            distribution.validate(self.root)

    def test_invalid_shapes_and_extra_fields(self):
        for key, value in (("author", []), ("version", 7), ("skills", ["./skills"]), ("extensions", {"com.openai": {"apps": "./.app.json"}}), ("$schema", "https://example.invalid/schema")):
            with self.subTest(key=key):
                original = (self.root / "plugin.json").read_bytes()
                self.change("plugin.json", key, value)
                with self.assertRaises(ValueError):
                    distribution.validate(self.root)
                (self.root / "plugin.json").write_bytes(original)

    def test_catalog_source_and_duplicates(self):
        for source in ("../", "./skills/technical-author", {"source": "github", "repo": "other/repo"}):
            with self.subTest(source=source):
                self.change(".claude-plugin/marketplace.json", "plugins", [{"name": "technical-author", "source": source}])
                with self.assertRaises(ValueError):
                    distribution.validate(self.root)
        self.change(".claude-plugin/marketplace.json", "plugins", [{"name": "technical-author", "source": "./"}] * 2)
        with self.assertRaises(ValueError):
            distribution.validate(self.root)

    def test_invalid_json_and_non_object(self):
        for content in ("{", "[]"):
            with self.subTest(content=content):
                (self.root / "plugin.json").write_text(content, encoding="utf-8")
                with self.assertRaises(ValueError):
                    distribution.validate(self.root)

    def test_missing_license_or_skill_file(self):
        for name in ("LICENSE", "skills/technical-author/references/writing.md"):
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_bytes()
                path.unlink()
                with self.assertRaises(ValueError):
                    distribution.build(self.root, self.output)
                self.assertFalse(self.output.exists())
                path.write_bytes(original)

    def test_archives_allowlist_license_and_canonical_parity(self):
        (self.root / "private.md").write_text("synthetic excluded material")
        nested = self.root / "skills/technical-author/private.md"
        nested.write_text("synthetic excluded material")
        digest = distribution.build(self.root, self.output)
        self.assertEqual(digest, distribution.build(self.root, self.output.with_name("repeat.zip")))
        standalone = self.output.with_name("skill.zip")
        build_skill(self.root / "skills/technical-author", standalone, license_path=self.root / "LICENSE")
        with ZipFile(self.output) as plugin, ZipFile(standalone) as skill:
            self.assertEqual(set(plugin.namelist()), {"technical-author/" + n for n in distribution.PLUGIN_FILES})
            self.assertEqual(plugin.read("technical-author/LICENSE"), (self.root / "LICENSE").read_bytes())
            for name in FILES:
                expected = (self.root / "skills/technical-author" / name).read_bytes()
                self.assertEqual(plugin.read("technical-author/skills/technical-author/" + name), expected)
                self.assertEqual(skill.read("technical-author/" + name), expected)

    def test_no_overwrite_and_no_output_in_skill(self):
        self.output.write_bytes(b"existing")
        with self.assertRaises(FileExistsError):
            distribution.build(self.root, self.output)
        self.assertEqual(self.output.read_bytes(), b"existing")
        with self.assertRaises(ValueError):
            distribution.build(self.root, self.root / "skills/technical-author/output.zip")

    def test_reject_traversal_allowlist(self):
        with self.assertRaises(ValueError):
            read_entries(self.root, ("../outside",))

    def test_reject_linked_manifest(self):
        path = self.root / "plugin.json"
        original = path.read_bytes()
        target = self.root.parent / "outside.json"
        target.write_bytes(original)
        path.unlink()
        try:
            path.symlink_to(target)
        except OSError:
            self.skipTest("Symlinks unavailable")
        with self.assertRaises(ValueError):
            distribution.build(self.root, self.output)
        self.assertFalse(self.output.exists())
