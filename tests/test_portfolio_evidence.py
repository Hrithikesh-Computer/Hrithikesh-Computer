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


if __name__ == "__main__":
    unittest.main()
