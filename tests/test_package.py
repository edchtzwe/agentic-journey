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


def test_sample_legs_exist():
    for name in ("00-sample-curl.md", "00-sample-fe.md"):
        assert (ROOT / name).is_file()


def test_sample_runs_have_verdict_and_evidence():
    for run in ("00-sample-curl", "00-sample-fe"):
        run_dir = ROOT / "runs" / run
        verdict = run_dir / "verdict.md"
        assert verdict.is_file(), f"{run} missing verdict.md"
        evidence = sorted(run_dir.glob("*.txt"))
        assert evidence, f"{run} has no evidence files"
        for i, f in enumerate(evidence, start=1):
            assert f.name.startswith(f"{i:02d}_"), (
                f"{run} evidence not numbered in run order: {f.name}"
            )
        # verdict must reference every evidence file
        text = verdict.read_text()
        for f in evidence:
            assert f.name in text, f"{run} verdict does not reference {f.name}"


def test_no_evidence_subdirectory():
    for run in ("00-sample-curl", "00-sample-fe"):
        assert not (ROOT / "runs" / run / "evidence").exists(), f"{run} must not have an evidence/ dir"


def test_sample_script_referenced():
    script = ROOT / "scripts" / "00-sample-curl-version.sh"
    assert script.is_file()
    evidence = (ROOT / "runs" / "00-sample-curl" / "02_access-other-user-data.txt").read_text()
    assert "scripts/00-sample-curl-version.sh" in evidence


def test_no_root_agents_md():
    # This repo carries README.md only; AGENTS.md lives in templates/.
    assert not (ROOT / "AGENTS.md").exists()


def test_operating_skill_states_tdd_workflow():
    skill = " ".join((ROOT / "templates/SKILL.md").read_text().split())
    for phrase in (
        "agentic TDD", "established acceptance criteria", "before changing",
        "genuine red baseline", "INCONCLUSIVE", "same scoped assertions",
        "PR or ticket evidence", "frontend discovery", "method, URL", "Redact cookies",
        "prewritten, locked", "99_restore.md",
    ):
        assert phrase in skill, f"operating skill missing {phrase!r}"


def test_installer_explains_tdd_and_reads_operating_skill():
    skill = (ROOT / "SKILL.md").read_text()
    for phrase in ("TDD", "before changing the implementation", "PR or ticket", "read it"):
        assert phrase in skill, f"installer missing {phrase!r}"


def test_both_skills_require_established_acceptance_criteria():
    for path in (ROOT / "SKILL.md", ROOT / "templates/SKILL.md"):
        skill = " ".join(path.read_text().split()).lower()
        for phrase in (
            "established acceptance criteria",
            "ask the user for",
            "almost impossible to proceed without",
            "how they want to proceed",
        ):
            assert phrase in skill, f"{path.name} missing {phrase!r}"
        assert "derive product outcomes" not in skill


def test_operating_skill_does_not_offer_acceptance_criteria_help():
    skill = " ".join((ROOT / "templates/SKILL.md").read_text().split()).lower()
    assert "do not offer to help establish" in skill
    assert "do not propose a methodology" in skill
    assert "do not invent or infer" in skill


def test_tdd_skills_keep_implementation_and_pr_work_outside_scope():
    for path in (ROOT / "SKILL.md", ROOT / "templates/SKILL.md"):
        skill = " ".join(path.read_text().split()).lower()
        for phrase in (
            "facilitate implementation",
            "may be reused as pr or ticket evidence",
            "implementation and pr management are outside the skill",
        ):
            assert phrase in skill, f"{path.name} missing {phrase!r}"
        assert "make the implementation change" not in skill
        assert "use the run outputs as the pr/ticket" not in skill
