import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "keinaufwand"
SKILLS = sorted(path for path in (PLUGIN / "skills").iterdir() if path.is_dir())


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def front_matter(skill):
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert match, f"{skill.name} has no front matter"
    return dict(line.split(": ", 1) for line in match.group(1).splitlines())


class PackageLayoutTest(unittest.TestCase):
    def test_codex_and_claude_share_the_portable_components(self):
        codex = read_json(PLUGIN / ".codex-plugin" / "plugin.json")
        claude = read_json(PLUGIN / ".claude-plugin" / "plugin.json")
        mcp = read_json(PLUGIN / ".mcp.json")

        self.assertEqual("keinaufwand", claude["name"])
        self.assertEqual(codex["name"], claude["name"])
        self.assertEqual(codex["version"], claude["version"])
        self.assertEqual("./skills/", claude["skills"])
        self.assertEqual("./skills/", codex["skills"])
        self.assertEqual({"type": "http", "url": "https://keinaufwand.com/mcp"}, mcp["mcpServers"]["keinaufwand"])

    def test_openai_package_matches_the_plugin(self):
        portable = read_json(PLUGIN / "plugin.json")
        claude = read_json(PLUGIN / ".claude-plugin" / "plugin.json")
        server = read_json(PLUGIN / "mcp.json")["mcpServers"]["keinaufwand"]
        openai = portable["extensions"]["com.openai"]

        self.assertEqual(claude["version"], portable["version"])
        self.assertEqual("https://keinaufwand.com/mcp", server["url"])
        self.assertEqual({"mode": "cimd"}, server["extensions"]["com.openai"]["auth"]["client"])
        self.assertTrue((PLUGIN / openai["interface"]["logo"]).is_file())
        self.assertLessEqual(len(openai["interface"]["shortDescription"]), 30)
        self.assertEqual((5, 3), (len(openai["review"]["test_cases"]["positive"]), len(openai["review"]["test_cases"]["negative"])))

    def test_gemini_extension_matches_the_plugin(self):
        gemini = read_json(ROOT / "gemini-extension.json")
        claude = read_json(PLUGIN / ".claude-plugin" / "plugin.json")
        mcp = read_json(PLUGIN / ".mcp.json")

        self.assertEqual(claude["name"], gemini["name"])
        self.assertEqual(claude["version"], gemini["version"])
        self.assertEqual(mcp["mcpServers"]["keinaufwand"]["url"], gemini["mcpServers"]["keinaufwand"]["httpUrl"])
        self.assertEqual((PLUGIN / "skills").resolve(), (ROOT / "skills").resolve(), "the root skills link points at the plugin's skills")

    def test_both_marketplaces_publish_the_same_plugin(self):
        codex = read_json(ROOT / ".agents" / "plugins" / "marketplace.json")
        claude = read_json(ROOT / ".claude-plugin" / "marketplace.json")

        self.assertEqual(codex["name"], claude["name"])
        self.assertEqual(["keinaufwand"], [plugin["name"] for plugin in claude["plugins"]])
        self.assertEqual(["keinaufwand"], [plugin["name"] for plugin in codex["plugins"]])
        self.assertEqual("./plugins/keinaufwand", claude["plugins"][0]["source"])

    def test_every_skill_names_itself_and_says_when_to_use_it(self):
        self.assertIn("keinaufwand", [skill.name for skill in SKILLS])
        for skill in SKILLS:
            meta = front_matter(skill)
            self.assertEqual(skill.name, meta["name"])
            self.assertIn("Use when", meta["description"].replace("Use whenever", "Use when"))
            self.assertLessEqual(len(meta["description"]), 1024)

    def test_task_skills_carry_the_ground_rules(self):
        for skill in SKILLS:
            text = (skill / "SKILL.md").read_text(encoding="utf-8")
            for rule in ("api_describe", "idempotency_key", "api_send"):
                self.assertIn(rule, text, f"{skill.name} doesn't mention {rule}")

    def test_changelog_has_the_plugin_version(self):
        version = read_json(PLUGIN / ".claude-plugin" / "plugin.json")["version"]
        self.assertIn(f"## {version}", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_install_script_copies_every_skill(self):
        with tempfile.TemporaryDirectory() as home:
            subprocess.run([sys.executable, str(ROOT / "scripts" / "install_skill.py"), "claude", "--home", home], check=True, capture_output=True)
            installed = sorted(path.name for path in (pathlib.Path(home) / ".claude" / "skills").iterdir())
        self.assertEqual([skill.name for skill in SKILLS], installed)


if __name__ == "__main__":
    unittest.main()
