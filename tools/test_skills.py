"""Tests for skills.py. Run them with: python -m unittest discover -s tools"""

import json
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from skills import build_zips, check_changes, check_links, check_skills

RULES = "## Rules\n\n1. Answer first.\n2. Never invent facts.\n"
SKILL = "plugins/vitruvian/skills/demo/SKILL.md"


def skill_text(name="demo", description="Use when testing.", extra="", body=""):
    return f"---\nname: {name}\ndescription: {description}\nlicense: MIT\n{extra}---\n\n# Demo\n\n{RULES}\n{body}\n"


class SkillsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        self.site = Path(temp.name) / "site"
        self.out = Path(temp.name) / "out" / "skills"
        plugin = "plugins/vitruvian"
        self.write(f"{plugin}/.claude-plugin/plugin.json", json.dumps({"name": "vitruvian", "version": "0.1.0"}))
        self.write(f"{plugin}/LICENSE", "MIT\n")
        self.write(f"{plugin}/shared-rules.md", RULES)
        self.write(f"{plugin}/sources.yml", "demo:\n  - content/source.md\n")
        self.write(f"{plugin}/tests/demo/cases.yml", "[]\n")
        self.write("content/source.md", "# Source\n")
        self.write("content/ai-playbook/skills/demo.md", "# Demo\n")
        self.write(SKILL, skill_text())
        (self.site / "a/b").mkdir(parents=True)
        (self.site / "a/b/index.html").write_text("page")

    def write(self, path, text):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(text.encode("utf-8"))

    def assert_one_error(self, *texts):
        problems = check_skills(self.root)
        self.assertEqual([p.level for p in problems], ["error"], problems)
        for text in texts:
            self.assertIn(text, problems[0].message)

    def test_valid_repo_has_no_problems(self):
        self.assertEqual(check_skills(self.root), [])

    def test_name_must_match_folder(self):
        self.write(SKILL, skill_text(name="other"))
        self.assert_one_error("does not match its folder")

    def test_description_limit(self):
        self.write(SKILL, skill_text(description="x" * 1024))
        self.assertEqual(check_skills(self.root), [])
        self.write(SKILL, skill_text(description="x" * 1025))
        self.assert_one_error("1024")

    def test_extra_front_matter(self):
        self.write(SKILL, skill_text(extra="allowed-tools: Read\n"))
        self.assert_one_error("allowed-tools")

    def test_missing_front_matter(self):
        self.write(SKILL, "# Demo\n\n" + RULES)
        self.assert_one_error("front matter")

    def test_length_limit(self):
        self.write(SKILL, skill_text(body="line\n" * 200))
        self.assert_one_error("200 lines")

    def test_shared_rules_must_match(self):
        self.write(SKILL, skill_text().replace("Never invent", "Rarely invent"))
        self.assert_one_error("shared rules")

    def test_missing_source(self):
        self.write("plugins/vitruvian/sources.yml", "demo:\n  - content/none.md\n")
        self.assert_one_error("content/none.md")

    def test_skill_without_sources(self):
        self.write("plugins/vitruvian/sources.yml", "{}\n")
        self.assert_one_error("sources.yml")

    def test_missing_page_and_cases(self):
        (self.root / "content/ai-playbook/skills/demo.md").unlink()
        (self.root / "plugins/vitruvian/tests/demo/cases.yml").unlink()
        self.assertEqual([p.level for p in check_skills(self.root)], ["error", "error"])

    def test_crlf_and_bom(self):
        self.write(SKILL, "\ufeff" + skill_text().replace("\n", "\r\n"))
        self.assertEqual(check_skills(self.root), [])

    def test_missing_reference(self):
        self.write(SKILL, skill_text(body="Read [this](references/none.md)."))
        self.assert_one_error("references/none.md")

    def test_no_skills_at_all_is_an_error(self):
        (self.root / SKILL).unlink()
        self.assertTrue(check_skills(self.root))

    def test_links(self):
        self.write(SKILL, skill_text(body=(
            "https://markbac.github.io/a/b/ https://markbac.github.io/a/b "
            "[x](https://markbac.github.io/a/b/#part). https://markbac.github.io/a/gone/")))
        problems = check_links(self.root, self.site)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("/a/gone/", problems[0].message)

    def test_links_on_the_site_pages(self):
        self.write("content/ai-playbook/skills/demo.md", "[ZIP](https://markbac.github.io/downloads/skills/demo.zip)")
        self.assertEqual(len(check_links(self.root, self.site)), 1)
        build_zips(self.root, self.site / "downloads/skills")
        self.assertEqual(check_links(self.root, self.site), [])

    def levels(self, changed, base):
        return [p.level for p in check_changes(self.root, changed, base)]

    def test_changes(self):
        self.assertEqual(self.levels({SKILL}, "0.1.0"), ["error"])
        self.assertEqual(self.levels({SKILL}, "0.0.9"), [])
        self.assertEqual(self.levels({SKILL}, None), [])
        self.assertEqual(self.levels({"content/source.md"}, "0.1.0"), ["warning"])
        self.assertEqual(self.levels({"content/source.md", SKILL}, "0.0.9"), [])
        self.assertEqual(self.levels({"site/docs/blog/posts/x.md"}, "0.1.0"), [])

    def test_zip(self):
        self.write("plugins/vitruvian/skills/demo/references/more.md", "More\n")
        [path] = build_zips(self.root, self.out)
        self.assertEqual(path.name, "demo.zip")
        with ZipFile(path) as z:
            names = z.namelist()
        self.assertEqual(names, ["demo/LICENSE", "demo/SKILL.md", "demo/references/more.md"])
        first = path.read_bytes()
        build_zips(self.root, self.out)
        self.assertEqual(path.read_bytes(), first)


if __name__ == "__main__":
    unittest.main()
