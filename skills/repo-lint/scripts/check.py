#!/usr/bin/env python3
import re
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TEMPLATES = {
    "AGENTS.md": "AGENTS.md",
    "ARCHITECTURE.md": "ARCHITECTURE.md",
    "README.md": "README.md",
    "CONTRIBUTING.md": "CONTRIBUTING.md",
    ".github/pull_request_template.md": "pull_request_template.md",
}
LANGUAGES = {
    ".sh": "bash",
    ".css": "css",
    ".go": "go",
    ".html": "html",
    ".js": "javascript",
    ".jsx": "javascript",
    ".mjs": "javascript",
    ".py": "python",
    ".ts": "typescript",
    ".tsx": "tsx",
    ".yml": "yaml",
    ".yaml": "yaml",
}
OTHER_RUNNERS = re.compile(r"(taskfile(\.dist)?\.ya?ml|(gnu)?makefile)", re.IGNORECASE)
VENDORED = {"vendor", "third_party", "node_modules"}
PLACEHOLDER = re.compile(r"<[^>]+>")
LINK_TARGET = re.compile(r"\]\([^)]*\)")


def standard_lines(template):
    fenced = False
    for line in template.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced and not line.startswith(">") and has_fixed_words(line):
            yield line


def has_fixed_words(line):
    return re.search(r"[A-Za-z]{2}", LINK_TARGET.sub("]", PLACEHOLDER.sub("", line)))


def is_present(line, text):
    fixed = [re.escape(part.strip()) for part in PLACEHOLDER.split(line)]
    return re.search("^" + ".*".join(fixed) + "$", text, re.MULTILINE)


def missing_lines(template, text):
    return [line for line in standard_lines(template) if not is_present(line, text)]


def tracked_files(repo):
    listing = subprocess.run(["git", "-C", repo, "ls-files", "-z"], capture_output=True, text=True, check=True)
    return [Path(name) for name in listing.stdout.split("\0") if name and (repo / name).is_file()]


def unchecked_languages(repo):
    files = tracked_files(repo)
    used = {LANGUAGES[file.suffix] for file in files if file.suffix in LANGUAGES}
    checked = set()
    for file in files:
        if file.suffix in (".yml", ".yaml"):
            text = (repo / file).read_text(errors="replace")
            language = re.search(r"^language: *(\w+)", text, re.MULTILINE)
            if language and re.search(r"^ *kind: comment$", text, re.MULTILINE):
                checked.add(language[1].lower())
    return sorted(used - checked)


def runner_problems(repo):
    if not any((repo / name).is_file() for name in ("justfile", "Justfile", ".justfile")):
        yield "justfile is missing"
    for file in tracked_files(repo):
        if OTHER_RUNNERS.fullmatch(file.name) and not VENDORED.intersection(file.parts):
            yield f"{file} should move to the justfile"


def problems(repo):
    if not (repo / ".git").exists():
        yield "not a git repo"
        return
    for name, template in TEMPLATES.items():
        file = repo / name
        if not file.is_file():
            yield f"{name} is missing"
            continue
        for line in missing_lines((SKILL / "templates" / template).read_text(), file.read_text()):
            yield f"{name} lacks: {line}"
    claude = repo / "CLAUDE.md"
    if claude.is_file() and claude.read_text().strip() != "@AGENTS.md":
        yield "CLAUDE.md holds more than @AGENTS.md"
    yield from runner_problems(repo)
    for language in unchecked_languages(repo):
        yield f"no comment rule for {language}"


def main(repos):
    if not repos:
        sys.exit("usage: check.py <repo>...")
    failed = False
    for repo in map(Path, repos):
        found = list(problems(repo))
        failed = failed or bool(found)
        print(f"{repo}: {len(found)} to fix" if found else f"{repo}: up to standard")
        for problem in found:
            print(f"  {problem}")
    sys.exit(failed)


if __name__ == "__main__":
    main(sys.argv[1:])
