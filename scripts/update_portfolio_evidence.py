from __future__ import annotations

import json
import re
import subprocess
from datetime import date
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

LEDGER = "docs/EVIDENCE.md"
START = "<!-- evidence-snapshot:start -->"
END = "<!-- evidence-snapshot:end -->"
ORG = "Hrithikesh-Computer"
PROJECTS = (
    {
        "repo": "hard-problems-polya",
        "claim": "Structured problem-solving and automated repository checks",
        "maturity": "L1",
    },
    {
        "repo": "median-two-sorted-arrays-polya",
        "claim": "Contract-focused algorithm variants and differential tests",
        "maturity": "L1",
    },
    {
        "repo": "llm-api-resilience",
        "claim": "Public repository with bounded local LLM API boundary evidence",
        "maturity": "L1",
    },
    {
        "repo": "agentic-ai-reliability-handbook",
        "claim": "Bounded local agent-system reliability evidence; no deployed system claimed",
        "maturity": "L2",
    },
)


def fetch(url: str) -> str:
    request = Request(url, headers={"User-Agent": "portfolio-evidence-refresh"})
    with urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def latest_default_branch(repo: str) -> str:
    metadata = json.loads(fetch(f"https://api.github.com/repos/{ORG}/{repo}"))
    return metadata["default_branch"]


def source_ledger(repo: str) -> tuple[str, str]:
    local_repo = Path(__file__).resolve().parents[2] / repo
    local_ledger = local_repo / LEDGER
    if local_ledger.is_file():
        branch_result = subprocess.run(
            ["git", "-C", str(local_repo), "branch", "--show-current"],
            capture_output=True,
            check=True,
            text=True,
        )
        return local_ledger.read_text(encoding="utf-8"), branch_result.stdout.strip()

    branch = latest_default_branch(repo)
    branch_path = quote(branch, safe="")
    source = f"https://raw.githubusercontent.com/{ORG}/{repo}/{branch_path}/{LEDGER}"
    return fetch(source), branch


def evidence_rows(markdown: str) -> dict[str, tuple[str, str]]:
    start = markdown.index("<!-- evidence-status:start -->")
    end = markdown.index("<!-- evidence-status:end -->", start)
    rows: dict[str, tuple[str, str]] = {}
    for line in markdown[start:end].splitlines():
        if not line.startswith("|"):
            continue
        columns = [column.strip() for column in line.strip("|").split("|")]
        if len(columns) == 3 and columns[0] in {"Tests", "Coverage", "Ruff", "Dependency audit"}:
            rows[columns[0]] = (columns[1], columns[2])
    expected = {"Tests", "Coverage", "Ruff", "Dependency audit"}
    if rows.keys() != expected:
        raise ValueError(f"Evidence status table is incomplete: {sorted(rows)}")
    return rows


def markdown_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def public_project_rows() -> tuple[list[str], list[str]]:
    claim_rows = []
    status_rows = []
    for project in PROJECTS:
        repo = project["repo"]
        if repo == "llm-api-resilience":
            ledger, branch = source_ledger(repo)
            statuses = evidence_rows(ledger)
            verified_dates = [
                value[1]
                for value in statuses.values()
                if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value[1])
            ]
            last_verified = max(verified_dates) if verified_dates else "Not reported"
            claim_rows.append(
                f"| {repo} | {project['claim']} | [public repository](https://github.com/{ORG}/{repo}) | "
                f"{project['maturity']} | {last_verified} local |"
            )
            status_rows.append(
                "| "
                + " | ".join(
                    [
                        repo,
                        *(markdown_cell(statuses[name][0]) for name in ("Tests", "Coverage", "Ruff", "Dependency audit")),
                        f"{last_verified} local",
                    ]
                )
                + " |"
            )
            continue

        ledger, branch = source_ledger(repo)
        statuses = evidence_rows(ledger)
        verified_dates = [
            value[1]
            for value in statuses.values()
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value[1])
        ]
        last_verified = max(verified_dates) if verified_dates else "Not reported"
        evidence_link = f"https://github.com/{ORG}/{repo}/blob/{branch}/docs/EVIDENCE.md"
        claim_rows.append(
            f"| {repo} | {project['claim']} | [ledger]({evidence_link}) | {project['maturity']} | {last_verified} |"
        )
        status_rows.append(
            "| "
            + " | ".join(
                [
                    repo,
                    *(markdown_cell(statuses[name][0]) for name in ("Tests", "Coverage", "Ruff", "Dependency audit")),
                    last_verified,
                ]
            )
            + " |"
        )
    return claim_rows, status_rows


def main() -> None:
    ledger_path = Path(__file__).resolve().parents[1] / "docs" / "EVIDENCE.md"
    document = ledger_path.read_text(encoding="utf-8")
    claim_rows, status_rows = public_project_rows()
    replacement = (
        "\n"
        + "| Project | Portfolio claim | Evidence | Maturity | Last verified |"
        + "\n|---|---|---|---:|---|"
        + "\n"
        + "\n".join(claim_rows)
        + "\n\n"
        + "## Latest automated checks\n\n"
        + "| Project | Tests | Coverage | Ruff | Dependency audit | Last verified |"
        + "\n|---|---|---|---|---|---|"
        + "\n"
        + "\n".join(status_rows)
        + f"\n\nPublic ledger aggregation refreshed: {date.today().isoformat()}."
        + "\n"
    )
    start = document.index(START) + len(START)
    end = document.index(END, start)
    ledger_path.write_text(document[:start] + replacement + document[end:], encoding="utf-8")


if __name__ == "__main__":
    main()
