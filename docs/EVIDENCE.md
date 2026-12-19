# Portfolio evidence ledger

This combined ledger distinguishes public repository status from local evidence.
Maturity is scoped to the claim: **L0** proposed; **L1** exercised by local
automated tests; **L2** repeatable, bounded local evidence; **L3** validated in
a representative non-production environment. It does not imply production
readiness.

The source-ledger snapshots below are fetched from each repository's current
default branch by `make evidence`. Their test rows omit the exact command,
runtime, and commit SHA, so they are retained as source-reported local
observations, not treated as independently reproducible results or remote CI
evidence. The verification record separately identifies default-branch CI
commits and local reruns. Local clones were on non-default branches; their
results are not substituted for tests on `main`.

<!-- evidence-snapshot:start -->
| Project | Portfolio claim | Evidence | Maturity | Last verified |
|---|---|---|---:|---|
| hard-problems-polya | Structured problem-solving and automated repository checks | [ledger](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/EVIDENCE.md) | L1 | 2026-12-17 |
| median-two-sorted-arrays-polya | Contract-focused algorithm variants and differential tests | [ledger](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/EVIDENCE.md) | L1 | 2026-12-17 |
| llm-api-resilience | Public repository with bounded local LLM API boundary evidence | [ledger](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md) | L1 | 2026-12-17 |
| production-agentic-ai | Bounded local agent-system reliability evidence; no deployed system claimed | [ledger](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md) | L2 | 2026-12-17 |

## Source-ledger check snapshots

The following results are copied from each repository's evidence ledger on its current default branch. Those ledger rows do not include the exact command, runtime, or source commit SHA, so they are recorded as published local snapshots, not independently reproducible results or proof of a remote CI run. See the dated verification record below for SHA-pinned CI status and local reruns.

| Project | Source branch | Ledger-reported tests | Ledger-reported coverage | Ruff | Dependency audit | Ledger date |
|---|---|---|---|---|---|---|
| hard-problems-polya | main | 230 passed in 11.30s | 83.89% local statement coverage | PASS | not configured (pip-audit unavailable) | 2026-12-17 |
| median-two-sorted-arrays-polya | main | 86 passed in 0.98s | 94.53% local statement coverage | PASS | PASS | 2026-12-17 |
| llm-api-resilience | main | 234 passed in 0.76s | not measured locally | PASS | PASS | 2026-12-17 |
| production-agentic-ai | main | 352 passed, 1 xfailed in 57.19s | not measured in the latest local rerun | PASS | not configured (pip-audit unavailable) | 2026-12-17 |

Public ledger aggregation source snapshots last refreshed: 2026-12-17. Remote workflow verification refreshed: 2026-12-19. The local source-ledger test and coverage figures above remain historical source-reported snapshots, not new measurements.
<!-- evidence-snapshot:end -->

## Cross-repository verification — collected 2026-12-19 UTC

The following default-branch heads and GitHub Actions results were rechecked on 2026-12-19. Workflow success applies only to the exact commit shown; it does not establish production readiness, live provider compatibility, or external business impact.

| Repository | Inspected default-branch commit | Workflow results |
|---|---|---|
| `production-agentic-ai` | `614eb1a7c72e13404c843253849e8db6945b65ee` | [CI #50485841892](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841892), [Security #50485841676](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841676), [documentation deployment #50485841715](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841715) — success |
| `github-research-visibility` | `e14bedd88047b245f92fa6b8b0d45f14d6ed5307` | [Python CI #50484377022](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50484377022) — success |
| `llm-api-resilience` | `40298052a7a7fda8ce3e6f11b9dab6b39dab16ea` | [Security #50492183129](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50492183129) — success |
| `hard-problems-polya` | `6675e33e738b68865f652b98cfae091958c8ecbc` | [Python Tests #50493497128](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50493497128), [Security #50493497185](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50493497185), [CodeQL #50493497210](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50493497210) — success |
| `median-two-sorted-arrays-polya` | `a29fdf794de02432bf38b15b93600e4a7fb069dd` | [Tests #50492144903](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50492144903), [Security #50492144878](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50492144878) — success |
| `Hrithikesh-Computer` profile | `ad85c80c7db9fe5fd0c06d60d6c5c5ffed44f5ab` | [CI #50481550125](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50481550125), [Security #50481550342](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50481550342) — success |

The earlier Production Agentic AI Markdown-link failure is historical and superseded by the successful CI run above. The local source-ledger snapshots retain their original dates because no new local test execution was performed as part of this remote metadata review.

## Cross-repository verification — collected 2026-12-17 UTC

The four project repositories' default branches were confirmed from GitHub
metadata as `main`. Their current `main` SHAs, commit dates, and matching
workflow runs were checked on 2026-12-17. Source-ledger measurements above are
the projects' locally reported snapshots, not remote CI results. CI values
below come from the linked GitHub Actions runs.

### Current default-branch CI

| Repository | Default branch head (commit time UTC) | Current workflow run on that SHA | Remote CI evidence |
|---|---|---|---|
| production-agentic-ai | `377ed79094141419faeda230c28999092e59aec6` (2026-12-17 12:17:50 UTC) | [CI #50051041450](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50051041450), failure. [Security #50051041490](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50051041490), success. | Four Python jobs passed; the Python 3.14 job failed at `Run mutation checks`. |
| production-agentic-ai | `bd69cc41cff0c8a76ae3ab52cd8c88ae9a51cddc` (2026-12-17 12:36:44 UTC) | [CI #50054484798](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50054484798), failure. [Security #50054484789](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50054484789), success. | Four Python matrix jobs passed; Python 3.14 again failed only at `Run mutation checks`. |
| hard-problems-polya | `1e0a588f68068d7c4507a1c5ad3d479fc2f0c56c` (2026-12-17 10:42:53 UTC) | [Python Tests #50034324414](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50034324414), success. [CodeQL #50034324525](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50034324525), success. | Python test matrix and supporting lint, package, type, coverage, and security jobs succeeded on the configured run. |
| median-two-sorted-arrays-polya | `7373bf331fd6e7e0ebfecf211068e3c6b590dc46` (2026-12-17 12:11:40 UTC) | [Tests #50049940704](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50049940704), success. | Python 3.12 and 3.13 test jobs passed with 86 tests and 94.62% statement coverage; formatting, lint, coverage gate, and wheel smoke checks passed. |
| llm-api-resilience | `f77184391aacbdb94ef6caaf672d86d675d4481d` (2026-12-17 11:48:07 UTC) | [Security #50046355892](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50046355892), success. | The merged Anthropic adapter and shared provider-contract suite passed 234 tests. Ruff, mypy, dependency audit, CodeQL, secret scanning, and SBOM jobs succeeded. No live-provider compatibility claim is made. |

These are remote workflow results, not local test runs. A passing workflow
indicates its configured steps passed on that commit; it does not establish
deployment, production behavior, or performance.

### Historical local test reruns (not CI)

These earlier runs were executed in the named Windows clones, not on `main`.
They are retained as local history only and must not be interpreted as results
from the remote workflow runs above. Their checkouts were dirty where noted.
Coverage is listed only where the local command emitted a coverage report.

| Repository | Local checkout | Environment | Command and result | Coverage |
|---|---|---|---|---|
| hard-problems-polya | `prep/pypi-package` at `8df46474b0250dec9e1d807b3f14d7160037c65d` | Windows, Python 3.14.6 | `python -m pytest --cov=. --cov-report=term-missing -rA` — 207 passed in 11.05s, exit 0; started 2026-12-16 23:20:44 UTC | 83.74% statement coverage |
| median-two-sorted-arrays-polya | HEAD `4184d0cf44d63e66542b424e6f9a8a46a5f9e719` with uncommitted README/test edits | Windows, Python 3.14.7 | `.\.venv\Scripts\python.exe -m pytest --cov=median_variants_polya --cov-report=term-missing --cov-fail-under=80` — 86 passed in 0.98s, exit 0; no failures, skips, or xfails; measured 2026-12-17 | 94.53% statement coverage |
| llm-api-resilience | `docs/llm-readme` at `6bff708c0410a95f44cb0e740ee7d26462df9796` | Windows, Python 3.14.6 | `uv run --locked --extra test python -m pytest` — 234 passed in 0.76s, exit 0; started 2026-12-17 | Not measured: pytest-cov was not installed in this locked test environment, and no coverage report was produced |
| production-agentic-ai | `docs/production-handbook-refresh` at `8c75e004fc55f596d11780d37f68f468271967a6` | Windows, Python 3.14.7 | `uv run --no-project --no-sync python -m pytest --cov=. --cov-report=term-missing -q` — 325 passed, 1 xfailed, 126 warnings in 57.76s, exit 0; started 2026-12-16 23:19:11 UTC | 79% as rounded in the terminal coverage report |

The source ledgers on `main` currently report their own local snapshots in the
generated table above. Those rows do not contain source commit SHAs or exact
commands; therefore their counts and percentages are not asserted here as
results for the default-branch CI commits. For example, the local
`production-agentic-ai` run above was on a different commit and its measured
coverage is not interchangeable with the percentage in that repository's
unattributed source-ledger snapshot.

An initial hard-problems coverage invocation explicitly cleared pytest's
configured `addopts`; this caused duplicate-module collection errors. It is
excluded from the passing result above. The successful rerun preserved the
repository's configured import mode.

### Claims not independently verified

- The hard-problems source ledger now reports 230 passed and 83.89% from the
  dated local verification record at commit
  `8df46474b0250dec9e1d807b3f14d7160037c65d`.
  This is separate from the historical 207-test / 83.74% source-ledger row
  and is not asserted as the remote CI aggregate test count.
- The median source ledger's older 74-test snapshot and 94.36% local coverage
  are historical source-ledger values. They are superseded for portfolio
  display by the 86-test / 94.62% remote CI run at
  `7373bf331fd6e7e0ebfecf211068e3c6b590dc46`.
- The older LLM source-ledger 60-test snapshot is historical. The merged
  Anthropic adapter and shared contract suite were verified as 234 passing
  tests by Security run #8 at
  `f77184391aacbdb94ef6caaf672d86d675d4481d`. This run still does not establish
  live-provider compatibility or a measured coverage value.
- The production source ledger's 325-test and 347-test snapshots are historical.
  A clean local rerun reports 352 passed and 1 xfailed. CI run #50051041450
  failed at the Python 3.14 mutation-check step after four of five matrix jobs
  passed. Run #73 is tracked separately until the 3.14 result completes; local
  test counts and coverage scopes must not be combined.

## Portfolio architecture claim

| Claim | Evidence | Maturity | Last verified |
|---|---|---:|---|
| The portfolio diagram is a narrative from problem-solving practice through contract study to reliability research; it does not represent runtime dependencies or an integrated data pipeline. | [portfolio diagram source](portfolio-ecosystem.mmd), [profile README](../README.md) | L0 | 2026-12-17; conceptual narrative reviewed |
| Repository setup, descriptions, topics, pin order, and social artwork are documented as approval-required portfolio settings rather than claimed GitHub state. | [repository setup checklist](REPOSITORY-SETUP.md), [draft social artwork](../assets/portfolio-social-preview.svg), [profile README](../README.md) | L0 | 2026-12-16; local setup plan reviewed, GitHub settings not changed |
