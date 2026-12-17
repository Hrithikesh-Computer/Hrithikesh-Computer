from __future__ import annotations

import unittest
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


if __name__ == "__main__":
    unittest.main()
