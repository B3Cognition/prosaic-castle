"""Workflow contracts for retained checks and opt-in fork publishing."""

from pathlib import Path
import shlex

import yaml


ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github/workflows"


def _castle_installs(workflow):
    document = yaml.safe_load((WORKFLOWS / workflow).read_text())
    installs = {}
    for name, job in document["jobs"].items():
        for step in job["steps"]:
            for line in step.get("run", "").splitlines():
                command = shlex.split(line)
                if command[:3] == ["pip", "install", "-e"]:
                    source = command[3]
                    if source == "." or source.startswith(".["):
                        installs[name] = source
    return installs


def test_retained_platform_suites_install_legacy_dependencies():
    assert _castle_installs("ci.yml") == {
        "test-linux": ".[dev,legacy]",
        "test-windows": ".[dev,legacy]",
        "test-macos": ".[dev,legacy]",
    }


def test_retained_research_suites_install_legacy_dependencies():
    assert _castle_installs("research-info-theory.yml") == {
        "unit-and-integration": ".[legacy]",
        "reproducibility-tier4": ".[legacy]",
    }


def test_fork_publishing_requires_explicit_manual_opt_in():
    assert (WORKFLOWS / "publish.yml.disabled").is_file()
    workflow = yaml.load((WORKFLOWS / "publish.yml").read_text(), Loader=yaml.BaseLoader)
    assert set(workflow["on"]) == {"workflow_dispatch"}
    inputs = workflow["on"]["workflow_dispatch"]["inputs"]
    assert inputs["tag"]["required"] == "true"
    assert inputs["publish"]["type"] == "boolean"
    assert inputs["publish"]["default"] == "false"
    assert workflow["permissions"] == {"contents": "read"}
    build = workflow["jobs"]["build"]
    publish = workflow["jobs"]["publish"]
    assert build["if"] == "github.ref == 'refs/heads/main'"
    assert publish["if"] == "inputs.publish"
    assert publish["needs"] == "build"
    assert publish["environment"] == "${{ matrix.environment }}"
    assert publish["permissions"] == {"id-token": "write"}

    publishers = []
    for path in (*WORKFLOWS.glob("*.yml"), *WORKFLOWS.glob("*.yaml")):
        workflow = yaml.safe_load(path.read_text())
        for name, job in workflow.get("jobs", {}).items():
            for step in job.get("steps", []):
                if step.get("uses", "").startswith("pypa/gh-action-pypi-publish"):
                    publishers.append((path.name, name))
    assert publishers == [("publish.yml", "publish")]


def test_publisher_targets_only_the_worker_and_lab_adapter():
    workflow = yaml.safe_load((WORKFLOWS / "publish.yml").read_text())
    build = workflow["jobs"]["build"]
    projects = build["strategy"]["matrix"]["include"]
    assert {row["distribution"]: row["project"] for row in projects} == {
        "prosaic-castle": ".",
        "b3-prosaic-memory-castle": "adapters/prosaic",
    }
    publish = workflow["jobs"]["publish"]
    publishers = publish["strategy"]["matrix"]["include"]
    assert {row["distribution"]: row["environment"] for row in publishers} == {
        "prosaic-castle": "pypi-worker",
        "b3-prosaic-memory-castle": "pypi-adapter",
    }
