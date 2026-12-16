# Portfolio evidence ledger

This combined ledger distinguishes public repository status from local evidence.
Maturity is scoped to the claim: **L0** proposed; **L1** exercised by local
automated tests; **L2** repeatable, bounded local evidence; **L3** validated in
a representative non-production environment. It does not imply production
readiness. `llm-api-resilience` is public, but its live branch has no evidence
ledger and the latest local changes are not remotely verified.

The public rows are refreshed from repositories' local or default-branch
ledgers by `make evidence`. The LLM repository is public, but its live branch
has no evidence ledger and no configured workflow; the row uses local evidence
and is labeled accordingly. Since this work has not been pushed, the dates
below are local verification results; no remote scheduled run is claimed.

<!-- evidence-snapshot:start -->
| Project | Portfolio claim | Evidence | Maturity | Last verified |
|---|---|---|---:|---|
| hard-problems-polya | Structured problem-solving and automated repository checks | [ledger](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/EVIDENCE.md) | L1 | 2026-12-16 |
| median-two-sorted-arrays-polya | Contract-focused algorithm variants and differential tests | [ledger](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/EVIDENCE.md) | L1 | 2026-12-16 |
| llm-api-resilience | Public repository with bounded local LLM API boundary evidence | [public repository](https://github.com/Hrithikesh-Computer/llm-api-resilience) | L1 | 2026-12-16 local |
| agentic-ai-reliability-handbook | Bounded local agent-system reliability evidence; no deployed system claimed | [ledger](https://github.com/Hrithikesh-Computer/agentic-ai-reliability-handbook/blob/main/docs/EVIDENCE.md) | L2 | 2026-12-16 |

## Latest automated checks

| Project | Tests | Coverage | Ruff | Dependency audit | Last verified |
|---|---|---|---|---|---|
| hard-problems-polya | 203 passed in 15.21s | 82.69% statement coverage | PASS | PASS | 2026-12-16 |
| median-two-sorted-arrays-polya | 71 passed in 0.59s | not configured (pytest-cov unavailable) | PASS | PASS | 2026-12-16 |
| llm-api-resilience | 44 passed in 0.42s | not configured (pytest-cov unavailable) | PASS | PASS | 2026-12-16 local |
| agentic-ai-reliability-handbook | 311 passed, 8 xfailed, 111 warnings in 61.25s (0:01:01) | 90.17% statement coverage | PASS | PASS | 2026-12-16 |

Public ledger aggregation refreshed: 2026-12-16.
<!-- evidence-snapshot:end -->

## Portfolio architecture claim

| Claim | Evidence | Maturity | Last verified |
|---|---|---:|---|
| The portfolio diagram is a narrative from problem-solving practice through contract study to reliability research; it does not represent runtime dependencies or an integrated data pipeline. | [portfolio diagram source](portfolio-ecosystem.mmd), [profile README](../README.md#architecture-of-the-portfolio) | L0 | 2026-12-16; conceptual narrative reviewed |
| Repository setup, descriptions, topics, pin order, and social artwork are documented as approval-required portfolio settings rather than claimed GitHub state. | [repository setup checklist](REPOSITORY-SETUP.md), [draft social artwork](../assets/portfolio-social-preview.svg), [profile README](../README.md) | L0 | 2026-12-16; local setup plan reviewed, GitHub settings not changed |
