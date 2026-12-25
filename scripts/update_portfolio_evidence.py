from __future__ import annotations

import json
import os
import re
from datetime import date, datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
import time
from urllib.parse import quote
from urllib.error import HTTPError, URLError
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
        "repo": "production-agentic-ai",
        "claim": "Bounded local agent-system reliability evidence; no deployed system claimed",
        "maturity": "L2",
    },
)


def retry_delay(headers, attempt: int) -> float:
    """Return a bounded Retry-After or exponential-backoff delay."""
    retry_after = (headers or {}).get("Retry-After")
    if retry_after:
        try:
            return min(30.0, max(0.0, float(retry_after)))
        except (TypeError, ValueError):
            try:
                retry_at = parsedate_to_datetime(retry_after)
                if retry_at.tzinfo is None:
                    retry_at = retry_at.replace(tzinfo=timezone.utc)
                delay = (retry_at - datetime.now(timezone.utc)).total_seconds()
                return min(30.0, max(0.0, delay))
            except (TypeError, ValueError, OverflowError):
                pass
    return min(float(2**attempt), 30.0)


def fetch(url: str) -> str:
    """Fetch a public evidence file with bounded retries for transient failures."""
    headers = {"User-Agent": "portfolio-evidence-refresh"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
        headers["Accept"] = "application/vnd.github+json"
    request = Request(url, headers=headers)
    max_attempts = 5
    for attempt in range(max_attempts):
        try:
            with urlopen(request, timeout=30) as response:
                return response.read().decode("utf-8")
        except HTTPError as error:
            if error.code not in {429, 500, 502, 503, 504} or attempt == max_attempts - 1:
                raise
            delay = retry_delay(error.headers, attempt)
            error.close()
        except URLError:
            if attempt == max_attempts - 1:
                raise
            delay = min(float(2**attempt), 30.0)
        time.sleep(delay)
    raise RuntimeError("Unreachable retry state")


def latest_default_branch(repo: str) -> str:
    metadata = json.loads(fetch(f"https://api.github.com/repos/{ORG}/{repo}"))
    return metadata["default_branch"]


def source_ledger(repo: str) -> tuple[str, str]:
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
                    branch,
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
        + "## Source-ledger check snapshots\n\n"
        + "The following results are copied from each repository's evidence ledger on its current default branch. "
        + "Those ledger rows do not include the exact command, runtime, or source commit SHA, so they are recorded "
        + "as published local snapshots, not independently reproducible results or proof of a remote CI run. "
        + "See the dated verification record below for SHA-pinned CI status and local reruns.\n\n"
        + "| Project | Source branch | Ledger-reported tests | Ledger-reported coverage | Ruff | Dependency audit | Ledger date |"
        + "\n|---|---|---|---|---|---|---|"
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
