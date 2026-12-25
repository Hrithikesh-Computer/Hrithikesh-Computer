from __future__ import annotations

import io
import unittest
from urllib.error import HTTPError
from unittest.mock import patch

from scripts import update_portfolio_evidence


class SourceLedgerTests(unittest.TestCase):
    def test_source_ledger_always_uses_public_default_branch(self) -> None:
        with (
            patch.object(
                update_portfolio_evidence,
                "latest_default_branch",
                return_value="release/stable",
            ),
            patch.object(
                update_portfolio_evidence, "fetch", return_value="public ledger"
            ) as fetch,
        ):
            content, branch = update_portfolio_evidence.source_ledger("example")

        self.assertEqual(content, "public ledger")
        self.assertEqual(branch, "release/stable")
        fetch.assert_called_once_with(
            "https://raw.githubusercontent.com/"
            "Hrithikesh-Computer/example/release%2Fstable/docs/EVIDENCE.md"
        )

    def test_snapshot_rows_include_source_branch_and_default_branch_ledger_link(self) -> None:
        ledger = """<!-- evidence-status:start -->
| Check | Result | Last verified |
|---|---|---|
| Tests | 1 passed | 2026-12-17 |
| Coverage | not measured | 2026-12-17 |
| Ruff | PASS | 2026-12-17 |
| Dependency audit | unavailable | 2026-12-17 |
<!-- evidence-status:end -->"""
        with patch.object(
            update_portfolio_evidence,
            "source_ledger",
            return_value=(ledger, "release/stable"),
        ):
            claim_rows, status_rows = update_portfolio_evidence.public_project_rows()

        self.assertIn(
            "[ledger](https://github.com/Hrithikesh-Computer/"
            "hard-problems-polya/blob/release/stable/docs/EVIDENCE.md)",
            claim_rows[0],
        )
        self.assertIn("| hard-problems-polya | release/stable | 1 passed |", status_rows[0])


class FetchRetryTests(unittest.TestCase):
    def test_fetch_authenticates_github_api_requests_when_token_is_available(self) -> None:
        with (
            patch.dict("os.environ", {"GITHUB_TOKEN": "test-token"}),
            patch(
                "scripts.update_portfolio_evidence.urlopen",
                return_value=io.BytesIO(b"{}"),
            ) as urlopen,
        ):
            update_portfolio_evidence.fetch("https://api.github.com/repos/example")

        request = urlopen.call_args.args[0]
        self.assertEqual(request.get_header("Authorization"), "Bearer test-token")
        self.assertEqual(request.get_header("Accept"), "application/vnd.github+json")

    def test_fetch_retries_transient_503_responses_before_succeeding(self) -> None:
        failures = [
            HTTPError(
                "https://raw.githubusercontent.com/example/ledger",
                503,
                "Backend.max_conn reached",
                {},
                io.BytesIO(b"temporary backend saturation"),
            )
            for _ in range(4)
        ]
        with (
            patch(
                "scripts.update_portfolio_evidence.urlopen",
                side_effect=[*failures, io.BytesIO(b"ledger")],
            ) as urlopen,
            patch("scripts.update_portfolio_evidence.time.sleep") as sleep,
        ):
            result = update_portfolio_evidence.fetch(
                "https://raw.githubusercontent.com/example/ledger"
            )

        self.assertEqual(result, "ledger")
        self.assertEqual(urlopen.call_count, 5)
        self.assertEqual(
            [call.args[0] for call in sleep.call_args_list],
            [1.0, 2.0, 4.0, 8.0],
        )

    def test_fetch_honors_retry_after_delay_seconds(self) -> None:
        failure = HTTPError(
            "https://api.github.com/repos/example",
            429,
            "Too Many Requests",
            {"Retry-After": "2"},
            io.BytesIO(b"rate limited"),
        )
        with (
            patch(
                "scripts.update_portfolio_evidence.urlopen",
                side_effect=[failure, io.BytesIO(b"{}")],
            ),
            patch("scripts.update_portfolio_evidence.time.sleep") as sleep,
        ):
            result = update_portfolio_evidence.fetch(
                "https://api.github.com/repos/example"
            )

        self.assertEqual(result, "{}")
        sleep.assert_called_once_with(2.0)

    def test_fetch_does_not_retry_non_transient_http_errors(self) -> None:
        missing = HTTPError(
            "https://raw.githubusercontent.com/example/missing",
            404,
            "Not Found",
            {},
            io.BytesIO(b"missing"),
        )
        with patch(
            "scripts.update_portfolio_evidence.urlopen",
            side_effect=missing,
        ) as urlopen:
            with self.assertRaises(HTTPError):
                update_portfolio_evidence.fetch(
                    "https://raw.githubusercontent.com/example/missing"
                )

        urlopen.assert_called_once()


if __name__ == "__main__":
    unittest.main()
