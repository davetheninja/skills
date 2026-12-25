import subprocess
import tempfile
import unittest
from pathlib import Path

from check import SKILL, TEMPLATES, missing_lines, problems


class MissingLines(unittest.TestCase):
    def test_filled_placeholder_counts_as_present(self):
        self.assertEqual(missing_lines("Use <tool> for everything. <Exceptions.>", "Use just for everything."), [])

    def test_line_added_to_the_standard_is_reported(self):
        self.assertEqual(missing_lines("- Old rule.\n- New rule.", "- Old rule.\n- Our own rule."), ["- New rule."])

    def test_examples_and_empty_placeholders_are_not_required(self):
        self.assertEqual(missing_lines("> **Why**\n- <Anything>\n```sh\nmake it\n```", ""), [])


class Problems(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name)
        for name, template in TEMPLATES.items():
            (self.repo / name).parent.mkdir(exist_ok=True)
            (self.repo / name).write_text((SKILL / "templates" / template).read_text())
        (self.repo / "justfile").write_text("lint:\n    ast-grep scan\n")
        (self.repo / "run.sh").write_text("echo hi\n")
        (self.repo / "bash.yml").write_text((SKILL / "references/no-comments/rules/no-comments-bash.yml").read_text())
        (self.repo / "yaml.yml").write_text((SKILL / "references/no-comments/rules/no-comments-yaml.yml").read_text())
        self.track()

    def track(self):
        subprocess.run(["git", "init", "-q"], cwd=self.repo, check=True)
        subprocess.run(["git", "add", "-A"], cwd=self.repo, check=True)

    def test_repo_made_from_the_templates_passes(self):
        self.assertEqual(list(problems(self.repo)), [])

    def test_missing_file_rule_and_extra_claude_rules_are_reported(self):
        (self.repo / "ARCHITECTURE.md").unlink()
        (self.repo / "bash.yml").unlink()
        (self.repo / "CLAUDE.md").write_text("Be nice.\n")
        self.assertEqual(
            list(problems(self.repo)),
            ["ARCHITECTURE.md is missing", "CLAUDE.md holds more than @AGENTS.md", "no comment rule for bash"],
        )

    def test_other_task_runners_are_reported_unless_vendored(self):
        (self.repo / "justfile").unlink()
        (self.repo / "Taskfile.yml").write_text("version: '3'\n")
        (self.repo / "vendor").mkdir()
        (self.repo / "vendor/Makefile").write_text("all:\n")
        self.track()
        self.assertEqual(
            list(problems(self.repo)), ["justfile is missing", "Taskfile.yml should move to the justfile"]
        )


if __name__ == "__main__":
    unittest.main()
