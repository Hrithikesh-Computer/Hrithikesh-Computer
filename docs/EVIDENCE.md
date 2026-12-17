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
| hard-problems-polya | main | 207 passed in 11.85s | 83.74% statement coverage | PASS | not configured (pip-audit unavailable) | 2026-12-17 |
| median-two-sorted-arrays-polya | main | 74 passed in 0.59s | 94.36% statement coverage | PASS | PASS | 2026-12-17 |
| llm-api-resilience | main | 60 passed in 1.04s | 95.67% statement coverage | PASS | not configured (pip-audit unavailable) | 2026-12-17 |
| production-agentic-ai | main | 325 passed, 1 xfailed, 129 warnings in 62.40s (0:01:02) | 77.97% statement coverage | PASS | not configured (pip-audit unavailable) | 2026-12-17 |

Public ledger aggregation refreshed: 2026-12-17.
<!-- evidence-snapshot:end -->

## Cross-repository verification — collected 2026-12-17 UTC

The four project repositories' default branches were confirmed from GitHub
metadata as `main`. Their current `main` SHAs, commit dates, and matching
workflow runs were checked on 2026-12-17. Source-ledger measurements above are
the projects' locally reported snapshots, not remote CI results. CI values
below come from the linked GitHub Actions runs.

### Current default-branch CI

| Repository | Default branch head (commit time UTC) | Current workflow run on that SHA | Remote CI evidence |
|---|---|---|---|
| production-agentic-ai | `c1f2a1b83f7fe95ff7ddb531acfc183162d0bcd5` (2026-12-16 22:05:33) | [CI #49916578707](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/49916578707), success; completed 2026-12-16 22:23:31 UTC. [Security #49916578734](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/49916578734) also succeeded. | Python 3.14 test job: 325 passed, 1 xfailed, 119 warnings; configured coverage of `envelope`, `reassembler`, and `ndjson_stream` was 92.37%, above its 90% gate. Python 3.10 test job also succeeded. Dependency audit passed on Python 3.14 and was skipped on 3.10. |
| hard-problems-polya | `718478d8d7242cfcbc97ce93804f0d2695a2ec4a` (2026-12-16 22:06:46) | [Python Tests #49916822258](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/49916822258), success; completed 2026-12-16 22:09:45 UTC. | Python 3.12, 3.13, and 3.14 test jobs and supporting Kaggle, package, type, lint, and dependency jobs succeeded. Overall coverage: 83.86% on Python 3.12/3.13 and 83.74% on 3.14; coverage-gate jobs succeeded. The exposed logs did not provide an independently readable aggregate test count. |
| median-two-sorted-arrays-polya | `0ebc8a18f2dd2b4dc424b8ae3ce0afeabc3a0bf6` (2026-12-16 22:08:17) | [Tests #49917125988](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/49917125988), success; completed 2026-12-16 22:08:59 UTC. [Security #49917125786](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/49917125786) also succeeded. | Python 3.12: 74 passed, 94.44% coverage. Python 3.13: 74 passed, 94.44% coverage. Both jobs passed the 80% gate and wheel smoke test. |
| llm-api-resilience | `5306214760c78fdc2f1b65996867c53b507983f9` (2026-12-16 22:09:03) | [Security #49917271266](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/49917271266), success; completed 2026-12-16 22:10:12 UTC. | The quality-and-audit job reported 60 passed. CodeQL, SBOM, and secret-scan jobs also succeeded. No coverage measurement is configured or reported by this run. |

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
| llm-api-resilience | `docs/llm-readme` at `6bff708c0410a95f44cb0e740ee7d26462df9796` | Windows, Python 3.14.6 | `uv run --locked --extra test python -m pytest` — 60 passed in 0.47s, exit 0; started 2026-12-16 23:17:00 UTC | Not measured: pytest-cov was not installed in this locked test environment, and no coverage report was produced |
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

- The hard-problems source ledger's generated status reports 207 passed and
  83.74%, while its verification paragraph reports 230 passed on local base
  SHA `8df46474b0250dec9e1d807b3f14d7160037c65d` with uncommitted changes. This
  discrepancy is unresolved; neither local number is asserted as the remote
  CI test count. CI logs independently show 83.86% on Python 3.12/3.13 and
  83.74% on 3.14.
- The median source ledger reports 74 passed and 94.36% as local evidence
  without a run SHA or command. CI independently reports 74 passed and 94.44%
  on both Python jobs. The separate 86 passed / 94.53% local result belongs
  to dirty checkout `4184d0cf44d63e66542b424e6f9a8a46a5f9e719`, not remote CI.
- The LLM source ledger reports 60 passed and 95.67% as local evidence
  without a run SHA or command. CI independently confirms 60 passed but has
  no coverage report; 95.67% is not a remote CI coverage figure.
- The production source ledger reports 325 passed, 1 xfailed, 129 warnings,
  and 77.97% locally without an associated run SHA. CI reports 325 passed,
  1 xfailed, 119 warnings, and 92.37% for its configured coverage scope.
  These are distinct local and CI measurements and must not be combined.

## Portfolio architecture claim

| Claim | Evidence | Maturity | Last verified |
|---|---|---:|---|
| The portfolio diagram is a narrative from problem-solving practice through contract study to reliability research; it does not represent runtime dependencies or an integrated data pipeline. | [portfolio diagram source](portfolio-ecosystem.mmd), [profile README](../README.md) | L0 | 2026-12-17; conceptual narrative reviewed |
| Repository setup, descriptions, topics, pin order, and social artwork are documented as approval-required portfolio settings rather than claimed GitHub state. | [repository setup checklist](REPOSITORY-SETUP.md), [draft social artwork](../assets/portfolio-social-preview.svg), [profile README](../README.md) | L0 | 2026-12-16; local setup plan reviewed, GitHub settings not changed |
