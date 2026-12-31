"""Human- and machine-readable report renderers."""

from __future__ import annotations

import json
from typing import Any


def to_json(report: dict[str, Any]) -> str:
    return json.dumps(report, indent=2, sort_keys=True) + "\n"


def to_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"# RepoGuard report: {report['repository']}",
        "",
        f"**Health score:** {report['score']}/{report['maximum_score']} ({report['percentage']}%)",
        "",
        "| Check | Status | Points | Details |",
        "|---|---:|---:|---|",
    ]
    for item in report["findings"]:
        detail = str(item["detail"]).replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {item['title']} | {item['status']} | {item['points']}/{item['maximum']} | {detail} |")
    lines += ["", "## Recommended next steps", ""]
    missing = [item for item in report["findings"] if item["status"] == "missing"]
    if missing:
        lines.extend(f"- **{item['title']}:** {item['recommendation']}" for item in missing)
    else:
        lines.append("- All file-presence checks passed. Review the limitations below.")
    lines += ["", "## Limitations", ""]
    lines.extend(f"- {limitation}" for limitation in report["limitations"])
    lines.append("")
    return "\n".join(lines)
