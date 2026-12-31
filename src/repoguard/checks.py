"""Repository checks and deterministic scoring."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Finding:
    key: str
    title: str
    status: str
    points: int
    maximum: int
    detail: str
    recommendation: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


CHECKS: tuple[tuple[str, str, tuple[str, ...], int, str, str], ...] = (
    ("readme", "Project overview", ("README.md", "README.rst", "README"), 15,
     "Add a README explaining what the project does, how to install it, and how to use it.",
     "A clear README helps users evaluate and adopt the project."),
    ("license", "Open-source license", ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"), 15,
     "Choose and add an appropriate open-source license.",
     "A license tells users what they are allowed to do with the code."),
    ("tests", "Automated tests", ("tests", "test"), 15,
     "Add automated tests and document how to run them.",
     "Tests make changes safer and help contributors verify behavior."),
    ("ci", "Continuous integration", (".github/workflows", ".gitlab-ci.yml", "azure-pipelines.yml"), 10,
     "Add a CI workflow that runs tests on proposed changes.",
     "Continuous integration catches regressions before changes are merged."),
    ("contributing", "Contribution guide", ("CONTRIBUTING.md",), 10,
     "Explain how to report bugs, propose changes, and run checks locally.",
     "A contribution guide lowers the barrier for new contributors."),
    ("security", "Security policy", ("SECURITY.md",), 10,
     "Add a private vulnerability-reporting process and supported-version policy.",
     "A security policy gives researchers a responsible disclosure path."),
    ("code_of_conduct", "Code of conduct", ("CODE_OF_CONDUCT.md",), 5,
     "Adopt a community code of conduct and explain how concerns are handled.",
     "Community expectations help keep collaboration welcoming."),
    ("changelog", "Release notes", ("CHANGELOG.md", "CHANGES.md"), 5,
     "Maintain a changelog describing notable user-facing changes.",
     "Release notes help users understand what changed between versions."),
    ("gitignore", "Ignore generated files", (".gitignore",), 5,
     "Add a .gitignore for caches, virtual environments, and local secrets.",
     "Ignoring generated files keeps commits focused and reduces accidental leaks."),
    ("examples", "Usage examples", ("examples", "docs/examples"), 10,
     "Provide small, runnable examples for common workflows.",
     "Examples help users get started without reverse-engineering the code."),
)


def _exists(root: Path, candidates: tuple[str, ...]) -> bool:
    return any((root / candidate).exists() for candidate in candidates)


def audit_repository(path: str | Path) -> dict[str, object]:
    """Audit a local repository directory without modifying its contents."""
    root = Path(path).expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Directory does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Not a directory: {root}")

    findings: list[Finding] = []
    for key, title, candidates, points, recommendation, detail in CHECKS:
        present = _exists(root, candidates)
        findings.append(Finding(
            key=key,
            title=title,
            status="pass" if present else "missing",
            points=points if present else 0,
            maximum=points,
            detail=("Found: " + ", ".join(name for name in candidates if (root / name).exists()))
                   if present else detail,
            recommendation="No action needed." if present else recommendation,
        ))

    score = sum(item.points for item in findings)
    maximum = sum(item.maximum for item in findings)
    return {
        "schema_version": 1,
        "repository": root.name,
        "path": str(root),
        "score": score,
        "maximum_score": maximum,
        "percentage": round(score / maximum * 100) if maximum else 0,
        "findings": [item.to_dict() for item in findings],
        "limitations": [
            "This is a local file-presence audit, not a security scan.",
            "A passing check does not verify the quality or correctness of a file.",
            "The score is a guidance signal, not an industry certification or ranking.",
        ],
    }
