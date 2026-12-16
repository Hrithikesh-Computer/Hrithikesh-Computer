from __future__ import annotations

import argparse
import json
import os
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Literal
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

OWNER = "Hrithikesh-Computer"
API_ROOT = "https://api.github.com"
SECURITY_MAX_AGE = timedelta(days=14)
HealthState = Literal["PASS", "FAIL", "UNKNOWN"]


@dataclass(frozen=True)
class Repository:
    name: str
    ci_workflow: str | None
    security_workflow: str | None


@dataclass(frozen=True)
class CheckResult:
    state: HealthState
    detail: str
    run_url: str | None = None
    checked_at: str | None = None


@dataclass(frozen=True)
class RepositoryResult:
    name: str
    ci: CheckResult
    security: CheckResult


REPOSITORIES = (
    Repository("Hrithikesh-Computer", None, None),
    Repository(
        "hard-problems-polya",
        ".github/workflows/python-tests.yml",
        ".github/workflows/security.yml",
    ),
    Repository(
        "median-two-sorted-arrays-polya",
        ".github/workflows/tests.yml",
        ".github/workflows/security.yml",
    ),
    Repository(
        "llm-api-resilience",
        ".github/workflows/security.yml",
        ".github/workflows/security.yml",
    ),
    Repository(
        "agentic-ai-reliability-handbook",
        ".github/workflows/ci.yml",
        ".github/workflows/security.yml",
    ),
)


class GitHubAPIError(RuntimeError):
    pass


def fetch_json(url: str) -> dict[str, Any]:
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "portfolio-repository-health",
        },
    )
    try:
        with urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        raise GitHubAPIError(
            f"GitHub API returned HTTP {error.code} for {url}"
        ) from error
    except (URLError, TimeoutError) as error:
        raise GitHubAPIError(f"GitHub API request failed for {url}: {error}") from error
    except json.JSONDecodeError as error:
        raise GitHubAPIError(f"GitHub API returned invalid JSON for {url}") from error


def parse_timestamp(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def classify_workflow(
    workflow_path: str | None,
    runs: list[dict[str, Any]],
    *,
    head_sha: str,
    now: datetime,
    stale_after: timedelta | None = None,
) -> CheckResult:
    if workflow_path is None:
        return CheckResult("UNKNOWN", "workflow not configured")

    matching_runs = [run for run in runs if run.get("path") == workflow_path]
    if not matching_runs:
        return CheckResult("UNKNOWN", "no run found for the default branch")

    latest = max(matching_runs, key=lambda run: parse_timestamp(run["created_at"]))
    run_time = parse_timestamp(latest["created_at"])
    checked_at = run_time.date().isoformat()
    run_url = latest.get("html_url")

    if latest.get("head_sha") != head_sha:
        return CheckResult(
            "UNKNOWN",
            f"run is for an older default-branch commit ({latest.get('head_sha', 'unknown')[:7]})",
            run_url,
            checked_at,
        )

    if stale_after is not None and now - run_time > stale_after:
        return CheckResult(
            "UNKNOWN",
            f"latest run is older than {stale_after.days} days",
            run_url,
            checked_at,
        )

    if latest.get("status") != "completed":
        return CheckResult(
            "UNKNOWN",
            f"latest run is {latest.get('status', 'not completed')}",
            run_url,
            checked_at,
        )

    conclusion = latest.get("conclusion")
    if conclusion == "success":
        return CheckResult(
            "PASS", "passed on the current default-branch commit", run_url, checked_at
        )
    if conclusion is None:
        return CheckResult(
            "UNKNOWN", "completed run has no conclusion", run_url, checked_at
        )
    return CheckResult(
        "FAIL", f"latest run concluded {conclusion}", run_url, checked_at
    )


def repository_result(repository: Repository, now: datetime) -> RepositoryResult:
    if repository.ci_workflow is None and repository.security_workflow is None:
        return RepositoryResult(
            repository.name,
            classify_workflow(None, [], head_sha="", now=now),
            classify_workflow(None, [], head_sha="", now=now),
        )

    base_url = f"{API_ROOT}/repos/{OWNER}/{repository.name}"
    metadata = fetch_json(base_url)
    branch = metadata["default_branch"]
    branch_url = f"{base_url}/branches/{quote(branch, safe='')}"
    head_sha = fetch_json(branch_url)["commit"]["sha"]
    query = urlencode({"branch": branch, "per_page": 100})
    runs = fetch_json(f"{base_url}/actions/runs?{query}")["workflow_runs"]

    ci = classify_workflow(
        repository.ci_workflow,
        runs,
        head_sha=head_sha,
        now=now,
    )
    security = classify_workflow(
        repository.security_workflow,
        runs,
        head_sha=head_sha,
        now=now,
        stale_after=SECURITY_MAX_AGE,
    )
    return RepositoryResult(repository.name, ci, security)


def overall_state(results: tuple[RepositoryResult, ...]) -> HealthState:
    states = [
        check.state for result in results for check in (result.ci, result.security)
    ]
    if not states:
        return "UNKNOWN"
    if "FAIL" in states:
        return "FAIL"
    if all(state == "PASS" for state in states):
        return "PASS"
    return "UNKNOWN"


def format_check(check: CheckResult) -> str:
    label = f"**{check.state}** - {check.detail}"
    if check.checked_at:
        label += f" ({check.checked_at})"
    if check.run_url:
        return f"[{label}]({check.run_url})"
    return label


def render_report(results: tuple[RepositoryResult, ...], checked_at: datetime) -> str:
    overall = overall_state(results)
    rows = [
        "| Repository | CI | Security | Overall |",
        "|---|---|---|---|",
    ]
    for result in results:
        state = overall_state((result,))
        rows.append(
            f"| [{result.name}](https://github.com/{OWNER}/{result.name}) "
            f"| {format_check(result.ci)} | {format_check(result.security)} | "
            f"**{state}** |"
        )

    return "\n".join(
        [
            "# Portfolio repository health",
            "",
            f"**Overall status: {overall}**  ",
            f"Checked: {checked_at.astimezone(timezone.utc).isoformat()}",
            "",
            (
                "A repository is healthy only when both checks pass. CI must pass on "
                "the current default-branch commit. Security must pass on that commit "
                "within the last 14 days. Missing, stale, or in-progress checks are "
                "reported as `UNKNOWN`, never as healthy."
            ),
            "",
            *rows,
            "",
            "Notes:",
            (
                "- `llm-api-resilience` uses its Security workflow for both columns; "
                "that workflow also runs tests and quality checks."
            ),
            (
                "- The profile repository currently has no CI or Security workflow, "
                "so those checks remain `UNKNOWN` until configured."
            ),
            "",
        ]
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check CI and security health across portfolio repositories."
    )
    parser.add_argument(
        "--output", type=Path, help="Write the Markdown report to this path."
    )
    args = parser.parse_args()

    now = datetime.now(timezone.utc)
    results = []
    for repository in REPOSITORIES:
        try:
            results.append(repository_result(repository, now))
        except GitHubAPIError as error:
            unknown = CheckResult("UNKNOWN", str(error))
            results.append(RepositoryResult(repository.name, unknown, unknown))

    report = render_report(tuple(results), now)
    print(report, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8")
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with Path(summary_path).open("a", encoding="utf-8") as summary:
            summary.write(report)

    return 0 if overall_state(tuple(results)) == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
