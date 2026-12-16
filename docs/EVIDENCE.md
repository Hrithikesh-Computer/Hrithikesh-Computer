# Portfolio evidence ledger

This combined ledger distinguishes public repository status from local evidence.
Maturity is scoped to the claim: **L0** proposed; **L1** exercised by local
automated tests; **L2** repeatable, bounded local evidence; **L3** validated in
a representative non-production environment. It does not imply production
readiness. `llm-api-resilience` is public, but its live branch has no evidence
ledger and the latest local changes are not remotely verified.

The rows are refreshed from each repository's public default-branch ledger by
`make evidence`. A non-default local checkout is not substituted for public
evidence. Local test results and remote workflow status are separate claims.

<!-- evidence-snapshot:start -->
| Project | Portfolio claim | Evidence | Maturity | Last verified |
|---|---|---|---:|---|
| hard-problems-polya | Structured problem-solving and automated repository checks | [ledger](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/EVIDENCE.md) | L1 | 2026-12-16 |
| median-two-sorted-arrays-polya | Contract-focused algorithm variants and differential tests | [ledger](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/EVIDENCE.md) | L1 | 2026-12-16 |
| llm-api-resilience | Public repository with bounded local LLM API boundary evidence | [ledger](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md) | L1 | 2026-12-16 |
| production-agentic-ai | Bounded local agent-system reliability evidence; no deployed system claimed | [ledger](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md) | L2 | 2026-12-17 |

## Latest automated checks

| Project | Tests | Coverage | Ruff | Dependency audit | Last verified |
|---|---|---|---|---|---|
| hard-problems-polya | 203 passed in 15.21s | 82.69% statement coverage | PASS | PASS | 2026-12-16 |
| median-two-sorted-arrays-polya | 71 passed in 1.00s | not configured (pytest-cov unavailable) | PASS | PASS | 2026-12-16 |
| llm-api-resilience | 44 passed in 0.35s | not configured (pytest-cov unavailable) | PASS | PASS | 2026-12-16 |
| production-agentic-ai | 315 passed, 8 xfailed, 111 warnings in 59.14s | 79.28% statement coverage | PASS | PASS (Python 3.14) | 2026-12-17 |

Public ledger aggregation refreshed: 2026-12-17.
<!-- evidence-snapshot:end -->

## Portfolio architecture claim

| Claim | Evidence | Maturity | Last verified |
|---|---|---:|---|
| The portfolio diagram is a narrative from problem-solving practice through contract study to reliability research; it does not represent runtime dependencies or an integrated data pipeline. | [portfolio diagram source](portfolio-ecosystem.mmd), [profile README](../README.md#architecture-of-the-portfolio) | L0 | 2026-12-16; conceptual narrative reviewed |
| Repository setup, descriptions, topics, pin order, and social artwork are documented as approval-required portfolio settings rather than claimed GitHub state. | [repository setup checklist](REPOSITORY-SETUP.md), [draft social artwork](../assets/portfolio-social-preview.svg), [profile README](../README.md) | L0 | 2026-12-16; local setup plan reviewed, GitHub settings not changed |
