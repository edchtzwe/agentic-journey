from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _frontmatter(text: str) -> dict:
    assert text.startswith("---\n"), "missing frontmatter"
    block = text.split("---\n", 2)[1]
    return dict(line.split(": ", 1) for line in block.splitlines() if ": " in line)


def test_root_skill_frontmatter():
    fm = _frontmatter((ROOT / "SKILL.md").read_text())
    assert fm["name"] == "agentic-journey"
    assert fm["description"]


def test_template_skill_frontmatter():
    fm = _frontmatter((ROOT / "templates/SKILL.md").read_text())
    assert fm["name"] == "agentic-journey"
    assert fm["description"]


def test_templates_exist():
    for name in ("SKILL.md", "AGENTS.md", "leg.md", "verdict.md"):
        assert (ROOT / "templates" / name).is_file()


def test_readme_names_verdicts():
    readme = (ROOT / "README.md").read_text()
    for word in ("PASS", "FAIL", "WARN", "INCONCLUSIVE"):
        assert word in readme


def test_license_mit():
    assert (ROOT / "LICENSE").is_file()
    assert "MIT" in (ROOT / "LICENSE").read_text()
