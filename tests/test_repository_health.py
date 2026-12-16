from __future__ import annotations

import unittest
from datetime import datetime, timedelta, timezone

from scripts.check_repository_health import (
    CheckResult,
    REPOSITORIES,
    RepositoryResult,
    classify_workflow,
    overall_state,
)


class ClassifyWorkflowTests(unittest.TestCase):
    def setUp(self) -> None:
        self.now = datetime(2026, 12, 16, tzinfo=timezone.utc)
        self.run = {
            "path": ".github/workflows/ci.yml",
            "head_sha": "current",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2026-12-15T00:00:00Z",
            "html_url": "https://github.com/example/repo/actions/runs/1",
        }

    def classify(
        self,
        run: dict[str, str] | None = None,
        *,
        stale_after: timedelta | None = None,
    ) -> CheckResult:
        return classify_workflow(
            ".github/workflows/ci.yml",
            [self.run if run is None else run],
            head_sha="current",
            now=self.now,
            stale_after=stale_after,
        )

    def test_passing_current_run_is_healthy(self) -> None:
        self.assertEqual(self.classify().state, "PASS")

    def test_missing_workflow_is_unknown(self) -> None:
        result = classify_workflow(None, [], head_sha="current", now=self.now)
        self.assertEqual(result.state, "UNKNOWN")

    def test_missing_run_is_unknown(self) -> None:
        result = classify_workflow(
            ".github/workflows/ci.yml", [], head_sha="current", now=self.now
        )
        self.assertEqual(result.state, "UNKNOWN")

    def test_run_for_old_commit_is_unknown(self) -> None:
        result = self.classify({**self.run, "head_sha": "old"})
        self.assertEqual(result.state, "UNKNOWN")

    def test_non_successful_current_run_fails(self) -> None:
        result = self.classify({**self.run, "conclusion": "failure"})
        self.assertEqual(result.state, "FAIL")

    def test_stale_security_run_is_unknown(self) -> None:
        result = self.classify(
            {
                **self.run,
                "created_at": "2026-11-30T00:00:00Z",
            },
            stale_after=timedelta(days=14),
        )
        self.assertEqual(result.state, "UNKNOWN")

    def test_in_progress_run_is_unknown(self) -> None:
        result = self.classify({**self.run, "status": "in_progress"})
        self.assertEqual(result.state, "UNKNOWN")


class OverallStateTests(unittest.TestCase):
    def test_empty_repository_list_is_not_healthy(self) -> None:
        self.assertEqual(overall_state(()), "UNKNOWN")

    def test_unknown_prevents_healthy_status(self) -> None:
        result = RepositoryResult(
            "example",
            CheckResult("PASS", "passed"),
            CheckResult("UNKNOWN", "no run"),
        )
        self.assertEqual(overall_state((result,)), "UNKNOWN")

    def test_any_failure_fails_overall_status(self) -> None:
        result = RepositoryResult(
            "example",
            CheckResult("PASS", "passed"),
            CheckResult("FAIL", "failed"),
        )
        self.assertEqual(overall_state((result,)), "FAIL")

    def test_profile_repository_has_real_ci_and_security_workflows(self) -> None:
        profile = REPOSITORIES[0]

        self.assertEqual(profile.name, "Hrithikesh-Computer")
        self.assertEqual(profile.ci_workflow, ".github/workflows/ci.yml")
        self.assertEqual(profile.security_workflow, ".github/workflows/security.yml")


if __name__ == "__main__":
    unittest.main()
